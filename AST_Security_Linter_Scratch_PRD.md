# Product Requirements Document (PRD)

**Project Title:** Python Custom AST Security check (AST Security Linter Scratch)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Security Engineers, MLOps.

## 1. Executive Summary & Objective
AI-generated code is inherently risky to execute directly. Before executing generated Python code in a sandbox, a static analysis step using the Abstract Syntax Tree (AST) is highly recommended. This project builds a custom Python AST Linter that traverses Python source code and flags dangerous operations (like `os.system`, `subprocess`, or `eval`).

## 2. Core Features & Capabilities
- **AST Parsing:** Uses Python's built-in `ast` module to safely parse raw source code without executing it.
- **Node Visitation:** Implements `ast.NodeVisitor` to systematically traverse function calls and imports.
- **Rule Engine:** Detects and flags dangerous standard library imports (`os`, `subprocess`, `sys`) and risky built-ins (`eval`, `exec`).

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `ast`, `typing`

### 3.1 Required Directory Structure
```text
AST_Security_Linter_Scratch/
├── AST_Security_Linter_Scratch_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── ast_linter.py
└── tests/
    └── test_ast_linter.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Python Security Tooling.
- **Commit Strategy:** 
  - `init AST security linter project`
  - `add node visitor for dangerous imports and calls`
  - `implement reporting logic and unit tests`

## 5. Security & Edge Cases
- **No Execution:** Strictly parses the syntax tree. It never runs the analyzed code, meaning malicious scripts cannot compromise the linter.
- **Aliasing:** Catches aliased imports (e.g., `import os as my_os` or `from subprocess import run`) to prevent trivial bypasses.
