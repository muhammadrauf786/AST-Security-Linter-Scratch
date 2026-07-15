# Custom AST Security Linter

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a lightweight **AST Security Linter** in Python. When developing AI Code Generation Agents, it is a significant security risk to blindly execute AI-generated scripts. This static analysis tool parses the Abstract Syntax Tree (AST) of the generated code to detect and flag forbidden imports (`os`, `subprocess`) and dangerous functions (`eval`, `exec`) before any code is ever executed.

> **White-Hat Educational Disclaimer:** This tool is purely for educational DevSecOps and static analysis demonstration. It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Static Analysis:** Fully parses the script using Python's built-in `ast` module. The target script is NEVER executed.
- **Rule Engine:** Detects both `import os` and `from os import system` style imports.
- **Function Auditing:** Detects raw calls to `eval` or `exec` which are common vectors for arbitrary code execution.
- **Syntax Validation:** Fails gracefully and reports any Python syntax errors.

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test the linter:
```bash
python src/ast_linter.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
