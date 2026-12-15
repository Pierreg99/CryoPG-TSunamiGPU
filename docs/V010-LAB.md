# v0.10 · Generated mipmaps and Compute16384 / Mipmap-Erzeugung und Compute16384

## Native lab / Natives Labor

Linux x86-64, trusted installed software ICD only, bounded fixture. No driver installation. / Nur Linux x86-64 und vorhandener vertrauenswürdiger Software-ICD. Keine Treiberinstallation.

```sh
python native/shaders/generate.py --check --binary-dir /tmp/cryo-v010-spv
python benchmark/icd_lab.py swiftshader --genmip
python benchmark/icd_lab.py swiftshader --trilinear
python benchmark/icd_lab.py swiftshader --compute16384
python -m unittest discover -s tests -v
```

Only the 2×2 RGBA8 base level is uploaded (16 bytes). Check optimal-tiling format feature bits, transition base to transfer-source, blit to the 1×1 level via `vkCmdBlitImage` with linear filtering, then transition both levels to shader-read-only. The explicit-LOD shader selects the generated level. A separate trilinear fixture uses linear min/mag and linear mipmap filtering at explicit LOD 0.5. The reference checks both channels with ±1 byte tolerance and checks the triangle/background boundary. Generation happens once per test process (first iteration); subsequent iterations sample the generated levels. Timed samples measure submission/readback and validation, not mip generation alone. / Nur die Basisstufe wird hochgeladen; die kleinere Stufe entsteht per Vulkan-Blit. Trilineare Filterung mischt bei LOD 0,5 die beiden Stufen. Die Mipmap-Erzeugung geschieht einmal pro Prozess. Gemessene Werte sind keine isolierten Blit-Laufzeiten.

Each graphics run validated 15 × 4096 pixels. Compute dispatches 16,384 one-invocation workgroups and checks `3*i+7` for every value, 245,760 in 15 iterations. Host-visible output is poisoned before each dispatch. This is native Vulkan on SwiftShader CPU software, NOT physical GPU execution. Multi-pass graphics with inter-pass render targets remains OPEN. / Keine physische GPU-Abnahme; echte Renderziel-Weitergabe zwischen Render-Pässen bleibt offen.

References: [Khronos mipmap tutorial](https://docs.vulkan.org/tutorial/latest/09_Generating_Mipmaps.html), [vkCmdBlitImage](https://docs.vulkan.org/refpages/latest/refpages/source/vkCmdBlitImage.html).

## Cache / Cache-Integrität

Use the private-directory procedure from [v0.9](V09-LAB.md). Persistent runner additionally parses the version-one 32-byte Vulkan header and records vendor/device/UUID; the native replay still compares it with fresh driver-produced header bytes. Separate invocations verified create/replay, both 15/15; only a 32-byte SwiftShader header was returned. No speedup, cross-driver import, adversarial writer, or production eviction guarantee. / Header und Identität werden geprüft; keine Beschleunigung oder produktive Cache-Verwaltung nachgewiesen.

## Thermal and recovery / Thermik und Wiederherstellung

Host Java thermal monitor now latches unsafe state at a 10-second monotonic diagnostic deadline. Seven added assertions use a deterministic fake clock. Cooperative cancellation at the next check, not a forced interrupt of driver calls. APK/JNI lifecycle and real Xiaomi thermal sensors NOT_RUN. Recovery read-only reconciliation flags a matching restore commit without a matching checkpoint commit. Files are retained. / Ein fehlender Checkpoint-Beleg führt zur manuellen Prüfung; keine automatische Löschung. Keine Stromausfall- oder Systemtreiber-Recovery-Abnahme.

## Acceptance / Abnahme

See [raw evidence](../evidence/v010/) and [ledger](../evidence/STATUS.md). Shader fixture reproducibility and actual validation-layer runs passed; standalone spirv-val and Vulkan CTS not run. CI commands expanded but not remotely executed. Lavapipe manifest, full Vulkan headers, Mesa source/Meson, Android SDK/NDK/ADB, physical devices unavailable; GitHub lookup 404. No APK, system driver, firmware modification, or hardware speedup. / Keine Veröffentlichung, Hardwarefreigabe oder ungeprüfter Merge.
