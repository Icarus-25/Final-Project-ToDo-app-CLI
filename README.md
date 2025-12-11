# Final-Project ToDo CLI

![Python](https://img.shields.io/badge/python-3.10%2B-blue) ![Typer](https://img.shields.io/badge/Typer-CLI%20Framework-brightgreen)

Simple command-line task manager built with Typer. Capture deadlines, review upcoming work, and prune completed items from a lightweight text-backed list.

This project stores tasks in a plain ``tasks.txt`` file while offering an ergonomic CLI with prompts, human-friendly output, and deadline awareness.

## Features

- Quick task capture with interactive deadline prompts.
- Human-readable output showing time remaining or overdue status.
- Simple text file storage that is easy to sync or inspect.
- Lightweight Typer CLI with auto-generated help and tab completion support.
- Cross-platform: runs anywhere Python 3.10+ is available.
- Easily scriptable for automation or integration into shell workflows.
- Minimal dependencies for fast setup.

## Installation

### Prerequisites

- Python 3.10 or newer.
- ``pip`` for dependency management.
- (Recommended) ``venv`` for an isolated virtual environment.

### Setup

1. Clone or download this repository.
2. Open a terminal in the project root (``Final-Project-ToDo-app-CLI``).
3. Create and activate a virtual environment (optional but recommended):

	```powershell
	python -m venv .venv
	.\.venv\Scripts\Activate.ps1
	```

4. Install the runtime dependency:

	```powershell
	python -m pip install -r requirements.txt
	```

## Usage

### Quick start

```powershell
python todo_app.py --help
```

You will see the available commands: ``add``, ``read``, and ``delete``.

### Common workflows

Add a task (you will be prompted for deadline details):

```powershell
python todo_app.py add "Prepare presentation"
```

List saved tasks with time remaining or overdue status:

```powershell
python todo_app.py read
```

Remove the third task in the list:

```powershell
python todo_app.py delete 3
```

Get Typer-generated help for a specific command:

```powershell
python todo_app.py delete --help
```

## Project Structure

```text
Final-Project-ToDo-app-CLI/
├── LICENSE
├── README.md
├── requirements.txt
├── tasks.txt            # Created automatically after the first task is added
└── todo_app.py          # Typer-based CLI entry point
```

## Development

### Run tests

No automated tests ship with the project yet. Once tests are added, run them with:

```powershell
python -m pytest
```

### Linting and formatting

Recommended tooling (install as needed) and commands:

```powershell
python -m pip install black ruff
ruff check .
black .
```

Feel free to adapt the tooling to match your workflow.

## Contributing

We welcome pull requests and issue reports. To contribute:

1. Fork the repository and create a feature branch.
2. Set up the development environment using the steps above.
3. Implement your changes, adding tests or documentation updates where helpful.
4. Run linting/formatting tools and the test suite before opening a PR.
5. Submit a pull request describing the motivation and testing performed.

For larger ideas, please open an issue first so we can discuss the approach.

## Contact

- Name: ________________________
- Email: ________________________
- Repository: https://github.com/Icarus-25/Final-Project-ToDo-app-CLI
