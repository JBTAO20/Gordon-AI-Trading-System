# Architecture | Trading system validation and simulation

Gordon is an automated trading system under development for Bittensor subnets. The selected components documented here support its data validation and offline trading simulation workflows. This diagram groups selected Python components by responsibility. It does not imply the two paths are wired into a single deployed service.

```text
Snapshot rows (CSV)                    Proposed actions (CSV)
        |                                        |
Parse timestamps and numbers           Inspect readiness and blocks
        |                                        |
Group by UTC interval                  Report safety vs readiness
        |                                        |
Validate completed intervals           Simulate each row offline
        |                                        |
Shared cache (JSON) + diagnostics      Compare protected file hashes
        |                                        |
Consumer checks age and bounds         Simulation summary for review
```

## Data path

The cache builder parses rows, handles duplicates and groups observations into time windows. It excludes invalid inputs and incomplete intervals. The cache carries timing metadata so a reader can check the result rather than relying solely on the writer. The implementation includes an atomic JSON writer to reduce the risk of readers seeing a partly written file.

**Why check twice?** A file written a moment ago may contain an interval still in progress. Age measures when the file was made; interval bounds describe the observations inside it. Checking one cannot substitute for checking the other.

## Simulation path

The readiness validator reads a proposed plan and reports whether safety conditions hold. The reviewed validator explicitly keeps paper readiness false. A separate simulation script reads the plan, records hypothetical outcomes and compares protected files before and after. It can write its own reports. A dry run is therefore different from a strictly read-only review.

## Scope of the public example

`demo.py` reduces the data path to two pure functions: check a fixed-length interval and decide whether a sample is usable for analysis. Times are synthetic integer ticks. There is no storage, external connection, action engine or access to Gordon. The example omits the real schemas, processing rules and operational settings.
