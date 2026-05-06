# tasktracker

A tiny CLI task tracker that stores tasks in a local JSON file.

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```bash
tasktracker add "Write the report"
tasktracker list
tasktracker done 1
tasktracker remove 1
```

Tasks are saved to `~/.tasktracker.json` by default. Override with the `TASKTRACKER_FILE` environment variable.

## Development

```bash
pytest               # run tests
ruff check .         # lint
```
