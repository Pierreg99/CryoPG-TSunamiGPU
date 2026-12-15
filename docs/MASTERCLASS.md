# GPU Engineering Masterclass · DE / EN

| Modul | Deutsch | English | Praxis / Lab |
|---|---|---|---|
| 01 | Hardware-ID und SoC | Device IDs and SoCs | `python gpu_lab.py probe` |
| 02 | OEM-Treiber und Kernel-ABI | OEM drivers and kernel ABI | Inspect `backends.json` and upstream sources |
| 03 | Vulkan Loader und ICD | Vulkan loader and ICD | `cmake -S native -B build` |
| 04 | Mali vs. Adreno | Mali versus Adreno | Match both Xiaomi profiles; reject swapped GPU |
| 05 | App-Qualität statt Systemtuning | App quality rather than system tuning | `plan` with all four modes |
| 06 | Installationsgrenzen | Installation boundaries | Export to new directory; rollback; tamper negative test |
| 07 | Frame-Pacing und p95 | Frame pacing and p95 | Compare matched frame time JSON |
| 08 | Energie und thermische Stabilität | Energy and thermal stability | Record ambient temperature and thermal policy; no overrides |
| 09 | Shader-Compiler und API-Tests | Shader compilers and API tests | Future: pinned Mesa build and CTS |
| 10 | Lieferkette und Release | Supply chain and release | Verify source license, SHA, driver ABI, recovery; no flash |

Benchmark schema: JSON object with `device`, `gpu`, `driver`, `workload`, `resolution`, `thermal_policy`, `settings`, `frame_ms` (at least three finite positive samples; use longer repeated trials for real measurements). `python gpu_lab.py compare baseline.json candidate.json` refuses unequal metadata. For driver changes, create a separately reviewed benchmark protocol with driver as treatment variable. No result validates a real GPU by itself.

Upstream: [Mesa](https://docs.mesa3d.org/systems.html), [Linux DRM](https://docs.kernel.org/gpu/), [Panfrost](https://docs.mesa3d.org/drivers/panfrost.html), [Freedreno](https://docs.mesa3d.org/drivers/freedreno.html), [NVK](https://docs.mesa3d.org/drivers/nvk.html), [RADV](https://docs.mesa3d.org/drivers/radv.html). Sources are references, not vendored source or validated binaries.

## Mobile and Mesa lab / Mobil- und Mesa-Labor

Read [Mobile Lab](MOBILE-LAB.md) for the Android build, physical-device evidence and OEM-only safety boundary. See [Mesa research](../mesa/README.md) for revision-specific dry-run commands. A successful queue check is not a GPU benchmark. / Ein erfolgreicher Queue-Test ist kein GPU-Benchmark.

## v0.4 / Native Runtime & Recovery

DE: [Labor](V04-LAB.md) mit Loader-Test, Mesa CPU-Benchmark, Gerätebericht und reversibler Profil-Quarantäne. EN: [Lab](V04-LAB.md) for loader, CPU Mesa benchmark, device report and reversible profile quarantine. Hardware acceptance remains pending.

## v0.5: Vulkan, thermals and recovery / Vulkan, Temperatur und Recovery

Work through the [bilingual v0.5 lab](V05-LAB.md). Distinguish an installed software ICD, a full SDK build, a Mesa source build and a physical GPU test. Compare only identical workloads and preserve raw evidence; thermal severity is not a GPU temperature.

Bearbeite die [zweisprachige Laboranleitung](V05-LAB.md). Unterscheide Software-ICD, SDK-Build, Mesa-Quellcode-Build und physische Hardware. Vergleiche identische Arbeitslasten und erhalte Rohdaten; ein Thermalstatus ist keine GPU-Temperatur.

## v0.6 — Native shader and atomic recovery lab / Shader und atomare Recovery

See [DE/EN v0.6 lab](V06-LAB.md) for executable SPIR-V rasterization, evidence interpretation, thermal listener limitations and Linux atomic profile restoration. Software ICD only; physical hardware and APK not verified.

## v0.7 — Compute & recovery journal / Compute und Recovery-Journal

[DE/EN v0.7 lab](V07-LAB.md): dispatch, SSBO readback, cache recreation, shader structure verification, recovery receipts and blocked device gates. No texture sampling or hardware claim.

## v0.8 — Sampled images, disk cache and recovery lifecycle / Texturen, Dateicache und Recovery

[DE/EN v0.8 lab](V08-LAB.md): upload a two-texel RGBA image, bind a combined sampler, validate every output pixel, scale compute to 256 workgroups and replay a temporary cache file in a new process. Journal checkpoint and restore separately; test interruption without destructive repair. Compare only identical workloads; native software success is not a Xiaomi GPU test. / Textur laden, Sampler binden, alle Pixel prüfen und Cache-Datei prozessübergreifend testen. Quarantäne und Wiederherstellung getrennt protokollieren; unklare Zustände manuell prüfen.

## v0.9 — Filter, mip & persistent cache / Filterung, Mipmap und Dauer-Cache

[DE/EN v0.9 lab](V09-LAB.md): verify two-axis interpolation, explicit mip level selection and 4,096 compute values. Practice private cache identity, immutable publication, digest refusal and lifecycle conflict review. GPU mip generation and full hardware validation remain open. / Zweiachsige Interpolation, explizite Mipmap-Auswahl und 4.096 Compute-Werte prüfen. Cache-Identität, unveränderliche Veröffentlichung, Integritätsfehler und Recovery-Konflikte üben. Keine Hardwarefreigabe.

## v0.10 — Generated mipmaps and bounded diagnostics / Mipmap-Erzeugung und begrenzte Diagnostik

[DE/EN lab](V010-LAB.md): check format capabilities and image layout transitions, generate a mip by Vulkan blit, validate LOD 0.5 trilinear sampling, scale the SSBO workload to 16,384 values, inspect the cache header and exercise a monotonic thermal deadline plus receipt reconciliation. / Formatmerkmale, Layoutwechsel, Blit-Mipmap, trilineare Filterung, Cache-Header und Sicherheitsregeln nachvollziehen. Software ICD only. Multi-pass, independent validator, APK and hardware remain unverified.
