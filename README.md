# AST Security Linter: Python Static Analysis for Dangerous Code

A small Python AST security linter that flags banned imports and calls in source code before it runs, built with the standard library `ast` module for AI generated code checks.

Full write-up: https://muhammadrauf.com/python-ast-security-linter/

## Features

- Parses source with `ast.parse` and never executes the analysed code
- Flags `import os`, `import subprocess`, and `import sys`
- Flags `from subprocess import run` style imports on exact module match
- Flags direct `eval` and `exec` calls
- Flags direct attribute calls such as `os.system`
- Returns line, column, and message for each violation
- Returns syntax errors as a violation instead of raising
- No runtime dependencies beyond the Python standard library

## Installation

Requires Python 3.9 or newer. Clone the repository and run the demo:

```bash
git clone https://github.com/muhammadrauf786/AST-Security-Linter-Scratch.git
cd AST-Security-Linter-Scratch
python3 src/ast_linter.py
```

Optional test runner: `pip install -r requirements.txt` installs pytest 8.0.0. The tests also run with unittest.

## Usage

```python
from src.ast_linter import ASTSecurityLinter

linter = ASTSecurityLinter()
violations = linter.lint_code("import os\nprint(os.getcwd())")
for item in violations:
    print(item["line"], item["col"], item["message"])
```

An empty list means no rule matched. It does not prove the code is safe to execute.

## Configuration

No configuration file or environment variables. Rules are the `banned_imports` and `banned_functions` sets in `src/ast_linter.py`. Edit them for your policy, and add tests for every change.

## Testing

```bash
python3 -m unittest discover -s tests -v
```

Six tests cover clean code, banned imports, from imports, eval and exec, attribute calls, and syntax errors.

## Limitations

- Exact name matching only: `import os.path` and `from os.path import join` are missed.
- Dynamic imports through `__import__` or `importlib` are not checked.
- Aliased functions are missed: assigning `eval` to another name passes.
- `builtins.eval`, `compile`, and `open` are not flagged.
- No data flow analysis, no file or folder scanning CLI, no severity or rule codes.
- This is a first static filter, not a sandbox. Run untrusted code only with process isolation, resource limits, and restricted filesystem and network access.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
