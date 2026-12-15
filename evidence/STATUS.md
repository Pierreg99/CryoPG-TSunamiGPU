# Verification ledger

- Local Python tests: 21 passed; see `local-tests.txt`.
- Local DRM probe and ADB probe: see JSON; absence of device is not a pass.
- Native Vulkan source present; headers unavailable in this container, build and runtime NOT_RUN.
- Studio generated offline; interactive browser/device validation NOT_RUN.
- GitHub repository lookup returned 404; connector lacks repository creation. Remote repository, PR and CI NOT_RUN.
- No real GPU performance or stability measurements, custom driver binaries, signed installers or firmware writes. Release BLOCKED.

## v0.3 bounded follow-up
- Baseline Python suite 21/21 passed again; expanded suite 25/25 passed (`v03-python-tests.txt`).
- Four pure-Java device profile assertions passed on the host JDK (`v03-java-tests.txt`); Android framework/JNI code not built.
- Mesa command planner tests passed; upstream checkout, Meson, build dependencies and pinned revision unavailable; actual Mesa builds NOT_RUN. No Android Mesa cross-build performed.
- Native CMake configure failed due to missing Vulkan_LIBRARY and Vulkan_INCLUDE_DIR (`v03-native-configure.txt`); C/JNI compile and queue smoke test NOT_RUN. No ICD or GPU measurement established.
- Android Gradle/SDK/NDK/ADB unavailable; APK and device tests NOT_RUN. No signing or distribution.
- GitHub repository lookup again returned 404; creation action unavailable; PR/remote CI BLOCKED. Local feature branch continues; no merge.
- No installation, system writes, hardware optimization, FPS gain or conformance claim. Release BLOCKED.

## v0.4 bounded follow-up
- Python 43/43 and Java 4/4 passed; see `v04/python-tests.txt`, `v04/java-tests.txt`.
- CMake/GCC compiled loader-only C probe; CTest 1/1 passed, Vulkan loader API 1.4.309; no GPU/queue test. `v04/loader-test.txt`.
- Actual installed Mesa 25.0.7 llvmpipe EGL 1.5 and OpenGL 4.5 software clear/readback: 5 warmup + 30 measured iterations, all pixels verified. Raw results `v04/mesa-runtime.json`; not a Mesa source build or hardware measurement.
- Full Vulkan configuration failed (`v04/full-vulkan-configure.txt`); no Meson/upstream Mesa checkout, Gradle/Android SDK/NDK, ADB, ICD or package repository DNS access (`v04/environment.txt`). Mesa source build, APK, and physical devices NOT_RUN.
- Xiaomi device gates tested with synthetic fixtures only. App-profile checkpoint/restore, collision and tamper/hardlink refusal tests passed; not system driver rollback or crash-durable recovery.
- GitHub repository lookup returned 404 again. No remote PR or CI; no publishing, paid APIs, system changes or performance improvement claims. Release BLOCKED.

## v0.5 bounded follow-up
- 58/58 Python tests (15 added); pure Java 4 device-profile + 9 thermal policy cases + 2 labels passed. Framework/NDK not compiled. `v05/python-tests.txt`, `v05/java-tests.txt`.
- Standalone Linux x86-64 C ABI smoke compiled with `-std=c11 -Wall -Wextra -Werror -O2`; explicit installed Chromium SwiftShader ICD. Two final 15/15 offscreen image clear/copy/fence/readback runs, 4096 pixels per iteration; hashes, raw timings and logs `v05/swiftshader.json`, `v05/swiftshader-repeat.json`. No SDK-header comparison or validation layer, no graphics pipeline or real GPU. Software only.
- Loader-only CMake/CTest regression and installed Mesa EGL software 35/35 pixel checks passed (`v05/loader-build.txt`, `v05/mesa-runtime.json`). No Mesa source compilation. Lavapipe manifest unavailable (`v05/lavapipe.json`); official SDK configure failed (`v05/full-vulkan-configure.txt`).
- Actual thermal sampling had no accessible zones; `v05/thermal.json`. Android thermal policy tested on host JVM only; no actual Mali/Adreno thermal measurements. Recovery classification, integrity and hardlink regression passed; no power-loss durability claim.
- GitHub 404, SDK/NDK/Gradle/ADB, Mesa source/Meson absent and DNS lookup failed (`v05/environment.txt`). APK, remote CI/PR, physical device tests NOT_RUN. Release BLOCKED. No external API spend, system driver or firmware change.

