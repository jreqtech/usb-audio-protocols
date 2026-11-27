# SPDX-License-Identifier: MIT
"""Decode a TP65 PEQ read reply or band-write frame from hexadecimal text."""

import argparse
import json
import struct


def decode(frame):
    if len(frame) != 64 or frame[:5] not in (
        bytes.fromhex("4b 80 09 00 00"), bytes.fromhex("4b 01 09 18 00")
    ):
        raise ValueError("expected a documented 64-byte TP65 band frame")
    if frame[5] > 9 or any(frame[6:8]) or any(frame[37:]):
        raise ValueError("unexpected band index, header or padding")
    b0, b1, b2, minus_a1, minus_a2, frequency, q_raw, gain_raw, kind, offset, slot = (
        struct.unpack_from("<5iHHhBBB", frame, 8)
    )
    return {
        "index": frame[5],
        "frequency_hz": frequency,
        "q_raw": q_raw,
        "q": q_raw / 256,
        "gain_db": gain_raw / 256,
        "type_code": kind,
        "band_offset_byte": offset,
        "slot_candidate_byte": slot,
        "coefficients_q30": [b0, b1, b2, minus_a1, minus_a2],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hex_report", help="64 bytes in hex, excluding any TX/RX label")
    args = parser.parse_args()
    try:
        result = decode(bytes.fromhex(args.hex_report))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
