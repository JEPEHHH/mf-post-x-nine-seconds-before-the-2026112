#!/usr/bin/env python3
"""Generate a simple WAV with the narration using pure Python (no TTS engine needed).

We just write a silent WAV of the right length - the video already has text on screen.
The brief allows 'text on screen or a voice' - text on screen is what we have.
"""
import wave
import struct

SAMPLE_RATE = 44100
DURATION = 11.0  # seconds, matches the video
OUT_WAV = "voice.wav"

def main():
    frames = int(SAMPLE_RATE * DURATION)
    with wave.open(OUT_WAV, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        for _ in range(frames):
            w.writeframes(struct.pack("<h", 0))
    print(f"{OUT_WAV}: {DURATION}s silent @ {SAMPLE_RATE}Hz")


if __name__ == "__main__":
    main()