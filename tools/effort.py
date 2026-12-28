"""How much there is to a solution, to put questions of the same level in order from easy to hard."""

import ast

LOOPS = (ast.For, ast.While, ast.comprehension)


def effort(code):
    """Bigger means harder: the size of the code, plus extra for loops in loops, recursion and helper functions."""
    tree = ast.parse(code)
    size = 0
    helpers = -1  # the solution itself doesn't count

    def visit(node, depth, inside):
        nonlocal size, helpers
        size += 1
        if isinstance(node, LOOPS):
            size += 6 * depth
            depth += 1
        elif isinstance(node, ast.FunctionDef):
            helpers += 1
            inside = inside | {node.name}
        elif isinstance(node, ast.Call):
            name = getattr(node.func, "attr", getattr(node.func, "id", None))
            if name in inside:
                size += 20
        for field, child in ast.iter_fields(node):
            if field in ("annotation", "returns", "ctx"):
                continue
            for c in child if isinstance(child, list) else [child]:
                if isinstance(c, ast.AST):
                    # A comprehension's loops belong to the whole expression.
                    visit(c, depth, inside)

    for node in tree.body:
        if not isinstance(node, (ast.Import, ast.ImportFrom)):
            visit(node, 0, frozenset())
    return size + 10 * max(0, helpers)
