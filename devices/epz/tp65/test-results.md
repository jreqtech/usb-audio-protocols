# TP65 hardware validation

One EPZ TP65 running firmware **0.4** was tested. The Windows runs used native HID through project Python diagnostics. The Android runs used Android 16 and the exact Contour Beta tags below. The host model, device paths and raw backups are unnecessary to reproduce the procedure. Evidence IDs are defined in [references](references.md).

| Evidence | Procedure | Expected and observed result | Status |
|---|---|---|---|
| E1 | Windows HID inventory, then fixed firmware/PEQ and utility queries | Correct identity, ten indexed replies, index byte zero and the utility values documented in the [protocol](protocol.md) | Verified reads. Slot semantics and utility labels incomplete. |
| E2 | From the saved flat state, change Peak band 5 at 1000 Hz to −1 dB and apply, then replug | Only band 5 changed and its full report persisted. Raw restore transfer completed, but the index query timed out before restore apply. | Write and persistence verified. That restore run incomplete. |
| E3 | Read-only recovery on Windows | Bands 0–7 matched before band 8 timed out. A fresh session read matching bands 8–9. | All ten replies matched across sessions. No recovery apply in these runs. |
| E4 | Contour `v1.8.0-tp65test2` on Android, read before and after replug | Two sets of 13 complete replies matched each other and Windows. | Verified read-only path. |
| E5 | Contour `v1.8.1-tp65test3` selective Peak sends | At 1000 Hz, −1 and −6 dB targeted band 5. Three cuts at 250/1000/4000 Hz (−2/−4/−3 dB) targeted bands 3/5/7. Changing 1000 Hz to +1 dB targeted band 5. Contour flat targeted 3/5/7. Exact payloads and readable persistence matched the planned states on Android and Windows. | Verified. Extra owner-initiated listening edits changed bands 0/5 and were separately reconciled and restored. Final Windows replug matched all 13 original replies. |
| E6 | Contour `v1.8.1-tp65test4` Low Shelf, add High Shelf, then return to flat | Low Shelf 100 Hz/−6 dB targeted band 1, High Shelf 4000 Hz/−6 dB targeted band 7. Both used editor Q 0.71 and stored Q register 182. Flat return targeted 1/7. All three sends reported VERIFIED, full readback matched independent Windows checks and untargeted reports stayed byte-identical. | Verified. Windows restored raw bands 1/7 and applied once. After replug, all 13 full reports matched the original byte for byte. |

Test4 contained nine Android sessions with 164 TX and 156 RX reports, all 64 bytes. The difference comprised four band writes, three RAM applies and one timed-out read. A retry of the band-6 read succeeded during the flat replug. There were no write retries or flash commands. See the [two-shelf packet extract](captures/test4-shelf-frames.txt) and [timeout history](known-issues.md).

The owner reported subjective attenuation in the −6 dB Peak comparison and noticeable bass and treble attenuation with test4. Positive-gain playback was skipped. No objective DSP response was measured.

## Reproduce the bounded comparison

1. Check the device strings, VID/PID, HID identity and firmware against the [device record](README.md). With playback stopped and headphones or IEMs disconnected, collect the full read-only snapshot and preserve a private raw backup.
2. Confirm offset and slot byte are zero before reproducing the tested write path. On another starting state, first establish a new expected report set and a restore plan using that unit's own bytes. Match the specified indices and preserve every other band. For Contour test4, enabled profile rows map sequentially to hardware indices. Keep neutral rows that reserve earlier indices, and use manual 0 dB preamp.
3. With explicit approval, follow the [tested sequence](protocol.md#sequencing-errors-and-persistence). Compare all 13 responses after each stage and again after physical disconnect/reconnect. Record the raw coefficient fields, not just the app verification message. Use the [shelf extract](captures/test4-shelf-frames.txt) as a wire comparison for the two tested inputs.
4. Verify the expected pre-restore state and restore only the altered bands using that unit's backup. Verify after each restore transfer, after apply, and after the final replug. Stop on an unexplained mismatch or timeout and preserve the evidence. For acoustic validation, record a separately controlled output measurement.
