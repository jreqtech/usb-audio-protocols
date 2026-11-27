# Offline band decoder

`decode_band.py` uses Python 3 and the standard library. It adapts the original project's read-only field decoding to work with report-ID-inclusive hex input. It has no USB dependencies or hardware access. Use it with one full hex line from the [shelf frame extract](../captures/test4-shelf-frames.txt), omitting the TX/RX label.

```text
python decode_band.py "<64 hexadecimal bytes>"
```

The coefficients are emitted as signed Q2.30 integers. Divide by 2³⁰ for the normalized values. This decoder is exercised against captured reports offline. The original hardware diagnostics are separate.
