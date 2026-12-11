# Local Todo CLI

A tiny real local command-line task manager. Python 3.11+, standard library only.

- Add: `python todo.py add "Write tests"`
- List: `python todo.py list`
- Tests: `python -m unittest -v`

Data: local JSON (default tasks.json, or --file). No services or credentials. Keep tasks.json out of Git. Existing add/list behavior must remain compatible. This folder is a runnable baseline, not an AI framework. No model behavior has been tested here. Copy the files to a new independent Git repository before exercising the framework. Do not work in the central template checkout.
