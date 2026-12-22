#!/usr/bin/env python3
"""
Face-aware framing plan for each short (OpenCV YuNet, CPU).

For every segment in segments.json it samples frames (default 2 per second) with FFmpeg,
finds the largest face, splits the segment into shots at scene changes, and decides per shot:
  - "crop": 9:16 window centred on the face (fixed for the whole shot, so it does not wobble)
  - "fit" : whole landscape frame, centred over a blurred copy of itself (no face found)

Usage:
  python face_track.py --video V --segments segments.json --model yunet.onnx --output plan.json
         [--fps 2] [--mode auto|fit] [--only 1,3]
  python face_track.py --video V --segments segments.json --dump-frames DIR [--every 3]
         (no OpenCV needed: writes JPGs so Claude can look and write plan.json by hand)

plan.json:
{"source": {"w": 1920, "h": 1080},
 "segments": {"1": {"shots": [{"t0": 0.0, "t1": 4.5, "mode": "crop", "x": 812}, ...],
                    "face_ratio": 0.93}}}
Exit codes: 0 ok, 1 error, 4 OpenCV not available (use --dump-frames fallback).
"""
import argparse
import json
import os
import subprocess
import sys


def probe(video):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height:stream_tags=rotate:stream_side_data=rotation",
         "-of", "json", video], capture_output=True, text=True, encoding="utf-8")
    st = json.loads(out.stdout)["streams"][0]
    w, h = int(st["width"]), int(st["height"])
    rot = 0
    try:
        rot = int(float(st.get("tags", {}).get("rotate", 0)))
    except ValueError:
        pass
    for sd in st.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(float(sd["rotation"]))
    if abs(rot) % 180 == 90:  # FFmpeg auto-rotates when decoding, so use display size
        w, h = h, w
    return w, h


def frames(video, start, dur, fps, aw, ah):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", video,
           "-an", "-vf", f"fps={fps},scale={aw}:{ah}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = aw * ah * 3
    while True:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        yield buf
    p.wait()


def even(v):
    return int(v) // 2 * 2


