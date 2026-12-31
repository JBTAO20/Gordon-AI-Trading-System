[![Python Tests](https://github.com/JBTAO20/Gordon-AI-Trading-System/actions/workflows/tests.yml/badge.svg)](https://github.com/JBTAO20/Gordon-AI-Trading-System/actions/workflows/tests.yml)

# Gordon

**AI-assisted algorithmic trading and automation system**

A personal software engineering project by Jed Barton.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Status](https://img.shields.io/badge/status-in%20development-blue)

## About Gordon

Gordon is an automated trading system under development for the Bittensor subnet ecosystem. Its intended purpose is to collect and analyse blockchain and market data, use technical indicators to identify trading opportunities, and automate trading decisions within defined risk controls. I am developing it using Python, Ubuntu and AI-assisted coding workflows, including Hermes and large language models.

A central engineering challenge is making the system use reliable data, recognise unsuitable conditions and avoid taking trading actions when its checks have not passed. The project combines trading research with data engineering, software validation and controlled automation. The intended trading functionality is a development goal, not a claim of completed or live operation.

This repository is a public case study, not the original trading system. It includes a runnable Python example using synthetic data, automated tests, an architecture overview and selected historical troubleshooting evidence. The original codebase and operational configuration remain private.

## Technical areas

| Area | Project experience |
| --- | --- |
| Python | Data processing, typed functions, validation and regression tests |
| Linux | Ubuntu development environment and command-line workflows |
| Data engineering | CSV and JSON processing, time windows, caching and input validation |
| Automation | Readiness checks, offline simulations and diagnostic reporting |
| AI-assisted development | AI coding tools, implementation review and checking results against requirements |
| Testing | Boundary conditions, invalid inputs and protected-file integrity comparisons |

## Architecture

```mermaid
flowchart TD
    A[Historical snapshot rows] --> B[Parse and group data]
    B --> C[Validate completed intervals]
    C --> D[Shared cache and diagnostics]
    D --> E[Consumer checks freshness and bounds]
    F[Proposed actions] --> G[Readiness and safety checks]
    G --> H[Offline simulation]
    H --> I[Protected-file comparisons and report]
```

The two paths above group selected components by responsibility. They do not represent a single deployed service. See [architecture notes](ARCHITECTURE.md) for details.

## Run the public demonstration

Requires Python 3.10 or newer. No third-party dependencies, credentials or network access are required.

```bash
python3 demo.py
python3 -m unittest -v test_demo
```

Expected demonstration output:

```text
Complete: usable for analysis
Fresh but open: invalid or unfinished interval
At deadline: expired
```

The example demonstrates why recently created data is not necessarily complete, and why the exact expiry boundary matters. A sample accepted by the example is only eligible for analysis; it does not authorise any trading action.

The test suite covers six cases, including expiry boundaries, unfinished intervals, future creation times and invalid lifetimes. GitHub Actions is configured to run the tests automatically when changes are pushed.

## Selected project evidence

| Engineering challenge | Recorded outcome |
| --- | --- |
| Data validation and cache boundaries | A historical deterministic fixture report recorded zero failures. |
| Controlled execution | One recorded offline simulation blocked 34 proposed entries, with zero eligible for execution. |
| Integrity checking | The same simulation reported no changes to the named protected files. |
| Historical provenance | A review found that earlier evidence referred to a different historical target. Verification for the intended target remains incomplete. |

These are historical findings reported in existing project records, not new production tests. The six public tests exercise only the standalone demonstration. See [testing and troubleshooting](EVIDENCE.md) for the limitations and reasoning behind each example.

## Current status

Gordon remains under active development. Data processing and validation components have been implemented, and offline simulations have been recorded. Historical data verification is incomplete. Production readiness, live trading performance and profitability have not been established.

## My approach to AI-assisted development

I use AI coding tools to help explore technical problems, develop implementations and understand unfamiliar concepts. AI also helped prepare this public example, its tests and documentation. I do not claim to have written every line independently or trained a machine-learning model.

My aim is to build on this experience in a junior technology role, improve my independent programming ability and learn established engineering practices. I am particularly interested in AI automation, software testing and data-driven systems.

## Repository guide

- [ARCHITECTURE.md](ARCHITECTURE.md): System components and data flow
- [EVIDENCE.md](EVIDENCE.md): Historical testing and troubleshooting case studies
- [demo.py](demo.py): Runnable synthetic-data example
- [test_demo.py](test_demo.py): Automated unit tests
