# Capabilities and boundaries

| Feature | Confidence and evidence |
|---|---|
| Ten indexed PEQ bands | **Verified** (E1, E4–E6). Indices 0–9. Baseline centers were 31, 62, 125, 250, 500, 1000, 2000, 4000, 8000 and 16000 Hz. Baseline gain was 0 dB and Q metadata was 182/256. |
| Selective reads, writes, RAM apply | **Verified** (E2, E5–E6). Peak, Low Shelf and High Shelf parameters and coefficient bytes read back after USB replug. Stages covered Peak gains −6, −4, −3, −2, −1, 0 and +1 dB across different bands, Low Shelf at 100 Hz/−6 dB and High Shelf at 4000 Hz/−6 dB, both with Q register 182. |
| Frequency, Q and gain resolution | **Inferred** from metadata (E1, E5–E6). Fields encode integer Hz, Q in units of 1/256 and gain in units of 1/256 dB. Acceptance or DSP response at every representable increment has not been tested. |
| Full parameter limits | **Unverified** on TP65. The shared catalog and Contour test profile use 20–20000 Hz, ±10 dB and Q 0.1–10 (R1–R2). These are reference limits. Test data covers the selected values above. Low Pass and High Pass are family candidates only. |
| Shelf behavior | **Verified** for bytes and reconnect persistence (E6). **Observed** subjective bass and treble attenuation. Exact acoustic Q and objective response are **Unknown**. |
| Band enable/disable and PEQ bypass | **Unknown**. Neutral Peaks at 0 dB served as enabled positions in the tested plans. Contour compacts a flat imported tail in its UI. Hardware disable semantics and alternate filter types remain unverified. |
| Hardware presets | **Unknown**. Index candidate zero was **Verified**, but the command duplicates the band-0 read. Preset count, names, selection and write behavior remain open. Contour profile labels are application-local. Official named catalog modes are application/cloud behavior identified by static investigation (E7). |
| Utility reads | **Verified** (E1). Filter, work mode and output returned raw value 1. Both balance readings and preamp were zero. Labels and writes remain incomplete. |
| Physical volume, microphone and broader device controls | Physical controls and host-independent volume retention were **Observed** by the owner (E7). Numeric volume protocol, notifications, microphone support and utility writes are **Unknown**. |
| Persistence and recovery | **Verified** for readable register/coefficient state after USB disconnect/reconnect and exact restoration (E2, E5–E6). Long unpowered retention, explicit flash and storage mechanism are **Unknown**. |

Evidence IDs resolve in [references](references.md).
