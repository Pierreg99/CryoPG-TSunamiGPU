# CryoPG-GPU-DriverLab · v0.10

![CryoPG GPU DriverLab](assets/banner.svg)

[![Studio](assets/studio.svg)](studio/index.html) [![Roadmap](assets/roadmap.svg)](docs/ROADMAP.md) [![Masterclass](assets/masterclass.svg)](docs/MASTERCLASS.md) [![Evidence](assets/evidence.svg)](evidence/STATUS.md)

**DE:** Nicht-invasive GPU-Engineering-Plattform für Desktop, Mobile und Embedded. **EN:** Non-invasive graphics engineering platform for desktop, mobile and embedded. Not a replacement driver.

## v0.10 — Generated mipmaps & Compute16384 / Mipmap-Erzeugung und Compute16384

[![Mipmap and Compute lab](assets/mipmap.svg)](docs/V010-LAB.md) · [Raw evidence / Rohdaten](evidence/v010/)

| Acceptance / Abnahme | Local result |
|---|---|
| Python regression | 110/110 PASS |
| Host Java | 38/38 PASS |
| Vulkan-generated 2×2 → 1×1 mip, LOD 1 | 15/15 PASS |
| Trilinear sampling LOD 0.5 | 15/15 PASS |
| Compute16384 | 15/15 PASS, 245,760 values |
| Validation-layer runs (both new graphics fixtures) | PASS, no validation error logged |
| Persistent cache version-one header + replay | PASS, 32 bytes, no speedup claim |
| Thermal deadline and recovery receipt conflict | Host tests PASS |
| Multi-pass render targets, standalone SPIR-V validator, Lavapipe, Mesa source, APK, Xiaomi hardware | OPEN / BLOCKED / NOT_RUN |

**DE:** Vulkan generiert die kleinere Mipmap aus der Basisstufe per Blit; trilineares Sampling und Compute16384 auf SwiftShader getestet. Kein physischer GPU-Test. **EN:** Vulkan generates the smaller level via blit; trilinear sampling and Compute16384 pass on CPU SwiftShader. No hardware acceleration claim. [DE/EN lab](docs/V010-LAB.md).

## v0.9 — Bilinear, mip level, persistent cache / Filterung, Mipmap und Dauer-Cache