## v0.5-r1 bounded recheck
- Python 65/65 (7 additional tests), host JVM 15/15, CMake loader-only CTest 1/1. Logs in `v05-recheck/`.
- Normalized temporary SwiftShader manifest with verified absolute library path: actual native C clear/copy/fence/readback 15/15, 61,440 pixels checked; median 0.036548 ms over 12 timed samples. Installed Mesa llvmpipe EGL 35/35 regression passed. Software only, no graphics pipeline or hardware speedup.
- Invalid manifest refusal, offline Mesa planner and sibling-only recovery scope tested. No power-loss durability or adversarial concurrent-writer guarantee.
- Full Vulkan SDK configure failed, Lavapipe absent, Meson/Android tools absent, DNS probe failed. Thermal zones NOT_AVAILABLE; actual Mesa source build, Android APK and physical hardware NOT_RUN. GitHub HTTP 404; PR/remote CI BLOCKED. No external API spend, system driver or firmware change. No phase count increased.

## v0.6 bounded follow-up
- Python 73/73, host JVM 25/25, CMake loader CTest 1/1. Logs in `v06/`.
- Native triangle graphics pipeline with two generated SPIR-V fixtures and actual vkCmdDraw passed 15/15 pixel checks using explicit SwiftShader, median 0.222697 ms over 12 timed samples; an additional run with Khronos validation layer loaded passed 15/15 with no validation errors printed. Standalone spirv-val unavailable; ABI subset and no conformance/hardware claim.
- Native clear 15/15 and Mesa llvmpipe EGL 35/35 passed; no upstream Mesa compilation.
- Atomic Linux restore uses fsync and renameat2 NOREPLACE; tests simulate collisions and failure before/after commit. No full transaction journal, crash/power-loss test or adversarial writer guarantee.
- Android thermal listener source and host logic tests present; framework/NDK build NOT_RUN, no APK, physical devices or actual temperature data.
- Full Vulkan SDK configure blocked; Lavapipe, Meson, SDK/NDK/ADB and DNS access unavailable. GitHub lookup HTTP 404, PR and CI BLOCKED. No external costs, system changes or release.

## v0.7 bounded follow-up
- Python 81/81 and host JVM 25/25; loader CTest 1/1. Logs in `v07/`.
- Explicit SwiftShader compute/cache roundtrip 15/15, 960 values, 32-byte cache blob, median 0.094629 ms (12 timed samples); no cache speedup or hardware claim. Additional validation-layer run loaded Khronos layer and passed, no validation error in captured output. Standalone spirv-val absent.
- Triangle and clear 15/15 each; Mesa EGL software 35/35. Texture sampling not implemented.
- Linux app-profile restore intent/commit journal and failure injection tests passed; not full lifecycle journaling or actual power-loss validation. Thermal sampling returned no readable zones. Android APK and hardware NOT_RUN.
- SDK CMake configuration failed; Meson, Lavapipe manifest, SDK/NDK tooling absent. GitHub lookup HTTP 404. CI updated but remote not run. No system modification or release.

