# ContextZero

**[Try ContextZero in your browser ↗](https://arihaanbhambri.github.io/contextzero/)** · No installation or account required.

The timeout example turns 83 lines into 5. Try it with your own log and review the result before sharing.

**[Download the source](https://github.com/arihaanbhambri/contextzero/archive/refs/heads/main.zip)** · [Offline demo](#try-it-without-python) · [CI checks](#check-a-build-in-ci)

## Turn two logs into a pull request summary

Extract the source and run this from the project folder with Python 3.10+ (Windows users can replace `python3` with `py`).

```sh
python3 pr_summary.py previous.log sample.log > summary.md
```

| Severity | Code | Before | After | Change | First line now |
| --- | --- | ---: | ---: | ---: | ---: |
| error | CS0246 | 0 | 2 | +2 | 4 |


[Connect Claude Code, Cursor or VS Code with Copilot](EDITORS.md) · [Reproduce the numbers](benchmark.py) · [Compare tools](EDITORS.md#which-tool-fits)

![ContextZero benchmark. 10,000-line retry storm saves 99.95% of characters, mixed log 56.46%, unique log 0%.](contextzero.gif)

Three synthetic logs, 10,000 lines each. No truncation. These are character counts, not API cost estimates.

**Install the CLI** in a Python 3.10+ virtual environment after reviewing the source.

```sh
python -m pip install https://github.com/arihaanbhambri/contextzero/archive/refs/heads/main.zip
```

Run `czero demo`. For the optional MCP server, use the [source setup](EDITORS.md). By default the assistant receives diagnostic counts from one log you choose.
Paste the reviewed table into a pull request. The [script](pr_summary.py) skips unchanged counts and omits paths and message bodies. The two matching lines here describe one missing type. Use the original log to confirm the cause.

**Compare build logs locally or trim repeated lines before asking an AI for help.**

## Try it without Python

[Download the offline workbench](https://github.com/arihaanbhambri/contextzero/raw/refs/heads/main/workbench.html) and open the saved HTML file in your browser. Choose **Timeout**, then **Collapse repeats**. The sample shrinks from 83 lines to 5. You can still see the timeout and how many times the connection retried.

## Check a build in CI

After [downloading the source](https://github.com/arihaanbhambri/contextzero/archive/refs/heads/main.zip) and extracting it, run this from the project folder with Python 3.10+ (use `py` on Windows).

```sh
python3 contextzero.py compare previous.log sample.log --fail-on-increase
```

| Try these files in order | What changes | Exit code |
| --- | --- | --- |
| `previous.log sample.log` | CS0246 rises from 0 to 2 | 1 |
| `sample.log previous.log` | CS0246 falls from 2 to 0 | 0 |
| `sample.log sample.log` | No change | 0 |

The check flags any group that grows, even if the total falls. Exit code 2 means the comparison failed. Keep your build’s own pass/fail check in place. [Team setup and PowerShell examples](TEAM.md)

**What changed between the last green build and this one?**

ContextZero compares two build logs by diagnostic code. It shows which counts changed and where to start reading. The comparison runs locally and leaves file paths and message bodies out of the results.

[Team setup](TEAM.md) · [Website](https://sites.google.com/view/contextzero/home) · [Offline workbench](https://github.com/arihaanbhambri/contextzero/raw/refs/heads/main/workbench.html) · [Report a bug](https://github.com/arihaanbhambri/contextzero/issues)

## Run the example

[Download the source](https://github.com/arihaanbhambri/contextzero/archive/refs/heads/main.zip), extract it, and open a terminal in the folder containing `contextzero.py`. Python 3.10 or later is enough. There’s nothing to install.

```powershell
py contextzero.py compare previous.log sample.log
```

On macOS or Linux, replace `py` with `python3`.

```text
error CS0246: 0 -> 2 (first at line 4)
```

Both builds have the same nullable reference warning, so it drops out of the comparison. The new build mentions CS0246 twice. Look at [lines 4 and 5](sample.log#L4-L5) and you’ll see why. The compiler reported one missing type and the build runner repeated the message.

To inspect those lines with nearby context, run

```powershell
py contextzero.py triage sample.log --find CS0246 --context 1
```

**What the comparison misses.** If one CS0246 disappears and another takes its place, the count stays the same. Always check the build result and original log before closing an issue.

## Install the short command

In a virtual environment, install the current source with pip. For repeatable builds, use a reviewed [release](https://github.com/arihaanbhambri/contextzero/releases) at version 0.4.0 or later.

```sh
python -m pip install https://github.com/arihaanbhambri/contextzero/archive/refs/heads/main.zip
czero demo
```

| What you need | Command |
| --- | --- |
| Changed counts only | `czero compare previous.log sample.log` |
| Counts without message text | `czero report build.log` |
| Machine-readable output | `czero report build.log --format json` |
| A nonzero status on error matches | `czero report build.log --fail-on error` |
| Warnings and failures with context | `czero triage build.log --max-chars 4000` |
| A custom phrase, ignoring case | `czero triage build.log --find "missing config" --context 3` |
| Shorter repetitive output | `czero pack build.log --no-metrics` |

File input and stdin accept up to 16 MiB of UTF-8 or BOM-marked UTF-16. Use `-` for stdin. The offline workbench offers keyword search and compression. Code reports, JSON and custom search are CLI features.

## Before sharing a log

Start with `report`. Its output contains counts, severity, recognized codes and line numbers. It omits message bodies and file paths. Review even this summary before sharing externally.

`triage` and `pack` return excerpts. They mask common credential patterns on a best-effort basis and can discard useful information. Never assume an excerpt is safe to publish. Keep the original log private. Treat pasted text as untrusted input, especially when using coding agents.

## Other tools

- `czero focus "search phrase"` finds source excerpts in a Git project.
- `czero remember "decision"` and `czero recall` store and review local notes.
- `czero stats` reports local character counts. Token estimates are approximate.
- `czero run -- COMMAND` runs a noninteractive process. Failures and binary output may pass through unmasked.
- `czero hook install` modifies local Claude Code settings and enables checkpoint capture. Review your team's retention requirements first.

## Contributing

Run `python -m unittest -v test_cli` from the repository root. For new log formats, include a small synthetic example and expected output. Never attach a private build log. [Development and security notes](TEAM.md#development).

The root Python module is the current distribution. The older ContextZero.zip is the archived 0.2.0 modular edition.
