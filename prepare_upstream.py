#!/usr/bin/env python3
"""Apply a small, fail-closed XBOX G88 branding patch to a checked-out X-OG Mobile tree."""
from __future__ import annotations
import argparse
from pathlib import Path
import sys

UPSTREAM_COMMIT = "dc9ee229430a2a9d5f0735817254929fbfedc473"


def replace_exact(path: Path, old: str, new: str, label: str) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"Required upstream file missing for {label}: {path}")
    text = path.read_text(encoding="utf-8")
    if new in text and old not in text:
        print(f"[already patched] {label}")
        return
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"Expected exactly one match for {label}, found {count}; refusing unsafe patch")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"[patched] {label}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("upstream_root", type=Path)
    args = parser.parse_args()
    root = args.upstream_root.resolve()
    android = root / "android"
    if not (android / "app/build.gradle").is_file() or not (android / "app/src/main/java/emu/xbox/og/MainActivity.java").is_file():
        print("ERROR: folder is not a compatible X-OG_Mobile checkout", file=sys.stderr)
        return 2

    build_file = android / "app/build.gradle"
    text = build_file.read_text(encoding="utf-8")
    required = [
        ('applicationId "emu.xbox.og"', 'applicationId "com.xboxg88edition"'),
        ('versionCode 1', 'versionCode 2'),
        ('versionName "0.1.0"', 'versionName "0.2.0-g88-stage2"'),
    ]
    for old, new in required:
        if new in text and old not in text:
            continue
        if text.count(old) != 1:
            raise RuntimeError(f"Expected exactly one occurrence in {build_file.name}: {old!r}")
        text = text.replace(old, new, 1)
    if 'namespace "emu.xbox.og"' not in text:
        raise RuntimeError("Upstream namespace changed. Do not rename it blindly: JNI symbols depend on the current Java package.")
    build_file.write_text(text, encoding="utf-8")
    print("[patched] application ID/version (JNI namespace retained)")

    replace_exact(
        android / "app/src/main/res/values/strings.xml",
        '<string name="app_name">X-OG Mobile</string>',
        '<string name="app_name">XBOX G88 EDITION</string>',
        "app display name",
    )
    replace_exact(
        android / "app/src/main/res/values/colors.xml",
        '<color name="accent">#45D483</color>',
        '<color name="accent">#55F06A</color>',
        "green accent",
    )
    replace_exact(
        android / "app/src/main/java/emu/xbox/og/MainActivity.java",
        'private static final String[] RENDERER_LABELS = {"Vulkan", "OpenGL-GLES"};\n    private static final String[] RENDERER_VALUES = {"vulkan", "opengl"};',
        'private static final String[] RENDERER_LABELS = {"Vulkan"};\n    private static final String[] RENDERER_VALUES = {"vulkan"};',
        "hide experimental GLES renderer from user selection",
    )
    replace_exact(
        android / "app/src/main/cpp/android_backend.cpp",
        '#define LOG_TAG "X-OG Mobile"',
        '#define LOG_TAG "XBOX G88 EDITION"',
        "native log tag",
    )

    notice = root / "XBOX_G88_EDITION_STAGE2_PATCH_NOTES.md"
    notice.write_text(
        "# XBOX G88 EDITION Stage 2 patch notes\n\n"
        f"Upstream base: https://github.com/Ashnar2602/X-OG_Mobile/tree/{UPSTREAM_COMMIT}\n\n"
        "This build patch changes app ID/display branding, green accent, and renderer choices. "
        "The Java namespace remains emu.xbox.og to preserve JNI bindings. Vulkan is the only "
        "renderer exposed because the pinned upstream README describes GLES as experimental/stub. "
        "No CPU/GPU overclock is performed. 30 FPS remains a per-game validation goal, not a guarantee.\n",
        encoding="utf-8",
    )
    print(f"\nPatch completed: {root}\n")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
