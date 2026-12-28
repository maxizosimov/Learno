"""Turns MBPP rows (small beginner problems) into extra practice for the Python basics."""

import ast
import builtins
import json
import re

from effort import effort

from .convert import Skip

MAX_EFFORT = 90  # more than this isn't basics any more
# Things the basics don't cover, or wording that only makes sense with a link or a formula.
OFF_TOPIC = re.compile(
    r"regex|regular expression|tuple|lambda|http|\.org|\.com|heap|bitwise|\bbits?\b|\bxor\b|complex|\bmap function|filter function|\bset\b"
    r"|polynomial|binomial|n[ -]?th|module|itertools|dynamic|\bopposite sign|recursi|coordinates|newman|woodall|catalan|\bbell\b|modulo|\bmatrix\b|\bk'?th\b"
    r"|eulerian|lucas|smart number|tetrahedral|lobb|jacobsthal|permutation|rotation|using .{0,20}(algorithm|sort|search)",
    re.I,
)
ALLOWED_IMPORTS = {"math"}
# Read one by one and left out: vague, wrong, about formulas, or the same as another one.
REJECTED = {
    217,
    20, 25, 34, 38, 42, 46, 47, 49, 51, 53, 72, 76, 92, 99, 107, 109, 112, 134, 136, 138, 146, 154, 158, 162, 167,
    180, 184, 188, 190, 192, 195, 198, 199, 201, 202, 214, 215, 216, 218, 225, 236, 241, 242, 264, 268, 275, 287, 288,
    289, 291, 294, 296, 298, 308, 313, 314, 318, 321, 325, 327, 328, 334, 335, 344, 346, 347, 349, 350, 351, 355, 359,
    360, 362, 365, 371, 375, 380, 387, 390, 391, 392, 402, 406, 410, 419, 430, 432, 437, 443, 448, 449, 450, 458, 462,
    468, 483, 488, 491, 497, 498, 500, 507, 511, 519, 521, 525, 535, 540, 543, 546, 547, 548, 549, 552, 558, 564, 569,
    570, 572, 574, 581, 591, 595, 598, 603, 609, 612, 626, 634, 636, 637, 646, 650, 655, 656, 657, 666, 672, 673, 677,
    679, 683, 684, 692, 696, 699, 701, 704, 705, 706, 711, 728, 731, 742, 746, 754, 761, 767, 768, 770, 777, 784, 793,
    814, 826, 830, 831, 840, 845, 846, 849, 850, 851, 855, 858, 867, 869, 872, 874, 880, 882, 885, 890, 901, 904, 907,
    909, 914, 924, 952, 953, 955, 958, 960, 961, 964, 967, 968, 970, 973,
}


def value(node):
    """A test value that survives JSON unchanged."""
    v = ast.literal_eval(node)

    def plain(x):
        if isinstance(x, list):
            return all(map(plain, x))
        if isinstance(x, dict):
            return all(isinstance(k, str) and plain(y) for k, y in x.items())
        return x is None or isinstance(x, (int, float, str))

    if not plain(v):
        raise Skip("values that aren't plain")
    return v


def read_test(line, name):
    """(arguments, expected) of a line like `assert f(1, 2) == 3`."""
    test = ast.parse(line.strip()).body[0].test
    if isinstance(test, ast.Call) and getattr(test.func, "id", None) == name:
        call, expected = test, True
    elif isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
        call, expected = test.operand, False
    elif isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], (ast.Eq, ast.Is)):
        call, expected = test.left, value(test.comparators[0])
    else:
        raise Skip("unusual tests")
    if not isinstance(call, ast.Call) or getattr(call.func, "id", None) != name or call.keywords:
        raise Skip("unusual tests")
    return [value(a) for a in call.args], expected


def free_builtins(tree, function):
    """Rename inputs called `list` or `str`: they would hide Python's own function of that name."""
    taken = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {a.arg for a in function.args.args}
    better = {}
    for arg in function.args.args:
        if hasattr(builtins, arg.arg):
            name = {"list": "items", "str": "text", "dict": "data", "input": "value"}.get(arg.arg, arg.arg + "_value")
            better[arg.arg] = name if name not in taken else arg.arg + "_"
    for node in ast.walk(function):
        if isinstance(node, ast.arg):
            node.arg = better.get(node.arg, node.arg)
        elif isinstance(node, ast.Name):
            node.id = better.get(node.id, node.id)
    return ast.unparse(tree) + "\n" if better else None


