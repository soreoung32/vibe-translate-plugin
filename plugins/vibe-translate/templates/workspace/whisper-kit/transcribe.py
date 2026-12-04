import argparse
import os
import sys
import time

from faster_whisper import WhisperModel


def fmt_srt(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    p = argparse.ArgumentParser(description="Transcribe audio/video with faster-whisper")
    p.add_argument("files", nargs="+", help="audio/video files")
    p.add_argument("--model", default="medium",
                   help="tiny/base/small/medium/large-v3 (default: medium)")
    p.add_argument("--language", default="ko",
                   help="language code, e.g. ko, en, zh. Use 'auto' to detect")
    p.add_argument("--device", default="auto", help="auto/cpu/cuda")
    args = p.parse_args()

    device = args.device
    compute = "int8" if device in ("auto", "cpu") else "float16"
    print(f"Loading model '{args.model}' ...")
    model = WhisperModel(args.model, device=device, compute_type=compute)
    lang = None if args.language == "auto" else args.language

    for path in args.files:
        if not os.path.isfile(path):
            print(f"[skip] not found: {path}")
            continue
        base = os.path.splitext(path)[0]
        print(f"\n=== {os.path.basename(path)} ===")
        start = time.time()
        segments, info = model.transcribe(
            path, language=lang, vad_filter=True, beam_size=5
        )
        total = info.duration or 0
        print(f"language={info.language}  duration={total:.0f}s")

        txt_lines, srt_blocks = [], []
        for i, seg in enumerate(segments, 1):
            text = seg.text.strip()
            txt_lines.append(text)
            srt_blocks.append(
                f"{i}\n{fmt_srt(seg.start)} --> {fmt_srt(seg.end)}\n{text}\n"
            )
            if total:
                pct = min(100, seg.end / total * 100)
                print(f"\r{pct:5.1f}%", end="", flush=True)

        with open(base + ".txt", "w", encoding="utf-8-sig") as f:
            f.write("\n".join(txt_lines) + "\n")
        with open(base + ".srt", "w", encoding="utf-8-sig") as f:
            f.write("\n".join(srt_blocks))
        print(f"\nDone in {time.time() - start:.0f}s -> {base}.txt / {base}.srt")


if __name__ == "__main__":
    sys.exit(main())
