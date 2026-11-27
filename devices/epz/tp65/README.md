# EPZ TP65

**Verified on firmware 0.4.** This USB DAC exposes a vendor HID command interface alongside its audio function. Windows HID and Android USB Host testing verified ten-band PEQ reads, selective Peak and shelf writes, RAM apply, and persistence of readable reports after disconnect/reconnect. This entry covers one tested unit. See [test results](test-results.md).

| Identity | Value |
|---|---|
| USB vendor and product IDs | `3302:4325` |
| Generic manufacturer and product strings | `EPZ Technology` / `TP65` |
| USB device version | `0x0001` |
| Tested firmware | `0.4` |
| Windows command collection | HID interface `MI_00`, usage page `0x000C`, usage `0x0001` |
| Android endpoints | HID interface 0, interrupt IN `0x86`, OUT `0x05` |
| Reports | 64 bytes in each direction including ID `0x4B`. Windows feature-report length 0. |

The [USB descriptor summary](usb-descriptors.json) records the available fields. The raw HID report descriptor, complete USB Audio Class descriptors and chipset are unknown. Implementations should check product identity as well as VID/PID because reference applications associate the same identifiers with a shared device profile.

- [Protocol and annotated frames](protocol.md)
- [Capabilities and limits](capabilities.md)
- [Hardware validation and reproduction](test-results.md)
- [Known issues and open questions](known-issues.md)
- [Evidence and attribution](references.md)
