# Evidence and attribution

JReqTech performed the TP65 investigation, Windows validation, Android hardware tests, cross-host packet checks and raw restoration. Chronosauros developed the TP65 integration and selective send path in Contour and contributed protocol comparisons and test builds. Prior implementations provided WalkPlay-family command and format references. Shared profiles and static analysis supply hypotheses, while direct TP65 tests establish the firmware-specific results here.

| ID | Evidence | Provenance |
|---|---|---|
| E1 | Windows HID enumeration, indexed PEQ and utility reads | JReqTech hardware validation. Device and read fields are summarized in [protocol](protocol.md) and the [USB summary](usb-descriptors.json). |
| E2 | Early Windows Peak write, replug and interrupted restore | JReqTech hardware validation. See [test results](test-results.md). |
| E3 | Read-only Windows recovery and fresh session | JReqTech hardware validation. See [known issues](known-issues.md). |
| E4 | Android read-only test with exact Windows comparison | Collaborative Contour/JReqTech validation. [Contour test2](https://github.com/Chronosauros/contour/releases/tag/v1.8.0-tp65test2) |
| E5 | Android selective Peak sends, Windows inspections and exact raw restore | Collaborative validation. [Contour test3](https://github.com/Chronosauros/contour/releases/tag/v1.8.1-tp65test3) |
| E6 | Android selective shelf sends and Windows 13-reply comparisons, raw restore and replug | Collaborative validation. [Sanitized capture extract](captures/test4-shelf-frames.txt) · [Contour test4 and expected frames](https://github.com/Chronosauros/contour/releases/tag/v1.8.1-tp65test4) |
| E7 | Vendor app behavior and physical volume observations | JReqTech static investigation and owner observations. Vendor code and materials are excluded. |
| R1 | Contour device record, design and integration | [Issue #6](https://github.com/Chronosauros/contour/issues/6) · [Pinned device record](https://github.com/Chronosauros/contour/blob/v1.8.1-tp65test4/devices/epz-tp65.json) · [Pinned encoder and send sequence](https://github.com/Chronosauros/contour/blob/v1.8.1-tp65test4/android/core/src/main/kotlin/io/github/chronosauros/contour/core/WalkPlay.kt) |
| R2 | WalkPlay family and shared profile references | [devicePEQ](https://github.com/jeromeof/devicePEQ), [eqcaps](https://github.com/potatosalad775/eqcaps), [Glacier EQ](https://github.com/Bukutsu/glacier-eq), [Audiocular Aura](https://github.com/ircama/Audiocular-Aura), [WalkPlay EQ Loader](https://github.com/devilAPI/walkplay-eqloader). Device recognition through a shared profile does not establish every device capability. |
| R3 | Biquad model and terminology | Robert Bristow-Johnson, [Audio EQ Cookbook](https://www.w3.org/TR/audio-eq-cookbook/) (W3C edition edited by Raymond Toy). |

Original full capture files and backups remain in private research storage. The included packet extract is a narrow export from JReqTech's already sanitized Android capture. Contour release notes describe software behavior and expected frames. Hardware results here come from the actual captured runs and comparisons. Upstream source and documents are linked and retain their original licenses.
