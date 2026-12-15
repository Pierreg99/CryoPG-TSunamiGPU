# v0.10 migration — PARTIAL

Source checkpoint: 0d7e8198ce9a059fcaea5e26c5ca083788159b58 (241 tracked files).
PR #1 merged at 6a5f1833beb8044f1e4826d66b84e4a640b88ef7. PR #2 imports the core and now the entire 13-file Android source tree plus three Vulkan probe files. 69/241 original blobs represented (including archived original README); 172 remaining. All 16 new blobs exactly match source Git IDs. The 39 profiles and 12 research backend groups remain present.

Fresh full local source regression: 110 Python tests passed; host Java device profile (4), thermal policy (11), and thermal monitor (23) assertions passed. These are local results at source checkpoint, not CI or runtime results on the PR. Gradle, ADB, and spirv-val unavailable; APK and physical hardware tests NOT_RUN. Native rendering, full recovery, remaining CI and Git history still pending. No v0.11 acceptance or driver release.

Direct Git transfer remains DNS-blocked. No proprietary driver binaries, secrets, or private device identifiers are authorized. Do not execute legacy publishing scripts; no merge authorization.
