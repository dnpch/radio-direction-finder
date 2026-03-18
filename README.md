# Description
The repository is contained the Python scripts related to study radio direction finding techniques and algorithms.

# Requirements
- Git
- `pyenv`
- `poetry`

# Install and build
1. Clone the repository
2. Install the required Python version via `pyenv` and command
```bash
$ pyenv install 3.11
```
3. Expand the environment with the following command
```bash
$ poetry install
```
4. Run any presented python script with the following command
```bash
$ poetry run python [script]
```

# Run scripts
In order to run any script in the repository, use the following command template for
`check_env.py` Python script to verify the installation process:
```bash
$ poetry run python check_env.py
```

# Useful list of commands

Setup poetry to contain .venv in project folder
```bash
$ poetry config virtualenvs.in-project true --local
```

Remove old `external` environment
```bash
$ poetry env remove python
```

Install dependencies and create .venv folder
```bash
$ poetry install
```

Check, that path inside the project
```bash
$ poetry env info --path
```

To add the library to the project (for example, numpy)
```bash
$ poetry add numpy
```

Add the specified version of library
```bash
$ poetry add flask@^2.0.0
```