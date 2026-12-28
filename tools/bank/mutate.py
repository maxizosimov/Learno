"""Breaks a working solution in one place, to make a bug hunt."""

import io
import random
import tokenize

SWAPS = {
    "<": "<=", "<=": "<", ">": ">=", ">=": ">", "==": "!=", "+": "-", "-": "+", "//": "/", "+=": "-=",
    "max": "min", "min": "max", "and": "or", "or": "and", "True": "False", "False": "True", "0": "1", "1": "0", "2": "1",
    "append": "appendleft", "popleft": "pop", "left": "right", "right": "left",
}


def mutants(code, limit):
    """Up to `limit` versions of `code`, each with one token changed, in a repeatable random order."""
    tokens = list(tokenize.generate_tokens(io.StringIO(code).readline))
    lines = code.splitlines(keepends=True)
    spots = []
    for before, token in zip(tokens, tokens[1:]):
        if token.string not in SWAPS or token.type not in (tokenize.OP, tokenize.NAME, tokenize.NUMBER):
            continue
        binary = before.type in (tokenize.NAME, tokenize.NUMBER) or before.string in (")", "]")
        if token.string in ("+", "-") and not binary:
            continue
        if token.type == tokenize.NUMBER and before.string == "-":
            continue  # -1 to -0 looks like a typo, not a bug
        spots.append(token)
    random.Random(code).shuffle(spots)
    for token in spots[:limit]:
        row, start = token.start
        changed = lines.copy()
        line = changed[row - 1]
        changed[row - 1] = line[:start] + SWAPS[token.string] + line[token.end[1]:]
        yield "".join(changed)
