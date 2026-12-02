"""The project's own pylint rules: everything the owner has said about how to write code in this repository, as checks.
Rules and their reasons: docs/CODE-STYLE.md. Run them with ./run_pylint.sh. Registered here, enabled in .pylintrc."""

from pylint_plugins.readable_syntax_checker import ReadableSyntaxChecker
from pylint_plugins.fixture_import_checker import TestImportChecker


def register(linter):
    linter.register_checker(ReadableSyntaxChecker(linter))
    linter.register_checker(TestImportChecker(linter))
