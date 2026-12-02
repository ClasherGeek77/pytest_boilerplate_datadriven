"""Readable over short (docs/CODE-STYLE.md, rules 1 to 3): no one-line conditional, no lambda, no clever comprehension.
One class, three messages: a checker class, `msgs`, `visit_*` methods."""

from astroid import nodes
from pylint.checkers import BaseChecker


class ReadableSyntaxChecker(BaseChecker):
    name = "readable-syntax"
    msgs = {
        "C9001": (
            "Conditional expression ('a if x else b'): write an if / else block (docs/CODE-STYLE.md rule 1)",
            "no-conditional-expression",
            "A one-line conditional has to be decoded. An if / else block can be read aloud.",
        ),
        "C9002": (
            "lambda: write a named def, the name says what it does (docs/CODE-STYLE.md rule 2)",
            "no-lambda",
            "A lambda hides what it does. A named function says it.",
        ),
        "C9003": (
            "Comprehension with %s: write a loop (docs/CODE-STYLE.md rule 3)",
            "simple-comprehension-only",
            "A comprehension has one 'for' and no 'if'. Anything more is a loop.",
        ),
    }

    def visit_ifexp(self, node: nodes.IfExp) -> None:
        self.add_message("no-conditional-expression", node=node)

    def visit_lambda(self, node: nodes.Lambda) -> None:
        self.add_message("no-lambda", node=node)

    def visit_listcomp(self, node: nodes.ListComp) -> None:
        self._check_comprehension(node)

    def visit_setcomp(self, node: nodes.SetComp) -> None:
        self._check_comprehension(node)

    def visit_dictcomp(self, node: nodes.DictComp) -> None:
        self._check_comprehension(node)

    def visit_generatorexp(self, node: nodes.GeneratorExp) -> None:
        self._check_comprehension(node)

    def _check_comprehension(self, node) -> None:
        if len(node.generators) > 1:
            self.add_message("simple-comprehension-only", node=node, args=("a second 'for'",))
            return
        for generator in node.generators:
            if generator.ifs:
                self.add_message("simple-comprehension-only", node=node, args=("an 'if'",))