## v0.8 bounded follow-up
- 90/90 Python and 31/31 host Java checks passed; CMake loader-only CTest 1/1. Logs in `v08/`.
- SwiftShader: sampled texture 15/15 (61,440 pixels), compute256 15/15 (3,840 values), triangle/clear/compute64 regressions 15/15 each. Disk-cache file replay: two separate processes passed 15/15 each, 32-byte cache file in a private temporary directory, no speedup or product persistence claim. Raw JSON in `v08/`.
- Khronos validation layer loaded for texture and compute256, 15/15 each, no error recorded. Fixture structure and deterministic generation checked; standalone spirv-val unavailable. Installed Mesa llvmpipe EGL 35/35 passed; no Mesa source build.
- Checkpoint and restore journals, failure injection before/after checkpoint publication, tamper/collision and read-only classification passed. Trusted single writer, no actual crash/power-loss test or full install/update/remove lifecycle.
- Android thermal cooperative cancellation source present; 31 pure Java checks, JNI/framework build not run. A blocked Vulkan driver call is not forcibly interrupted. Thermal observations unavailable. Physical Mali-G68 and Adreno 732 tests not run.
- Lavapipe manifest absent; full SDK CMake configure failed; Mesa source/build dependencies and Android SDK/NDK/ADB unavailable. GitHub lookup returned 404 again; PR/remote CI blocked. No external API costs, system driver modifications or release.

## v0.9 bounded follow-up
- Python 103/103, host JVM 31/31, CMake loader-only CTest 1/1. Logs in `v09/`.
- SwiftShader explicit bilinear and mip LOD 1: 15/15 each, 61,440 pixels per workload, median 0.2273355 and 0.101617 ms. Mip level pre-uploaded, no GPU generation. Compute4096 15/15, 61,440 integer outputs, median 0.5407655 ms. Software CPU wall measurements, no hardware claim.
- Khronos validation layer loaded for both graphics modes, 15/15 each, no validation error recorded. Deterministic shader fixture checked; standalone spirv-val missing.
- Persistent private cache envelope created and independently replayed, 32-byte driver blob; integrity/identity/collision/link/capacity tests passed. Test directory removed after the two invocations. No speedup, power-loss or hostile concurrent-writer guarantee. Recovery now flags active-without-restore conflicts without mutation.
- Clear, triangle, nearest texture, compute256, temporary disk cache each passed 15/15; installed Mesa llvmpipe EGL 35/35 passed. No Mesa source build.
- Android onStop cooperative cancellation source added, Android lifecycle/JNI/APK NOT_RUN. Thermal observations NOT_AVAILABLE, physical Xiaomi devices NOT_RUN.
- Full SDK CMake configure failed; Lavapipe/Meson/upstream checkout/Android tools/standalone validator absent. GitHub HTTP 404; PR/remote CI BLOCKED. No system driver writes, merge or release. Roadmap counts unchanged.

## v0.10 bounded follow-up
- Python 110/110, host JVM 38/38, loader-only CMake CTest 1/1; see `v010/`.
- Generated mip via `vkCmdBlitImage` and explicit LOD 1: 15/15, median 0.161210 ms; trilinear at explicit LOD 0.5: 15/15, median 0.133020 ms. 4096 pixels per iteration; one blit before first draw in each run, not timed separately. Additional validation-layer runs both PASS, no validation error logged.
- Compute16384: 15/15, 245760 integer checks, median 1.983121 ms. All above SwiftShader software only; 12 timed samples per run after three warmups. Native clear, triangle, texture, bilinear, mip and compute4096 rechecked; installed Mesa llvmpipe 35/35.
- Persistent cache create/replay separate runner invocations passed; version-one header metadata and matching fresh driver header checked; 32-byte blob, no speedup. Negative header and recovery receipt tests pass; no auto mutation.
- Host Java monotonic deadline added (seven assertions); Android runtime NOT_RUN; no thermal zones. Multi-pass render target chain OPEN.
- Lavapipe missing, full SDK configuration failed, Mesa source/Meson and Android tooling missing; standalone spirv-val unavailable. GitHub HTTP 404; PR and remote CI BLOCKED. No hardware, system driver or firmware change; release BLOCKED.
