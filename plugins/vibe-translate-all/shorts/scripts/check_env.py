#!/usr/bin/env python3
"""
Check what /vibe-shorts needs on this computer. Prints JSON; installs nothing.

  ffmpeg / ffprobe        : on PATH
  ffmpeg subtitles filter : libass inside FFmpeg (burns the bilingual subtitles)
  opencv                  : python module cv2 with FaceDetectorYN (face-aware framing)
  yunet                   : the bundled face model loads

Usage: python check_env.py --model PATH_TO_YUNET_ONNX
"""
import argparse
import json
import shutil
import subprocess
import sys

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
args = ap.parse_args()

res = {"python": sys.version.split()[0]}
res["ffmpeg"] = bool(shutil.which("ffmpeg"))
res["ffprobe"] = bool(shutil.which("ffprobe"))
res["subtitles_filter"] = False
if res["ffmpeg"]:
    out = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True,
                         encoding="utf-8", errors="replace").stdout
    res["subtitles_filter"] = any(l.split()[1:2] == ["subtitles"] for l in out.splitlines() if l.strip())
try:
    import cv2  # noqa
    res["opencv"] = cv2.__version__
    try:
        cv2.FaceDetectorYN.create(args.model, "", (320, 240))
        res["yunet"] = True
    except Exception as e:  # noqa
        res["yunet"] = False
        res["yunet_error"] = str(e)[:200]
except ImportError:
    res["opencv"] = None
    res["yunet"] = False

res["ready_render"] = res["ffmpeg"] and res["ffprobe"] and res["subtitles_filter"]
res["ready_face"] = bool(res["opencv"]) and res["yunet"]
print(json.dumps(res, indent=2))
