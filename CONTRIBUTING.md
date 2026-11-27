# Contributing

Use one directory per manufacturer and model. Start from the [device template](templates/device-documentation.md), then keep related findings together. Corrections should name the affected claim and provide the evidence or boundary that changes it.

For a new device or firmware revision, record model, USB vendor and product IDs, product strings, tested firmware, interface and endpoints, report framing and tool or software versions where available. Label descriptor summaries and distinguish them from full descriptor dumps. For each validation, describe the initial state, commands, expected and actual results, failures, restoration and reconnect conditions. Give packet offsets relative to a stated framing convention and provide sanitized extracts or stable upstream references.

| Confidence | Meaning |
|---|---|
| **Verified** | Confirmed through direct hardware testing |
| **Observed** | Present in a capture or log, with independent validation still pending |
| **Inferred** | Derived from observed behavior or protocol analysis |
| **Unverified** | A specific candidate or proposal awaits testing |
| **Unknown** | Evidence is insufficient |

Scope confirmed behavior to the tested firmware and conditions. Cite upstream discoveries and preserve discrepancies alongside later results. Keep application behavior separate from device behavior and subjective listening separate from objective measurement.

Submit only reviewed extracts. Remove account and machine details, paths, USB serials, unique identifiers, unrelated traffic, credentials, private endpoints, personal presets and correspondence. Inspect hex and binary regions as well as rendered text. Keep original captures, backups and vendor binaries outside the published tree. Review staged files before committing.

Examples should state dependencies and whether they have been hardware tested. Default to offline or read-only behavior. Any proposed hardware write example needs exact target validation, bounded parameters, explicit confirmation, a documented recovery path, and no automatic write retries. Preserve upstream licenses and prefer links to copies.
