# Contribution

## What I Contributed

- Added module and function docstrings to `todo_app.py` so the commands are easier to follow.
- Wrote inline comments that explain the parsing and file rewrite steps in plain language.
- Locked the dependency list in `requirements.txt` so setup installs only what the app needs.
- Rebuilt `README.md` with a description, feature list, installation guide, usage examples and contribution info.
- Added type hints to each Typer command to make parameter and result types obvious.

## Process

I read through the code and existing docs in VS Code, taking notes on what felt unclear. For docstrings and comments, I left the behavior as-is and simply added short explanations. I followed the requested outline when reshaping the README so each section flowed nicely. The virtual environment (`.venv`) helped me double-check installs, and `pip freeze` confirmed the packages before I slimmed down the list. Git kept everything on the new `docs/update-documentation` branch.

## Challenges

- With no earlier documentation, I had to read through every function to figure out how the app worked before I could describe it.

## Learning

This work showed me how a bit of plain-language guidance makes a small CLI much easier to understand. Typer docstrings feed into the built-in help, and keeping dependencies light makes setup smooth. Even tiny scripts feel better when future readers get a few extra hints.

## Future Work

- Add a feature to keep the app running until the user chooses an exit option.
- Add an edit command so tasks can be updated without deleting and re-adding them.
- Add a search command to filter tasks by text or date.
- Add automated tests for each command to protect the current behavior.