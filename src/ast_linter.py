import ast
from typing import List, Dict

class SecurityViolation:
    def __init__(self, line: int, col: int, message: str):
        self.line = line
        self.col = col
        self.message = message

class SecurityNodeVisitor(ast.NodeVisitor):
    def __init__(self):
        self.violations: List[SecurityViolation] = []
        self.banned_imports = {"os", "subprocess", "sys"}
        self.banned_functions = {"eval", "exec"}

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            if alias.name in self.banned_imports:
                self.violations.append(SecurityViolation(
                    node.lineno, node.col_offset,
                    f"Banned import detected: '{alias.name}'"
                ))
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom):
        if node.module in self.banned_imports:
            self.violations.append(SecurityViolation(
                node.lineno, node.col_offset,
                f"Banned 'from' import detected: '{node.module}'"
            ))
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call):
        if isinstance(node.func, ast.Name):
            if node.func.id in self.banned_functions:
                self.violations.append(SecurityViolation(
                    node.lineno, node.col_offset,
                    f"Banned function call detected: '{node.func.id}'"
                ))
        elif isinstance(node.func, ast.Attribute):
            # E.g. catching os.system if 'os' wasn't imported normally (edge cases)
            if isinstance(node.func.value, ast.Name):
                if node.func.value.id in self.banned_imports:
                    self.violations.append(SecurityViolation(
                        node.lineno, node.col_offset,
                        f"Banned module attribute access: '{node.func.value.id}.{node.func.attr}'"
                    ))
        self.generic_visit(node)

class ASTSecurityLinter:
    def lint_code(self, source_code: str) -> List[Dict]:
        """
        Parses source code into an AST and runs security checks.
        """
        try:
            tree = ast.parse(source_code)
        except SyntaxError as e:
            return [{"line": e.lineno, "col": e.offset, "message": f"Syntax Error: {e.msg}"}]

        visitor = SecurityNodeVisitor()
        visitor.visit(tree)

        results = []
        for v in visitor.violations:
            results.append({
                "line": v.line,
                "col": v.col,
                "message": v.message
            })
        return results

if __name__ == "__main__":
    sample_code = """
import os
import requests

def run_cmd(cmd):
    return os.system(cmd)
    
def evaluate(expression):
    return eval(expression)
"""
    linter = ASTSecurityLinter()
    violations = linter.lint_code(sample_code)
    
    print("Security Violations Found:")
    for v in violations:
        print(f"Line {v['line']}, Col {v['col']}: {v['message']}")
