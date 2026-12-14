#!/usr/bin/env python3
"""Lock the Character, Lock the Look — reusable formula (<=1000 characters)."""
import os

TEXT = (
    "1 LOCK: Upload front/side/expression sheet; fix 5 anchors verbatim: [silhouette, hair shape/color, eye shape, outfit colors, signature prop]; never redesign.\n"
    "2 PROMPT: '[Name]+all 5 anchors, [action], [location], [close/medium/wide], [static/pan/push-in], [light], same 2D style, clean lineart, 16:9.'\n"
    "3 CONTINUITY: Same reference image, seed, model/version, wardrobe phrase, prop side, palette every shot; change only action/background.\n"
    "4 SOUND: One voice ID, pitch/speed locked; dialogue <=12 words/shot; same room tone/music bed at -18dB.\n"
    "5 QC: Pause first/mid/last frames; reject any face, hair, outfit, hand, or prop drift; regenerate at reference weight +0.1.\n"
    "6 EXPORT: 1080p, 24fps, H.264; name shot_##_v#; save prompt+seed+reference log with each clip.\n"
    "FIX: Drift->raise reference/lower motion; flicker->shorter clip, fixed seed; wrong clothes->repeat wardrobe phrase verbatim."
)


def main():
    assert len(TEXT) <= 1000, "formula exceeds 1000 characters"
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