def dump_frames(args, segs):
    os.makedirs(args.dump_frames, exist_ok=True)
    listing = {}
    for s in segs:
        sid = str(s["id"])
        pattern = os.path.join(args.dump_frames, f"seg{int(sid):02d}_%03d.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['start']:.3f}", "-t", f"{s['duration']:.3f}",
                        "-i", args.video, "-vf", f"fps=1/{args.every},scale=480:-2", "-q:v", "4", pattern],
                       check=True)
        files = sorted(f for f in os.listdir(args.dump_frames) if f.startswith(f"seg{int(sid):02d}_"))
        listing[sid] = [{"file": f, "t": round(i * args.every, 2)} for i, f in enumerate(files)]
    print(json.dumps({"status": "frames", "dir": args.dump_frames, "frames": listing}, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--segments", required=True)
    ap.add_argument("--model")
    ap.add_argument("--output")
    ap.add_argument("--fps", type=float, default=2.0)
    ap.add_argument("--mode", choices=["auto", "fit"], default="auto")
    ap.add_argument("--only")
    ap.add_argument("--dump-frames")
    ap.add_argument("--every", type=float, default=3.0)
    args = ap.parse_args()

    segs = json.load(open(args.segments, encoding="utf-8"))["segments"]
    if args.only:
        keep = {int(x) for x in args.only.split(",")}
        segs = [s for s in segs if int(s["id"]) in keep]

    if args.dump_frames:
        dump_frames(args, segs)
        return

    W, H = probe(args.video)
    cw = min(even(H * 9 / 16), even(W))
    plan = {"source": {"w": W, "h": H}, "segments": {}}
    if os.path.exists(args.output or ""):
        try:
            old = json.load(open(args.output, encoding="utf-8"))
            if old.get("source") == plan["source"]:
                plan["segments"] = old.get("segments", {})
        except (ValueError, OSError):
            pass

    portrait = W / H <= 9 / 16 + 0.01
    if args.mode == "fit" or portrait:
        for s in segs:
            plan["segments"][str(s["id"])] = {
                "shots": [{"t0": 0.0, "t1": round(s["duration"], 3), "mode": "fit", "x": 0}],
                "face_ratio": None, "note": "portrait source" if portrait else "fit requested"}
        json.dump(plan, open(args.output, "w", encoding="utf-8"), indent=2)
        print(json.dumps({"status": "ok", "mode": "fit", "segments": len(segs)}))
        return

    try:
        import cv2
        import numpy as np
    except ImportError:
        print(json.dumps({"status": "no_opencv",
                          "hint": "python -m pip install --user opencv-python-headless, or use --dump-frames"}))
        sys.exit(4)

    aw = 640
    ah = even(aw * H / W)
    det = None
    try:
        det = cv2.FaceDetectorYN.create(args.model, "", (aw, ah), 0.7, 0.3, 5000)
    except Exception as e:  # old OpenCV or model problem -> Haar cascade
        print(json.dumps({"warning": f"YuNet unavailable ({e}); using Haar cascade"}), file=sys.stderr)
        haar = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml"))

    def find_face(img):
        if det is not None:
            _, faces = det.detect(img)
            if faces is None or len(faces) == 0:
                return None
            f = max(faces, key=lambda r: r[2] * r[3])
            return float(f[0] + f[2] / 2)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = haar.detectMultiScale(gray, 1.1, 6, minSize=(aw // 20, aw // 20))
        if len(faces) == 0:
            return None
        x, y, w, h = max(faces, key=lambda r: r[2] * r[3])
        return float(x + w / 2)

    summary = []
    for s in segs:
        centers, thumbs = [], []
        for buf in frames(args.video, s["start"], s["duration"], args.fps, aw, ah):
            img = np.frombuffer(buf, np.uint8).reshape(ah, aw, 3)
            c = find_face(img)
            centers.append(None if c is None else c * W / aw)
            thumbs.append(cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (32, 18), interpolation=cv2.INTER_AREA)
                          .astype(np.int16))
        n = len(centers)
        if n == 0:
            raise SystemExit(json.dumps({"error": f"no frames decoded for segment {s['id']}"}))

        # split into shots at scene changes
        cuts = [0] + [i for i in range(1, n) if np.abs(thumbs[i] - thumbs[i - 1]).mean() > 28] + [n]
        shots = []
        for a, b in zip(cuts, cuts[1:]):
            found = [c for c in centers[a:b] if c is not None]
            ratio = len(found) / (b - a)
            if ratio >= 0.4:
                cx = float(np.median(found))
                x = even(min(max(cx - cw / 2, 0), W - cw))
                shots.append({"t0": a / args.fps, "t1": b / args.fps, "mode": "crop", "x": x})
            else:
                shots.append({"t0": a / args.fps, "t1": b / args.fps, "mode": "fit", "x": 0})

        # merge: very short shots (<1 s) join the previous one; neighbours with the same framing merge
        merged = []
        for sh in shots:
            if merged and (sh["t1"] - sh["t0"] < 1.0 or (
                    sh["mode"] == merged[-1]["mode"] and abs(sh["x"] - merged[-1]["x"]) <= 0.05 * W)):
                merged[-1]["t1"] = sh["t1"]
            else:
                merged.append(dict(sh))
        if len(merged) > 1 and merged[0]["t1"] - merged[0]["t0"] < 1.0:
            merged[1]["t0"] = 0.0
            merged.pop(0)
        merged[0]["t0"] = 0.0
        merged[-1]["t1"] = round(s["duration"], 3)
        for sh in merged:
            sh["t0"], sh["t1"] = round(sh["t0"], 3), round(sh["t1"], 3)

        face_ratio = round(sum(c is not None for c in centers) / n, 2)
        plan["segments"][str(s["id"])] = {"shots": merged, "face_ratio": face_ratio}
        summary.append({"id": s["id"], "face_ratio": face_ratio,
                        "shots": [f"{sh['t0']:.1f}-{sh['t1']:.1f}s {sh['mode']}" for sh in merged]})

    json.dump(plan, open(args.output, "w", encoding="utf-8"), indent=2)
    print(json.dumps({"status": "ok", "source": f"{W}x{H}", "crop_width": cw,
                      "detector": "yunet" if det is not None else "haar", "segments": summary},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
