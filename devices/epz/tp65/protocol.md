# TP65 protocol on firmware 0.4

## Framing and initialization

**Verified (E1, E4, E6).** Commands use 64-byte HID reports including report ID `4B` at byte 0. On Android the tested path uses interface 0 and interrupt endpoints IN `86` and OUT `05`. Windows uses the matching HID collection. APIs that pass the report ID separately take the remaining 63 bytes. The tested clients identify the device, open the interface and query firmware before reading or configuring PEQ. Those sessions succeeded without a separate initialization command. Whether other modes need initialization is unknown.

Offsets are zero-based in the full report. Multi-byte numeric fields below are little-endian. Zero-pad the listed request prefixes to 64 bytes. No checksum field appears in the validated frames.

## Reads

These request/reply pairs worked on firmware 0.4. Utility reads were tested on Windows. The firmware, index, bands and preamp form the 13-response snapshot tested on both hosts (E1, E4, E6).

| Purpose | TX prefix (hex) | Reply fields |
|---|---|---|
| Firmware | `4B 80 0C 00` | `4B 80 0C 00 30 2E 34`, ASCII `0.4` at bytes 4–6 |
| Slot/index candidate | `4B 80 09 00` | Identical to the band-0 query and raw reply, including zero at byte 36 |
| PEQ band | `4B 80 09 00 00 ii 00` | `4B 80 09 00 00 ii 00 00` followed by fields below, `ii` = 0–9 |
| DAC offset / preamp | `4B 80 03 01` | `4B 80 03 02 00 00` observed. Nonzero encoding unresolved |
| DAC filter | `4B 80 11 01` | Command echo `11`, bytes 4–5 read as signed LE16 value 1 |
| Work mode | `4B 80 1D 01` | Command echo `1D`, bytes 4–5 read as signed LE16 value 1 |
| Output mode | `4B 80 19 01` | Command echo `19`, bytes 4–5 read as signed LE16 value 1 |
| Channel balance | `4B 80 16 04 cc 00` | Command echo `16`, channel echo for `cc` = 0 or 1, bytes 6–7 were zero |

## Band report and write

**Verified frame and round-trip fields (E2, E5, E6).** Read reply header `4B 80 09 00 00 ii 00 00`. Write header `4B 01 09 18 00 ii 00 00`. The following fields are shared in the tested transfer pairs.

| Offset | Field | Encoding |
|---|---|---|
| 5 | Band index | Unsigned byte, 0–9 |
| 8–27 | Biquad coefficients | Five signed LE32 Q2.30 words, divide by 2³⁰. The tested encoder uses normalized `b0, b1, b2, -a1, -a2` |
| 28–29 | Center frequency | Unsigned LE16, Hz |
| 30–31 | Q metadata | Unsigned LE16, divide by 256 |
| 32–33 | Gain | Signed LE16, divide by 256 for dB |
| 34 | Filter type | 1 Low Shelf, 2 Peak, 3 High Shelf |
| 35 | Band offset field | Zero in tested bands |
| 36 | Slot/index candidate | Zero in tested bands |
| 37–63 | Tail | Zero in tested PEQ band reports |

The [sanitized shelf packet extract](captures/test4-shelf-frames.txt) shows full request and reply bytes for the two controlled shelf writes. In the Low Shelf frame, `64 00 B6 00 00 FA 01 00 00` at bytes 28–36 decodes to 100 Hz, Q register 182, −6 dB, Low Shelf, zero offset and zero slot byte. In the High Shelf frame, the metadata starts with `A0 0F` (4000 Hz) and uses type `03`.

**Inferred encoding model (E5, E6, R1, R3).** The baseline flat Peak coefficient words match the RBJ biquad calculated at 96 kHz and Q 0.75, while the metadata is 182/256. Contour uses a 96 kHz coefficient design independently of the Q register rounding. For the two shelves, its design uses editor Q 0.71 in the slope expression `sin(w)/2 × sqrt((A + 1/A) × (1/Q − 1) + 2)`, with `A = 10^(gain/40)` and `w = 2πf/96000`. Both wire coefficient sets matched the calculated Q2.30 values and stored Q register 182. The design rate describes coefficient generation. The active DSP sample rate and audible shelf-Q convention remain unknown.

## Sequencing, errors and persistence

**Verified on the tested states (E2, E5, E6).** Read firmware, index candidate, all ten bands and DAC offset on a fresh session. Retain the full original replies privately. Send only the intended band frames, one at a time, then one 64-byte RAM apply frame `4B 01 0A 04 00 00 FF FF` padded with zeros. Read the complete snapshot again and compare the intended payloads and untouched full reports. The tested Contour policy uses a 20 ms gap between band frames, 120 ms after the last band and 250 ms after apply. These are working application choices. Minimum device timing is unknown.

Serialize requests and check length, report ID, opcode, echoed command and relevant index before consuming replies. Use bounded timeouts. The tested Contour transport can retry reads (up to three 200 ms attempts). A timed-out or ambiguous configuration write calls for a state assessment through readback before any further mutation. Automatic write replay is unsafe for these procedures.

Windows restored changed bands from original bytes 8–36 under the write header, verified a full snapshot after each write, applied once, and checked again after replug. Rebuilding from displayed parameters produces different coefficient bytes in some flat bands. Replug persistence was verified without an explicit flash command. Internal persistence mechanism, hold-up power and indefinite unpowered retention are unknown.

Evidence IDs resolve in [references](references.md).