def topic(function, first_input):
    nodes = list(ast.walk(function))
    has = lambda *kinds: any(isinstance(n, kinds) for n in nodes)
    calls = {getattr(n.func, "id", getattr(n.func, "attr", "")) for n in nodes if isinstance(n, ast.Call)}
    loops = (ast.For, ast.While, ast.comprehension)

    def depth(node, d=0):
        if isinstance(node, (ast.For, ast.While)):
            d += 1
        return max([d] + [depth(c, d) for c in ast.iter_child_nodes(node)])

    if function.name in calls:
        return "Recursion"
    if has(ast.Dict, ast.Set, ast.DictComp, ast.SetComp) or calls & {"dict", "set"} or any(isinstance(v, dict) for v in first_input):
        return "Dictionaries & Sets"
    if depth(function) > 1 or any(isinstance(v, list) and v and isinstance(v[0], list) for v in first_input):
        return "Nested Loops"
    if any(isinstance(v, str) for v in first_input):
        return "Strings"
    if has(ast.While):
        return "While Loops"
    if has(ast.For):
        return "For Loops"
    if has(*loops) or any(isinstance(v, list) for v in first_input):
        return "Lists"
    return "If Statements" if has(ast.If, ast.IfExp, ast.Compare) else "Numbers & Variables"


def clean_text(text):
    text = re.sub(r"\s+", " ", text).strip().rstrip(".").strip()
    text = re.sub(r"^write (a|the) (python )?function (to|that|which)\s+", "", text, flags=re.I)
    return text[:1].upper() + text[1:]


def title_of(text):
    words = re.split(r"[.,;:(]| where | such that | given that ", text)[0].split()
    short = ""
    for word in words:
        if len(short) + len(word) > 58:
            return short + "…"
        short = f"{short} {word}".strip()
    return short


def convert(row):
    """The problem in the same shape as the other questions. Raises Skip if it can't be used."""
    if row["id"] in REJECTED:
        raise Skip("unclear or wrong")
    if OFF_TOPIC.search(row["text"]):
        raise Skip("not about the basics")
    code = row["code"].replace("\r\n", "\n").replace("\t", "    ").strip() + "\n"
    try:
        tree = ast.parse(code)
    except SyntaxError:
        raise Skip("broken solution") from None
    imports = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    imports |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    if imports - ALLOWED_IMPORTS or any(isinstance(n, ast.Lambda) for n in ast.walk(tree)):
        raise Skip("not about the basics")
    functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    if len(functions) != 1 or any(isinstance(n, ast.ClassDef) for n in tree.body):
        raise Skip("more than one function")
    function = functions[0]
    if function.args.defaults or function.args.vararg or function.args.kwarg or effort(code) > MAX_EFFORT:
        raise Skip("not about the basics")

    if hasattr(builtins, function.name):
        raise Skip("unclear or wrong")
    code = free_builtins(tree, function) or code
    names = [a.arg for a in function.args.args]
    tests = []
    for line in row["tests"]:
        try:
            args, expected = read_test(line, function.name)
        except (ValueError, SyntaxError, TypeError):
            raise Skip("values that aren't plain") from None
        if len(args) != len(names):
            raise Skip("unusual tests")
        tests.append({"input": dict(zip(names, args)), "expected": expected})
    if len(tests) < 3 or len({json.dumps(t["expected"]) for t in tests}) < 2:
        raise Skip("tests that a fixed answer passes")
    for test in tests[2:]:
        test["hidden"] = True

    text = clean_text(row["text"])
    # Many pass a list together with its length, without saying so.
    lengths = [
        f"`{n}` is the length of `{xs}`."
        for n in names for xs in names
        if all(isinstance(t["input"][xs], list) and type(t["input"][n]) is int and t["input"][n] == len(t["input"][xs]) for t in tests)
    ]
    meta = {
        "title": title_of(text), "difficulty": "Basic", "category": topic(function, list(tests[0]["input"].values())),
        "tags": [], "function": function.name,
    }
    if any(isinstance(t["expected"], float) for t in tests):
        meta["compare"] = "approx"
    show = lambda v: json.dumps(v, ensure_ascii=False)
    examples = [
        f"**Example {i}**\n```\nInput: {', '.join(f'{k} = {show(v)}' for k, v in t['input'].items())}\nOutput: {show(t['expected'])}\n```"
        for i, t in enumerate(tests[:2], 1)
    ]
    body = re.sub(r"([\\*_<>`#])", r"\\\1", text)
    return {
        "slug": f"mbpp-{row['id']}", "meta": meta, "description": "\n\n".join([body + ".", *lengths, *examples]) + "\n",
        "starter": f"def {function.name}({', '.join(names)}):\n    pass\n", "tests": tests, "solution": code,
    }
