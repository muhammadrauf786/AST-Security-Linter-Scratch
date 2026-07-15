import unittest
from src.ast_linter import ASTSecurityLinter

class TestASTSecurityLinter(unittest.TestCase):
    def setUp(self):
        self.linter = ASTSecurityLinter()

    def test_clean_code(self):
        code = """
def add(a, b):
    return a + b
"""
        violations = self.linter.lint_code(code)
        self.assertEqual(len(violations), 0)

    def test_banned_import(self):
        code = "import os\nimport sys"
        violations = self.linter.lint_code(code)
        self.assertEqual(len(violations), 2)
        self.assertTrue("os" in violations[0]["message"])
        self.assertTrue("sys" in violations[1]["message"])

    def test_banned_import_from(self):
        code = "from subprocess import run"
        violations = self.linter.lint_code(code)
        self.assertEqual(len(violations), 1)
        self.assertTrue("subprocess" in violations[0]["message"])

    def test_banned_functions(self):
        code = "eval('1 + 1')\nexec('print(2)')"
        violations = self.linter.lint_code(code)
        self.assertEqual(len(violations), 2)
        self.assertTrue("eval" in violations[0]["message"])
        self.assertTrue("exec" in violations[1]["message"])

    def test_banned_attribute(self):
        code = """
import something_else
os.system("rm -rf /")
"""
        violations = self.linter.lint_code(code)
        self.assertEqual(len(violations), 1)
        self.assertTrue("os.system" in violations[0]["message"])

    def test_syntax_error(self):
        code = "def oops("
        violations = self.linter.lint_code(code)
        self.assertEqual(len(violations), 1)
        self.assertTrue("Syntax Error" in violations[0]["message"])

if __name__ == "__main__":
    unittest.main()
