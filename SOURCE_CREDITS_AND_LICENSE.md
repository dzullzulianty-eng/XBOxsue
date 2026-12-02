# Source credits and licensing

XBOX G88 EDITION Stage 2 build pipeline uses and patches the following upstream Android Xbox Original emulator source at build time:

- Project: https://github.com/Ashnar2602/X-OG_Mobile
- Pinned upstream commit: `dc9ee229430a2a9d5f0735817254929fbfedc473`
- Upstream project license: GNU GPL version 2, according to its repository README/LICENSE.
- Upstream core lineage: xemu/QEMU. Additional component licenses are listed in the upstream repository and its `xemu/` tree.

Branding and renderer-option patch only:
1. Application ID changed to `com.xboxg88edition` while Java namespace `emu.xbox.og` is retained because native JNI bindings expect that package/class identity.
2. App display name changed to `XBOX G88 EDITION`.
3. Accent color adjusted to green.
4. The unfinished OpenGL-GLES option is removed from the user-selectable renderer list; Vulkan remains the advertised renderer.

This project is not affiliated with Microsoft, Xbox, or the xemu project. Xbox trademarks and system software remain the property of their respective owners.

When distributing a binary derived from this upstream project, comply with GPLv2 and all included third-party licenses. The build workflow publishes a patched source ZIP alongside the APK so the corresponding source changes can be inspected. Review upstream license files before public distribution and preserve all required notices.
