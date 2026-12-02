"""A test file asks for fixtures; it does not import (docs/CODE-STYLE.md, rule 6). The fakes, the flows, the helpers
and the drivers reach a test as fixtures from a conftest.py. Not checked: conftest.py files (they build the
fixtures)."""

import os

from astroid import nodes
from pylint.checkers import BaseChecker


def is_test_that_must_use_fixtures(path):
    folder = os.path.dirname(path).replace(os.sep, "/")
    name = os.path.basename(path)
    if not name.startswith("test_"):
        return False
    if "/tests/" not in folder + "/":
        return False
    return True


class TestImportChecker(BaseChecker):
    name = "test-imports"
    msgs = {
        "C9004": (
            "Test file imports '%s': ask for a fixture instead (docs/CODE-STYLE.md rule 6)",
            "tests-must-use-fixtures",
            "A test file imports nothing from lib or tests: the fakes, flows, helpers and drivers are fixtures.",
        ),
    }

    def visit_import(self, node: nodes.Import) -> None:
        for module_name, _alias in node.names:
            self._check(node, module_name)

    def visit_importfrom(self, node: nodes.ImportFrom) -> None:
        self._check(node, node.modname)

    def _check(self, node, module_name) -> None:
        if not is_test_that_must_use_fixtures(node.root().file):
            return
        first_part = module_name.split(".")[0]
        if first_part in ("lib", "tests"):
            self.add_message("tests-must-use-fixtures", node=node, args=(module_name,))
