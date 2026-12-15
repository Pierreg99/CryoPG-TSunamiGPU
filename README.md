# CryoPG-TSunamiGPU

**DE:** Nicht-invasive GPU-Engineering-Plattform (früher CryoPG-GPU-DriverLab).
**EN:** Non-invasive graphics engineering platform (formerly CryoPG-GPU-DriverLab).

> **Partial migration / Teilmigration.** This branch is not the complete runnable v0.10 project and does not contain v0.11. The native Vulkan implementation, full SDK, tests, CI and Android source are pending transfer. No release or hardware-driver replacement.

[Migration status / Migrationsstatus](docs/import-v010/STATUS.md) · [Masterclass DE/EN](docs/MASTERCLASS.md) · [v0.10 laboratory](docs/V010-LAB.md) · [Historical evidence](evidence/STATUS.md)

| Target device | Status |
|---|---|
| [Redmi Note 12 Pro 5G](profiles/redmi-note-12-pro-5g.json) | Mali-G68, device tests pending |
| [Xiaomi Pad 7](profiles/xiaomi-pad-7.json) | Adreno 732, device tests pending |

The transferred device gate checks reported metadata only. It never authorizes driver changes. Historical documents refer to files not yet transferred. Earlier local SwiftShader results are not remote CI or hardware verification.
