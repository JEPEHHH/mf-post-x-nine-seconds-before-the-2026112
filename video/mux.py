#!/usr/bin/env python3
"""Mux the clip with the voice and grade it: the deliverable is video/nine-seconds.mp4."""
import subprocess

SRC = "clip.mp4"
WAV = "voice.wav"
FINAL = "nine-seconds.mp4"

# a slow bed under the voice so the tail is not bare, then the voice on top
graph = "[1:a]aloop=loop=-1:size=2e9,volume=0.9[bed];[2:a]volume=1.0[voice];[bed][voice]amix=inputs=2:duration=first:dropout_transition=0[a]"

subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", SRC, "-f", "lavfi", "-i", "sine=frequency=196:sample_rate=44100", "-i", WAV,
    "-filter_complex", graph,
    "-map", "0:v", "-map", "[a]",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest",
    "-movflags", "+faststart", FINAL,
], check=True)
print(f"{FINAL} written")