[![Filter lab](assets/filter.svg)](docs/V09-LAB.md) [![Cache lab](assets/cache.svg)](docs/V09-LAB.md#persistent-cache--dauerhafter-cache) · [Raw evidence / Rohdaten](evidence/v09/)

| Acceptance / Abnahme | Local result |
|---|---|
| Python regression | 103/103 PASS |
| Host Java | 31/31 PASS |
| Native bilinear / explicit mip LOD 1 | 15/15 each; 122,880 pixels total |
| Compute4096 | 15/15; 61,440 integer values |
| Persistent envelope create/replay | 15/15 each; 32-byte blob, no speedup claim |
| Khronos layer for bilinear and mip | 15/15 each, no validation error logged |
| Cache integrity and recovery conflict | Local negative tests PASS |
| Android foreground cancellation | Source only; framework/NDK NOT_RUN |
| Lavapipe, Mesa source, full SDK, standalone validator, APK, Xiaomi hardware | BLOCKED / NOT_RUN |

**DE:** Bilineare Texturfilterung, explizite vorab geladene Mipmap-Stufe, 4.096 Compute-Werte und privater persistenter Cache lokal auf SwiftShader getestet. Kein GPU-Mipmap-Generator, kein Hardware-Speedup. **EN:** Real bilinear sampling, explicit pre-uploaded mip level, 4,096-value compute and private persistent cache on SwiftShader. No GPU mip generation or hardware speedup. See [bilingual lab](docs/V09-LAB.md) for private cache commands and limitations.

```sh
python benchmark/icd_lab.py swiftshader --linear
python benchmark/icd_lab.py swiftshader --mip
python benchmark/icd_lab.py swiftshader --compute4096
python -m unittest discover -s tests -v
```

## v0.8 — Texture, disk cache & lifecycle / Textur, Dateicache und Recovery

[![Texture lab](assets/texture.svg)](docs/V08-LAB.md) [![Lifecycle lab](assets/lifecycle.svg)](docs/V08-LAB.md#recovery--wiederherstellung) · [Raw evidence / Rohdaten](evidence/v08/)

| Acceptance / Abnahme | Local result |
|---|---|
| Python regression | 90/90 PASS |
| Host Java policy/profile/monitor | 31/31 PASS |
| Native sampled texture | 15/15 PASS, 61,440 pixels |
| Compute 256 entries | 15/15 PASS, 3,840 values |
| Cache file save/load in distinct processes | 15/15 each; 32-byte blob, no speedup claim |
| Khronos layer texture + compute256 | 15/15 each, no validation error logged |
| Checkpoint and restore journals | Local lifecycle, conflict and injected failure tests PASS |
| Android cooperative cancel | Java logic tested; JNI/Android build NOT_RUN |
| Standalone spirv-val, Lavapipe, Mesa source, full SDK, APK, Xiaomi hardware | BLOCKED / NOT_RUN |

**DE:** Echte Textur-Sampling-Pipeline und 256-Werte-Compute auf SwiftShader; temporäre Cache-Datei wird zwischen getrennten Prozessen wiederverwendet. Kein dauerhafter Produktivcache, kein Nachweis eines Speedups. Recovery protokolliert Quarantäne und Wiederherstellung; keine Systemtreiberänderungen. **EN:** Real sampled texture and 256-value compute on SwiftShader; temporary cache file replay across processes, not a production persistent cache or speedup proof. App-profile checkpoint and restore receipts, no driver changes.

```sh
python native/shaders/generate.py --check
python benchmark/icd_lab.py swiftshader --texture
python benchmark/icd_lab.py swiftshader --compute256
python benchmark/icd_lab.py swiftshader --disk-cache
python -m unittest discover -s tests -v
```

## v0.7 — Compute & journal / Compute und Recovery-Journal

[![Compute lab](assets/compute.svg)](docs/V07-LAB.md) · [Raw evidence / Rohdaten](evidence/v07/) · [Recovery](docs/V07-LAB.md#recovery--wiederherstellung)

| Acceptance / Abnahme | Local result |
|---|---|
| Python regression | 81/81 PASS |
| Host Java policy/profile/monitor | 25/25 PASS |
| Vulkan compute dispatch + cache recreation | 15/15 PASS, 960 integer values; 32-byte cache blob |
| Native triangle / clear / Mesa EGL / loader | 15/15, 15/15, 35/35, 1/1 PASS |
| Linux restore intent/commit journal | Local failure-injection tests PASS; no power-loss claim |
| Texture sampling, standalone spirv-val | OPEN / BLOCKED |
| Lavapipe, Mesa source, full Vulkan SDK, APK, Xiaomi hardware | BLOCKED / NOT_RUN |

**DE:** Native Compute-Pipeline schreibt `3*i+7` in 64 SSBO-Werte; Host prüft alle Werte. Cache-Daten werden im selben Gerät erneut eingelesen. Kein nachgewiesener Cache-Speedup, keine GPU-Hardwareabnahme. **EN:** Native compute writes `3*i+7` into 64 SSBO entries; host checks every value. Cache recreated on the same logical device; no cache speedup or hardware claim. CPU wall median 0.094629 ms, 12 samples after 3 warmups. Recovery records durable intent and commit receipts; ambiguous states require review.

```sh
python native/shaders/generate.py --check
python benchmark/icd_lab.py swiftshader --compute
python -m unittest discover -s tests -v
```

## v0.6 — Native graphics & atomic recovery / Native Grafik und atomare Recovery

[![Vulkan triangle](assets/triangle.svg)](docs/V06-LAB.md) · [Raw evidence / Rohdaten](evidence/v06/)

| Acceptance / Abnahme | Local result |
|---|---|
| Python regression | 73/73 PASS |
| Java policy/profile/monitor assertions | 25/25 PASS (host JVM) |
| Native SPIR-V triangle | 15/15 PASS, software ICD; additional validation-layer run PASS |
| Native clear / Mesa EGL / loader | 15/15, 35/35, 1/1 PASS |
| Linux atomic no-replace profile restore | Tested, injected failure paths PASS |
| Lavapipe, Mesa source, full Vulkan SDK | BLOCKED |
| APK, Xiaomi hardware, real thermal measurements | NOT_RUN / NOT_AVAILABLE |

**DE:** Echte Vertex-/Fragment-Shader und native Vulkan-Rasterisierung auf SwiftShader. Atomare Linux-Profilwiederherstellung; keine Systemtreiberänderung. **EN:** Actual vertex/fragment shaders and native Vulkan rasterization on SwiftShader. Atomic Linux profile restore; no system driver modification. This is a narrow software fixture, not a conformant driver or hardware benchmark. No power-loss durability claim.

```sh
python native/shaders/generate.py --check
python benchmark/icd_lab.py swiftshader --triangle
python -m unittest discover -s tests -v
```

## v0.5-r1 — Recheck & hardening / Wiederholungsprüfung

[![Recheck](assets/recheck.svg)](docs/V05-RECHECK.md) · [Raw evidence / Rohdaten](evidence/v05-recheck/)

| Acceptance / Abnahme | Current local result |
|---|---|
| Python regression | 65/65 PASS (7 new) |
| Java policy/profile assertions | 15/15 PASS (host JVM) |
| Native CMake loader-only | 1/1 PASS |
| SwiftShader explicit absolute-path ICD | 15/15 pixel checks PASS (CPU software) |
| Installed Mesa EGL/OpenGL | 35/35 pixel checks PASS (CPU software) |
| Lavapipe, official Vulkan SDK, Mesa source | BLOCKED |
| Android APK and physical Xiaomi devices | NOT_RUN |
| Thermal zones | NOT_AVAILABLE |

**DE:** Der Loader erhält eine temporäre normalisierte ICD-Datei mit geprüftem absolutem Bibliothekspfad. Der Mesa-Buildplan verhindert automatische Meson-Wrap-Downloads; Recovery verweigert Ziele außerhalb des ursprünglichen Elternverzeichnisses. Keine Treiberinstallation. **EN:** The loader receives a normalized temporary ICD manifest pointing to the verified absolute library path. Mesa planning disables automatic Meson wrap downloads; recovery refuses targets outside the original parent directory. No driver installation.

## v0.5 — Vulkan ICD & Thermal Safety / Vulkan-ICD und Thermalschutz

[![Vulkan ICD lab](assets/vulkan.svg)](docs/V05-LAB.md) [![Thermal & recovery](assets/thermal.svg)](docs/V05-LAB.md#recovery--wiederherstellung)

| Local evidence / Lokaler Nachweis | Status |
|---|---|
| Python regression | 58/58 PASS |
| Pure Java profile + thermal policy | 15/15 PASS |
| Explicit SwiftShader Vulkan offscreen clear and copy | 30/30 PASS; CPU software, no graphics pipeline |
| Installed Mesa EGL/OpenGL regression | 35/35 PASS; no source build |
| Lavapipe, full Vulkan SDK, Mesa compilation | BLOCKED |
| Android APK, Redmi / Pad 7 hardware | NOT_RUN |
| Real thermal measurements | NOT_AVAILABLE |

**DE:** Vulkan-Speichertransfer und Pixelprüfung, lesender Thermal-Check sowie sichere Recovery-Statusprüfung. Keine Systemtreiberänderungen. **EN:** Vulkan image transfer and verified readback, read-only thermal checks and recovery state inspection. No system driver changes.

```sh
python benchmark/icd_lab.py swiftshader
python benchmark/icd_lab.py lavapipe
python benchmark/thermal.py --count 3 --interval 1
python profile_recovery.py status .cryo-state .cryo-vault
```

[Lab guide / Laboranleitung](docs/V05-LAB.md) · [Raw test evidence](evidence/v05/) · [Verification ledger](evidence/STATUS.md)

The standalone x86-64 Linux test uses a narrow Vulkan ABI subset, not a replacement SDK; only trusted installed software ICDs. APK, physical devices, full SDK build, Mesa compilation and remote CI are still pending. No measured hardware speedup or release.

## Quickstart / Schnellstart

Requires Python 3.10+; no third-party Python packages. Open `studio/index.html` locally in a browser; GitHub source rendering does not run the Studio.

```sh
python gpu_lab.py list
python gpu_lab.py catalog
python gpu_lab.py probe
python gpu_lab.py adb-probe
python gpu_lab.py plan --device "Xiaomi Pad 7" --gpu "Adreno 732" --mode gaming
python gpu_lab.py install --device "Redmi Note 12 Pro 5G" --gpu "Mali-G68 MC4" --mode eco --state .cryo-state
python gpu_lab.py rollback --state .cryo-state
python -m unittest discover -s tests -v
```

Install exports preferences to a **new user-owned directory only**. It does not install a GPU driver or apply system settings. ADB requires a connected, authorized device. Full native Vulkan diagnostics require Vulkan SDK headers and a compatible loader (`cmake -S native -B build && cmake --build build`). No root, kernel flashing, voltage changes, or driver replacements.

## v0.3 — Mobile & native lab / Mobil- und Native-Labor

[![Mobile lab](assets/mobile.svg)](docs/MOBILE-LAB.md) [![Mesa research](assets/mesa.svg)](mesa/README.md)

- Android diagnostic app source: Redmi Note 12 Pro 5G and Xiaomi Pad 7, OEM Vulkan only; no APK yet.
- Shared C/JNI Vulkan device and queue creation check; no rendering, dispatch or FPS claims.
- Isolated Linux Mesa build planner for Turnip, PanVK, RADV, ANV, NVK and software Vulkan; dry run by default.
- 25 Python tests and 4 JVM profile assertions passed locally. Native configure blocked by missing Vulkan SDK; Android and Mesa builds pending.

## v0.4 — Native runtime / Laufzeittest

[![Benchmark and recovery](assets/benchmark.svg)](docs/V04-LAB.md)

| Local evidence | Result |
|---|---|
| Python regression | 43/43 passed |
| Java profile checks | 4/4 passed |
| Native Linux loader-only build | CTest 1/1; Vulkan loader 1.4.309 |
| Installed Mesa EGL/OpenGL | 35/35 pixel checks; llvmpipe, CPU software only |
| Full Vulkan / upstream Mesa / APK | BLOCKED: missing development dependencies and DNS |
| Redmi / Pad 7 physical tests | NOT_RUN |

**DE:** Neue Gerätefreigaberegeln und wiederherstellbare Profil-Quarantäne, keine Systemtreiberänderungen. **EN:** Conservative device-report gates and reversible profile quarantine, no system driver changes.

Start: [v0.4 lab / Labor](docs/V04-LAB.md) · [Raw evidence](evidence/v04/) · [Device gates](docs/DEVICE-GATES.md).

## Architecture

- `profiles/`: exact named device/GPU metadata; all hardware tests pending.
- `backends.json`: upstream research catalog, not a compatibility guarantee.
- `gpu_lab.py`: CLI/SDK, Linux DRM detection, Android property probe, profile export/rollback, matched benchmark statistics.
- `native/`: Vulkan physical-device and logical-device/queue probe source, not a custom driver.
- `studio/`: offline editor and export, no application of preferences.
- `docs/`: 100-phase roadmap, DE/EN masterclass and hardware gates.
- `agents/`: bounded contributor roles; no autonomous agents launched.
- `.github/workflows/`: proposed CI; remote run pending.

## Status / Stand

See [local evidence](evidence/STATUS.md). OEM drivers stay intact. Firmware, kernel UAPI, exact chipset and loader compatibility must be established before native backend changes. No measured GPU speedup. No distribution of proprietary driver binaries. No production release.
