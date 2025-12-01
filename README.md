# winzy-hotkeys

[![PyPI](https://img.shields.io/pypi/v/winzy-hotkeys.svg)](https://pypi.org/project/winzy-hotkeys/)
[![Changelog](https://img.shields.io/github/v/release/sukhbinder/winzy-hotkeys?include_prereleases&label=changelog)](https://github.com/sukhbinder/winzy-hotkeys/releases)
[![Tests](https://github.com/sukhbinder/winzy-hotkeys/workflows/Test/badge.svg)](https://github.com/sukhbinder/winzy-hotkeys/actions?query=workflow%3ATest)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/sukhbinder/winzy-hotkeys/blob/main/LICENSE)

Hotkeys with winzy

## Installation

First [install winzy](https://github.com/sukhbinder/winzy) by typing

```bash
pip install winzy
```

Then install this plugin in the same environment as your winzy application (the `winzy install` command is recommended):
```bash
winzy install winzy-hotkeys
```

## Usage

To get help type `winzy hotkeys --help`

### Tip
It is always good to see what commands are available and what they do.
To see all available commands, type `winzy --help`.
To see all hotkeys commands, type `winzy hotkeys --help`.

## Development

To set up this plugin locally, first checkout the code. Then create a new virtual environment:
```bash
cd winzy-hotkeys
python -m venv venv
source venv/bin/activate
```
Now install the dependencies and test dependencies:
```bash
pip install -e '.[test]'
```
To run the tests:
```bash
python -m pytest
```
