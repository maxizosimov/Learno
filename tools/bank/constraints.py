"""Drops test inputs that break a question's own constraints.

The question set's tests were generated in bulk, and some inputs aren't allowed by the
question (unsorted "sorted" arrays, values out of range). A correct solution may fail on
those, so they have to go. Constraints that can't be understood are ignored.
"""

import ast
import re

MAX_STEPS = 20_000
ALLOWED = (
    ast.Expression, ast.BinOp, ast.UnaryOp, ast.USub, ast.Add, ast.Sub, ast.Mult, ast.Pow, ast.Constant,
    ast.Name, ast.Load, ast.Subscript, ast.Call,
)
OPS = {
    "<=": lambda a, b: a <= b,
    ">=": lambda a, b: a >= b,
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
    "<": lambda a, b: a < b,
    ">": lambda a, b: a > b,
}
NODES = re.compile(r"number of nodes in (?:the|each|both) (tree|list|linked list)s? is in the range \[(.+?), (.+?)\]", re.I)
SORTED = re.compile(r"^(\w+)(?:\[i\])? (?:is|are) (?:guaranteed to be )?sorted in (?:an? )?(strictly |non-?)?(increasing|decreasing|ascending|descending)", re.I)
UNIQUE = re.compile(r"^(?:all )?(?:the )?(?:values|elements|integers|numbers|strings|words)? ?(?:of|in)? ?(?:the )?(\w+)(\[i\])? (?:are|is) (?:all )?(?:unique|distinct|pairwise distinct)", re.I)
LOWER = re.compile(r"^(\w+)(\[i\])? (?:consists?|contains?) (?:only )?(?:of )?(?:only )?lowercase English letters\.?$", re.I)


class Unknown(Exception):
    """This part of a constraint can't be evaluated."""


def parse(text):
    text = re.sub(r"(\w+(?:\[\w+\])*)\.(?:length|size)\b(?:\(\))?", r"len(\1)", text.strip()).replace("^", "**")
    try:
        tree = ast.parse(text, mode="eval")
    except (SyntaxError, ValueError):
        raise Unknown(text) from None
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            raise Unknown(text)
        if isinstance(node, ast.Call) and not (isinstance(node.func, ast.Name) and node.func.id == "len"):
            raise Unknown(text)
    return tree.body


def value(node, env):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        if node.id not in env:
            raise Unknown(node.id)
        return env[node.id]
    if isinstance(node, ast.UnaryOp):
        return -value(node.operand, env)
    if isinstance(node, ast.Call):
        target = value(node.args[0], env)
        if not isinstance(target, (list, str)):
            raise Unknown("len")
        return len(target)
    if isinstance(node, ast.Subscript):
        return value(node.value, env)[value(node.slice, env)]
    left, right = value(node.left, env), value(node.right, env)
    if not all(isinstance(x, (int, float)) for x in (left, right)):
        raise Unknown("arithmetic")
    if isinstance(node.op, ast.Pow):
        if abs(right) > 64:
            raise Unknown("large power")
        return left**right
    return {ast.Add: left + right, ast.Sub: left - right, ast.Mult: left * right}[type(node.op)]


def assignments(nodes, env):
    """Every way to fill in index names such as i and j in `nums[i][j]`."""
    for root in nodes:
        for node in ast.walk(root):
            if not (isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Name)) or node.slice.id in env:
                continue
            try:
                items = value(node.value, env)
            except Unknown:
                continue
            if not isinstance(items, (list, str)):
                raise Unknown("index")
            for i in range(len(items)):
                yield from assignments(nodes, {**env, node.slice.id: i})
            return
    yield env


def comparisons(line):
    """`1 <= m, n <= 10` as (1 <= m), (1 <= n), (m <= 10), (n <= 10)."""
    parts = re.split(r"(<=|>=|==|!=|<|>)", line.rstrip(". "))
    if len(parts) < 3:
        return
    groups = [[parse(p) for p in part.split(",")] for part in parts[::2]]
    for left, op, right in zip(groups, parts[1::2], groups[1:]):
        for a in left:
            for b in right:
                yield a, op, b


def comparison_holds(a, op, b, env):
    steps = 0
    for full in assignments([a, b], env):
        x, y = value(a, full), value(b, full)
        number = (int, float)
        if not (isinstance(x, number) and isinstance(y, number)) and type(x) is not type(y):
            raise Unknown("types")
        if not OPS[op](x, y):
            return False
        steps += 1
        if steps >= MAX_STEPS:
            break
    return True


def targets(match, env):
    if match[1] not in env:
        raise Unknown(match[1])
    found = env[match[1]]
    return found if len(match.groups()) > 1 and match[2] == "[i]" else [found]


def phrase_holds(line, env, trees, lists):
    if m := NODES.search(line):
        low, high = (value(parse(x), env) for x in (m[2], m[3]))
        values = trees if m[1].lower() == "tree" else lists
        return all(low <= sum(v is not None for v in items) <= high for items in values)
    if m := SORTED.search(line):
        items = env.get(m[1])
        if not isinstance(items, list) or any(not isinstance(x, (int, float, str)) for x in items):
            raise Unknown("sorted")
        strict = (m[2] or "").lower().startswith("strictly")
        down = m[3].lower() in ("decreasing", "descending") and not (m[2] or "").lower().startswith("non")
        down = down or (m[3].lower() == "increasing" and (m[2] or "").lower().startswith("non"))
        pairs = list(zip(items, items[1:]))
        if down:
            pairs = [(b, a) for a, b in pairs]
        return all(a < b if strict else a <= b for a, b in pairs)
    if m := UNIQUE.search(line):
        return all(len({repr(x) for x in t}) == len(t) for t in targets(m, env) if isinstance(t, (list, str)))
    if m := LOWER.search(line):
        words = [t for t in targets(m, env)]
        words = [w for t in words for w in (t if isinstance(t, list) else [t])]
        return all(isinstance(w, str) and re.fullmatch(r"[a-z]*", w) for w in words)
    return True


def constraint_lines(description):
    _, found, text = description.replace("\xa0", " ").rpartition("Constraints:")
    lines = [line.strip() for line in text.splitlines()] if found else []
    return [line for line in lines if line]


def allowed(case_input, lines, arg_types=None):
    """Whether `case_input` meets every constraint line that can be understood."""
    arg_types = arg_types or {}
    env = {k: v for k, v in case_input.items()}
    trees = [v for k, v in case_input.items() if arg_types.get(k) == "TreeNode"]
    lists = [v for k, v in case_input.items() if arg_types.get(k) == "ListNode"]
    pairs = []
    for line in lines:
        try:
            pairs += comparisons(line)
        except Unknown:
            pass
    for _ in range(2):  # names such as n in `n == nums.length`
        for a, op, b in pairs:
            if op != "==":
                continue
            for name, other in ((a, b), (b, a)):
                if isinstance(name, ast.Name) and name.id not in env:
                    try:
                        env[name.id] = value(other, next(assignments([other], env)))
                    except (Unknown, StopIteration, IndexError, TypeError):
                        pass
    try:
        for a, op, b in pairs:
            try:
                if not comparison_holds(a, op, b, env):
                    return False
            except (Unknown, TypeError, KeyError):
                pass
        for line in lines:
            try:
                if not phrase_holds(line, env, trees, lists):
                    return False
            except (Unknown, TypeError):
                pass
    except IndexError:  # a row or string shorter than the constraint says
        return False
    return True
