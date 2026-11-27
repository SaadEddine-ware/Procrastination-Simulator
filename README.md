<p align="center">
  <img src="./assets/procrastination-simulator-banner.svg" alt="Procrastination Simulator: a terminal CLI that generates convincing fake deep-work progress" width="100%">
</p>

<p align="center">
  <strong>Look productive. Be lazy. Nothing here actually gets done.</strong>
</p>

<p align="center">
  <img alt="Version 1.0.0" src="https://img.shields.io/badge/version-v1.0.0-febc2e?style=for-the-badge&labelColor=0d1117">
  <img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-28c840?style=for-the-badge&labelColor=0d1117">
  <img alt="Standard library only" src="https://img.shields.io/badge/dependencies-stdlib%20only-00ffcc?style=for-the-badge&labelColor=0d1117">
  <img alt="License GPL-3.0" src="https://img.shields.io/badge/license-GPL--3.0-ff2e88?style=for-the-badge&labelColor=0d1117">
  <img alt="Joke project" src="https://img.shields.io/badge/type-joke%20project-8b949e?style=for-the-badge&labelColor=0d1117">
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#what-it-does">What it does</a> •
  <a href="#install">Install</a> •
  <a href="#usage">Usage</a> •
  <a href="#behavior-notes">Behavior notes</a> •
  <a href="#troubleshooting">Troubleshooting</a> •
  <a href="#development">Development</a>
</p>

---

## Overview

**Procrastination Simulator** fills your terminal with impressive-sounding but entirely fake work: quantum recalibration, neural pruning, blockchain validation, and animated progress bars. It is a joke utility for looking busy while a real job runs in the background.

No files are processed, no CPU-heavy work is performed, and the final summary says so.

<p align="center">
  <img src="./assets/procrastination-simulator-demo.svg" alt="Terminal demo of fake tasks and animated progress bars" width="900">
</p>

<details>
<summary><strong>Text transcript</strong></summary>

```text
$ procrastinate -d 10 -t 3
 Procrastination Engine v1.0
 Running intensive background processes...

 [ 1/3] Re-calibrating quantum entanglement matrices...  (crunching numbers)
  [##############################] 100%

 Session complete: 10.0s of convincing productivity.
 (Nothing was actually accomplished.)
```

</details>

## What it does

- **Fake tasks** - randomly chosen from quantum, neural, system, blockchain, and AI categories.
- **Progress phrases** - a second random pick adds text such as "hold tight" or "consulting the oracle".
- **Animated bars** - a 30-character bar advances over 20 steps for each task.
- **Time or task limits** - stops at the configured duration or after the configured number of tasks.
- **Forever mode** - keeps going until Ctrl+C.
- **Clean exit** - SIGINT stops the loop and prints the same summary as a normal finish.

## Why use it

- **Cover a slow build** - keep the terminal busy while something else runs.
- **Break the ice** - a small, obviously fake productivity toy.
- **Terminal effects** - a compact example of `time.monotonic()`, signal handling, and carriage-return animation.

## Install

### Requirements

| Requirement | Details |
|---|---|
| Python | 3.9+ (`requires-python` in `pyproject.toml`) |
| Dependencies | None at runtime; uses `argparse`, `random`, `signal`, `sys`, and `time` |
| Package index | Not currently published on PyPI; install from source |

### From source

```bash
git clone https://github.com/SaadEddine-ware/Procrastination-Simulator.git
cd Procrastination-Simulator
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e .
procrastinate --help
```

## Usage

```bash
procrastinate              # 60 seconds, 10 fake tasks
procrastinate -d 300       # about five minutes of fake work
procrastinate -t 20        # up to 20 fake tasks
procrastinate -d 30 -t 4   # combine both limits
procrastinate --forever    # run until Ctrl+C
```

| Flag | Default | Description |
|---|---:|---|
| `-d`, `--duration` | `60` | Maximum run time in seconds |
| `-t`, `--tasks` | `10` | Maximum number of fake tasks |
| `--forever` | off | Ignore the normal limits and run until interrupted |

## Behavior notes

- Each task delay is a random value between 1.5 and 4.0 seconds, capped so the run fits inside the remaining duration. If the remaining delay drops below 0.2 seconds, the loop stops early.
- Task names and progress phrases are chosen with `random.choice`, so two runs will differ.
- The progress bar uses a carriage return to redraw in place; terminals that do not support this will show stacked lines.
- Ctrl+C is handled through `signal.SIGINT`: the engine's running flag is cleared, an interrupt message is printed, and the session summary follows.
- The CLI exits with code 0. Regardless of the output, nothing is actually accomplished.

## Troubleshooting

<details>
<summary><strong><code>procrastinate</code> is not recognized</strong></summary>

Install the project with `python -m pip install -e .` in a virtual environment, or run the module from the repository root with `python -m procrastinator.cli`. The console script name is defined in `pyproject.toml`.

</details>

<details>
<summary><strong>The run ends almost immediately</strong></summary>

The engine stops when the computed delay falls below 0.2 seconds. Increase `--duration`, or lower `--tasks` so the time budget is spread across fewer tasks.

</details>

<details>
<summary><strong>Ctrl+C does not seem to respond</strong></summary>

The handler sets a stop flag, so the loop finishes the current progress step before printing the interrupt message. Give it a fraction of a second; the summary is printed after the loop exits.

</details>

## Development

```bash
git clone https://github.com/SaadEddine-ware/Procrastination-Simulator.git
cd Procrastination-Simulator
python -m pip install -e .
python -m pytest tests -q
```

The package has three small modules: `cli.py` for flags, `engine.py` for the render loop, and `tasks.py` for the fake task and phrase pools. There is no CI workflow in this repository.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
