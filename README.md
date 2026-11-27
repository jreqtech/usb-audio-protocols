# USB Audio Protocols

An independent technical reference for developers implementing support for USB audio hardware. Maintained by **JReqTech**, this repository documents device identification, protocol fields, hardware tests and failure cases so developers can build their own implementations.

The scope includes DACs, DSP cables, DSP-equipped IEMs and DAPs. Topics can include identification, audio routing, gain, equalization and device state. JReqTech maintains this research independently of manufacturers and audio applications.

| Manufacturer | Model | Documented functionality | Tested firmware | Research status |
|---|---|---|---|---|
| EPZ | [TP65](devices/epz/tp65/README.md) | HID transport, device and utility reads, ten-band PEQ, selective writes, RAM apply and raw restoration | 0.4 | Bounded Windows and Android tests verified. Acoustic shelf Q, slots and other features remain open. |

Entries distinguish direct hardware validation, capture observations, inferences and open questions. Device coverage describes the tested hardware and firmware. See the [contribution guide](CONTRIBUTING.md) for evidence and privacy requirements.

Original documentation, including the authored device records, is licensed under [CC BY 4.0](LICENSE). Original source and example scripts are licensed under the [MIT License](LICENSE-CODE). Linked upstream material retains its own terms. The TP65 entry credits [JReqTech, Contour and other contributors](devices/epz/tp65/references.md).
