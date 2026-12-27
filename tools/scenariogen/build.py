"""Build-a-small-program exercises: a spec, an empty file and tests."""

from .core import exercise

exercise(
    "word-report", "Word report", "Building", "Easy", 25, "Startup", ["Strings", "Counting"],
    """
    Build `report(text, top=3)`, the heart of a small writing tool. It returns a dict:

    - `words`: how many words there are. A word is made of letters and apostrophes, such as `don't`, and has at least one letter.
    - `longest`: the longest word, in lower case. The first one wins a tie. `None` if there are no words.
    - `top`: the `top` most used words as `(word, count)`, most used first, ties in A to Z order.

    Upper and lower case don't matter.
    """,
    {
        "report.py": '''
            import re
            from collections import Counter


            def report(text, top=3):
                words = [w for w in re.findall(r"[a-z\']+", text.lower()) if w.strip("\'")]
                counts = Counter(words)
                return {
                    "words": len(words),
                    "longest": max(words, key=len, default=None),
                    "top": sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:top],
                }
        ''',
    },
    '''
    from report import report

    def test_example():
        """A short text"""
        eq(report("The cat saw the dog. The end!"), {"words": 7, "longest": "the", "top": [("the", 3), ("cat", 1), ("dog", 1)]})

    def test_apostrophe():
        """don't is one word"""
        eq(report("Don't, don't!")["top"], [("don't", 2)])
    ''',
    '''
    from report import report

    def test_empty():
        """No words"""
        eq(report("  123 ... ' "), {"words": 0, "longest": None, "top": []})

    def test_top():
        """The number of top words can be chosen"""
        eq(report("b b a a c", top=2)["top"], [("a", 2), ("b", 2)])
        eq(report("a b", top=0)["top"], [])

    def test_longest():
        """The first longest word wins"""
        eq(report("one THREE seven")["longest"], "three")
    ''',
    starter={
        "report.py": '''
            def report(text, top=3):
                raise NotImplementedError
        ''',
    },
)

exercise(
    "tic-tac-toe", "Tic-tac-toe", "Building", "Easy", 30, "Big tech", ["State", "Grids"],
    """
    Build the rules for tic-tac-toe on a board of any size.

    - `Game(size=3)` starts an empty board. `X` goes first.
    - `play(row, column)` puts the current player's mark there, counting from 0, and returns the game's state.
    - The state is `"X"` or `"O"` when somebody has filled a row, a column or a diagonal, `"draw"` when the board is full, and `"playing"` otherwise.
    - `play` raises `ValueError` for a taken or missing square, or when the game is over. A refused move doesn't use up the turn.
    - `str(game)` shows the board, for example `"XO.\\n.X.\\n..."`.
    """,
    {
        "game.py": '''
            class Game:
                def __init__(self, size=3):
                    self.size = size
                    self.board = [["."] * size for _ in range(size)]
                    self.player = "X"
                    self.state = "playing"

                def play(self, row, column):
                    if self.state != "playing":
                        raise ValueError("the game is over")
                    if not (0 <= row < self.size and 0 <= column < self.size):
                        raise ValueError("that square isn't on the board")
                    if self.board[row][column] != ".":
                        raise ValueError("that square is taken")
                    self.board[row][column] = self.player
                    if self._won():
                        self.state = self.player
                    elif all(mark != "." for line in self.board for mark in line):
                        self.state = "draw"
                    self.player = "O" if self.player == "X" else "X"
                    return self.state

                def _won(self):
                    n = range(self.size)
                    lines = [[(i, j) for j in n] for i in n] + [[(i, j) for i in n] for j in n]
                    lines += [[(i, i) for i in n], [(i, self.size - 1 - i) for i in n]]
                    return any(all(self.board[i][j] == self.player for i, j in line) for line in lines)

                def __str__(self):
                    return "\\n".join("".join(line) for line in self.board)
        ''',
    },
    '''
    from game import Game

    def test_turns():
        """Players take turns"""
        game = Game()
        game.play(0, 0); game.play(0, 1); game.play(1, 1)
        eq(str(game), "XO.\\n.X.\\n...")

    def test_row():
        """A full row wins"""
        game = Game()
        states = [game.play(*move) for move in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]]
        eq(states, ["playing"] * 4 + ["X"])
    ''',
    '''
    from game import Game

    def play(moves, size=3):
        game = Game(size)
        for move in moves:
            state = game.play(*move)
        return state

    def test_column_and_diagonals():
        """Columns and both diagonals win"""
        eq(play([(0, 0), (0, 1), (2, 2), (1, 1), (2, 0), (2, 1)]), "O")
        eq(play([(0, 0), (0, 1), (1, 1), (0, 2), (2, 2)]), "X")
        eq(play([(0, 2), (0, 1), (1, 1), (0, 0), (2, 0)]), "X")

    def test_draw():
        """A full board without a winner is a draw"""
        eq(play([(0, 0), (0, 1), (0, 2), (1, 1), (1, 0), (1, 2), (2, 1), (2, 0), (2, 2)]), "draw")

    def test_win_on_last_square():
        """Winning with the last square is a win, not a draw"""
        eq(play([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 1), (2, 0), (2, 2)]), "X")

    def test_refused_moves():
        """Refused moves don't use up the turn"""
        game = Game()
        game.play(0, 0)
        for move in [(0, 0), (3, 0), (-1, 0)]:
            raises(ValueError, game.play, *move)
        game.play(0, 1)
        eq(str(game).splitlines()[0], "XO.")

    def test_over():
        """Nobody can play after a win"""
        game = Game(1)
        eq(game.play(0, 0), "X")
        raises(ValueError, game.play, 0, 0)

    def test_big_board():
        """A 4 by 4 board needs four in a row"""
        eq(play([(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)], 4), "playing")
        eq(play([(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2), (0, 3)], 4), "X")
    ''',
    starter={
        "game.py": '''
            class Game:
                def __init__(self, size=3):
                    raise NotImplementedError

                def play(self, row, column):
                    raise NotImplementedError

                def __str__(self):
                    raise NotImplementedError
        ''',
    },
)

exercise(
    "layered-config", "Layered settings", "Building", "Easy", 25, "Startup", ["Dictionaries", "Recursion"],
    """
    A service reads settings from several places: defaults, a file, then the command line. Later layers win. Build:

    - `merge(*layers)`: one dict. When both values are dicts they're merged, at any depth. Any other value replaces the one before it.
      None of the layers may be changed, now or when the result is changed later.
    - `lookup(config, path, default=None)`: the value at a path such as `"db.pool.size"`, or `default` if any part is missing.
    """,
    {
        "config.py": '''
            import copy


            def merge(*layers):
                result = {}
                for layer in layers:
                    for key, value in layer.items():
                        old = result.get(key)
                        if isinstance(old, dict) and isinstance(value, dict):
                            result[key] = merge(old, value)
                        else:
                            result[key] = copy.deepcopy(value)
                return result


            def lookup(config, path, default=None):
                for part in path.split("."):
                    if not isinstance(config, dict) or part not in config:
                        return default
                    config = config[part]
                return config
        ''',
    },
    '''
    from config import lookup, merge

    def test_merge():
        """Later layers win, and nested settings are merged"""
        eq(merge({"db": {"host": "a", "port": 1}}, {"db": {"host": "b"}}), {"db": {"host": "b", "port": 1}})

    def test_lookup():
        """A path reaches into nested settings"""
        eq(lookup({"db": {"pool": {"size": 5}}}, "db.pool.size"), 5)
    ''',
    '''
    from config import lookup, merge

    def test_layers_unchanged():
        """The layers are never changed"""
        defaults, custom = {"a": {"x": [1]}}, {"a": {"y": 2}}
        result = merge(defaults, custom)
        result["a"]["x"].append(9)
        result["a"]["z"] = 3
        eq([defaults, custom], [{"a": {"x": [1]}}, {"a": {"y": 2}}])

    def test_replace():
        """Dicts and other values replace each other"""
        eq(merge({"a": {"b": 1}}, {"a": 5}), {"a": 5})
        eq(merge({"a": 5}, {"a": {"b": 1}}), {"a": {"b": 1}})
        eq(merge({"a": [1, 2]}, {"a": [3]}, {"a": None}), {"a": None})

    def test_missing():
        """A missing part gives the default, also below a plain value"""
        config = {"a": {"b": 0}, "n": None}
        eq([lookup(config, p, "?") for p in ("a.x", "a.b.c", "z", "a.b", "n")], ["?", "?", "?", 0, None])

    def test_no_layers():
        """Nothing merged is empty"""
        eq(merge(), {})
    ''',
    starter={
        "config.py": '''
            def merge(*layers):
                raise NotImplementedError


            def lookup(config, path, default=None):
                raise NotImplementedError
        ''',
    },
)

exercise(
    "file-system", "In-memory file system", "Building", "Medium", 45, "Big tech", ["Trees", "Parsing"],
    """
    Build `FileSystem`. Paths start with `/` and use `/` between names.

    - `mkdir(path)`: make a folder, and any missing ones above it. Fine if it already exists.
    - `write(path, text)`: create or replace a file. Its folder must exist.
    - `read(path)`: a file's text.
    - `ls(path)`: names in a folder, A to Z. For a file, just its own name.
    - `move(source, target)`: move or rename a file or folder. `target` is the new full path and must not exist yet.
    - `size(path)`: the length of a file's text, or of everything inside a folder.

    Raise `FileNotFoundError` when something is missing, `FileExistsError` when something is in the way (such as a file where
    a folder is needed), and `ValueError` when a folder would be moved into itself.
    """,
    {
        "filesystem.py": '''
            class FileSystem:
                """Folders are dicts of name -> folder or file. Files are strings."""

                def __init__(self):
                    self.root = {}

                def mkdir(self, path):
                    folder = self.root
                    for name in parts(path):
                        folder = folder.setdefault(name, {})
                        if not isinstance(folder, dict):
                            raise FileExistsError(path)

                def write(self, path, text):
                    folder, name = self._parent(path)
                    if isinstance(folder.get(name), dict):
                        raise FileExistsError(path)
                    folder[name] = text

                def read(self, path):
                    found = self._find(parts(path))
                    if isinstance(found, dict):
                        raise FileNotFoundError(path)
                    return found

                def ls(self, path):
                    found = self._find(parts(path))
                    return sorted(found) if isinstance(found, dict) else [parts(path)[-1]]

                def move(self, source, target):
                    old, new = parts(source), parts(target)
                    item = self._find(old)
                    if isinstance(item, dict) and new[: len(old)] == old:
                        raise ValueError("a folder can't be moved into itself")
                    folder, name = self._parent(target)
                    if name in folder:
                        raise FileExistsError(target)
                    old_folder, old_name = self._parent(source)
                    folder[name] = old_folder.pop(old_name)

                def size(self, path):
                    return total(self._find(parts(path)))

                def _find(self, names):
                    found = self.root
                    for name in names:
                        if not isinstance(found, dict) or name not in found:
                            raise FileNotFoundError("/" + "/".join(names))
                        found = found[name]
                    return found

                def _parent(self, path):
                    names = parts(path)
                    if not names:
                        raise FileExistsError(path)
                    folder = self._find(names[:-1])
                    if not isinstance(folder, dict):
                        raise FileExistsError(path)
                    return folder, names[-1]


            def parts(path):
                return [name for name in path.split("/") if name]


            def total(item):
                return sum(map(total, item.values())) if isinstance(item, dict) else len(item)
        ''',
    },
    '''
    from filesystem import FileSystem

    def test_files():
        """Write a file and read it back"""
        fs = FileSystem()
        fs.mkdir("/docs/work")
        fs.write("/docs/work/plan.txt", "ship it")
        eq(fs.read("/docs/work/plan.txt"), "ship it")
        eq(fs.ls("/docs/work"), ["plan.txt"])

    def test_root():
        """The root folder lists everything in A to Z order"""
        fs = FileSystem()
        fs.mkdir("/b"); fs.write("/a", "")
        eq(fs.ls("/"), ["a", "b"])
    ''',
    '''
    from filesystem import FileSystem

    def make():
        fs = FileSystem()
        fs.mkdir("/a/b")
        fs.write("/a/one", "123"); fs.write("/a/b/two", "45")
        return fs

    def test_missing():
        """Missing files and folders are reported"""
        fs = make()
        raises(FileNotFoundError, fs.read, "/nope")
        raises(FileNotFoundError, fs.ls, "/a/x")
        raises(FileNotFoundError, fs.write, "/x/y", "")

    def test_in_the_way():
        """Files and folders can't replace each other"""
        fs = make()
        raises(FileExistsError, fs.mkdir, "/a/one/deeper")
        raises(FileExistsError, fs.write, "/a/b", "")
        fs.mkdir("/a/b")
        eq(fs.read("/a/b/two"), "45")

    def test_list_file():
        """Listing a file gives its name"""
        eq(make().ls("/a/one"), ["one"])

    def test_move():
        """Moving a folder takes everything in it along"""
        fs = make()
        fs.move("/a/b", "/c")
        eq([fs.ls("/"), fs.ls("/a"), fs.read("/c/two")], [["a", "c"], ["one"], "45"])

    def test_bad_moves():
        """Moves that can't work change nothing"""
        fs = make()
        raises(ValueError, fs.move, "/a", "/a/b/a")
        raises(FileExistsError, fs.move, "/a/one", "/a/b/two")
        raises(FileNotFoundError, fs.move, "/x", "/y")
        raises(FileNotFoundError, fs.move, "/a/one", "/x/one")
        eq([fs.read("/a/one"), fs.size("/")], ["123", 5])

    def test_size():
        """A folder's size is everything inside it"""
        eq([make().size(p) for p in ("/", "/a/b", "/a/one")], [5, 2, 3])
    ''',
    starter={
        "filesystem.py": '''
            class FileSystem:
                def mkdir(self, path):
                    raise NotImplementedError

                def write(self, path, text):
                    raise NotImplementedError

                def read(self, path):
                    raise NotImplementedError

                def ls(self, path):
                    raise NotImplementedError

                def move(self, source, target):
                    raise NotImplementedError

                def size(self, path):
                    raise NotImplementedError
        ''',
    },
)

exercise(
    "calculator", "Calculator with variables", "Building", "Medium", 45, "Big tech", ["Parsing", "Recursion"],
    """
    Build `Calculator`. `run(line)` works out one line and returns the result:

    - Whole and decimal numbers, `+ - * /`, brackets, and a minus in front, as in `-(2 + 3) * 4`.
    - `*` and `/` go before `+` and `-`. Equal ones go left to right.
    - `name = expression` stores a variable, and returns its value. Names are letters only.
    - `CalcError` for anything that can't be read, unknown names, and division by zero. After an error, variables are unchanged.

    Don't use `eval`, `exec` or `ast`: the input comes from strangers. The tests check.
    """,
    {
        "calculator.py": '''
            import re

            TOKEN = re.compile(r"\\s*(?:(\\d+\\.\\d+|\\d+)|([A-Za-z]+)|([-+*/()=]))")


            class CalcError(Exception):
                pass


            class Calculator:
                def __init__(self):
                    self.variables = {}

                def run(self, line):
                    self.tokens, self.position = tokenize(line), 0
                    name = None
                    if len(self.tokens) > 1 and self.tokens[0].isalpha() and self.tokens[1] == "=":
                        name, self.position = self.tokens[0], 2
                    value = self._sum()
                    if self._next() is not None:
                        raise CalcError(f"unexpected {self._next()}")
                    if name:
                        self.variables[name] = value
                    return value

                def _next(self):
                    return self.tokens[self.position] if self.position < len(self.tokens) else None

                def _take(self):
                    token = self._next()
                    self.position += 1
                    return token

                def _sum(self):
                    value = self._product()
                    while self._next() in ("+", "-"):
                        value = value + self._product() if self._take() == "+" else value - self._product()
                    return value

                def _product(self):
                    value = self._single()
                    while self._next() in ("*", "/"):
                        if self._take() == "*":
                            value *= self._single()
                        else:
                            divisor = self._single()
                            if divisor == 0:
                                raise CalcError("division by zero")
                            value /= divisor
                    return value

                def _single(self):
                    token = self._take()
                    if token is None:
                        raise CalcError("the line ends too early")
                    if token == "-":
                        return -self._single()
                    if token == "(":
                        value = self._sum()
                        if self._take() != ")":
                            raise CalcError("missing )")
                        return value
                    if token[0].isdigit():
                        return float(token) if "." in token else int(token)
                    if token in self.variables:
                        return self.variables[token]
                    raise CalcError(f"unexpected {token}")


            def tokenize(line):
                tokens, end = [], 0
                line = line.rstrip()
                while end < len(line):
                    match = TOKEN.match(line, end)
                    if not match:
                        raise CalcError(f"can\'t read {line[end:]}")
                    tokens.append(match[0].strip())
                    end = match.end()
                return tokens
        ''',
    },
    '''
    from calculator import CalcError, Calculator

    def test_order():
        """* goes before +, and brackets go first"""
        eq([Calculator().run(s) for s in ("2 + 3 * 4", "(2 + 3) * 4")], [14, 20])

    def test_variables():
        """Variables are remembered"""
        calc = Calculator()
        eq([calc.run("x = 5"), calc.run("x * 2")], [5, 10])
    ''',
    '''
    import calculator
    from calculator import CalcError, Calculator

    def test_left_to_right():
        """Equal operators go left to right"""
        eq([Calculator().run(s) for s in ("10 - 4 - 3", "100 / 10 / 2", "8 - 2 + 1")], [3, 5, 7])

    def test_minus():
        """A minus can go in front"""
        eq([Calculator().run(s) for s in ("-(2 + 3) * 4", "2 * -3", "--2", "1 - -1")], [-20, -6, 2, 2])

    def test_decimals():
        """Decimal numbers work"""
        eq(Calculator().run("1.5 * 2 + .5".replace(" .5", " 0.5")), 3.5)

    def test_errors():
        """Lines that make no sense are refused"""
        for line in ("", "2 +", "(2", "2)", "2 3", "a", "2 $ 3", "1 / 0", "= 3", "x = ", "2 = 3", "*2", "1..2"):
            raises(CalcError, Calculator().run, line)

    def test_error_changes_nothing():
        """A failed line doesn't change a variable"""
        calc = Calculator()
        calc.run("x = 1")
        raises(CalcError, calc.run, "x = 5 / 0")
        raises(CalcError, calc.run, "x = 5 5")
        eq(calc.run("x"), 1)

    def test_no_eval():
        """eval, exec and ast aren't used"""
        source = open(calculator.__file__, encoding="utf-8").read()
        for word in ("eval(", "exec(", "import ast", "from ast"):
            assert word not in source, f"found {word}"
    ''',
    starter={
        "calculator.py": '''
            class CalcError(Exception):
                pass


            class Calculator:
                def run(self, line):
                    raise NotImplementedError
        ''',
    },
)

exercise(
    "expense-splitter", "Who owes whom", "Building", "Medium", 40, "Startup", ["Money", "Greedy"],
    """
    Friends share costs on a trip and settle up at the end. Build `Trip`. Amounts are in cents.

    - `Trip(people)` starts with a list of names.
    - `spend(payer, amount, shared_by=None)`: `payer` paid for everyone in `shared_by` (by default, everybody). When it doesn't
      divide evenly, the first people in `shared_by` pay one cent more.
    - `balances()`: a dict with how much each person is owed. Negative means they owe. It always adds up to 0.
    - `settle()`: a list of `(from, to, amount)` payments that brings everyone to 0. Use at most one payment fewer than
      the number of people with a balance.

    Raise `ValueError` for an unknown person, an amount below 1, or an empty `shared_by`.
    """,
    {
        "trip.py": '''
            class Trip:
                def __init__(self, people):
                    self.owed = dict.fromkeys(people, 0)

                def spend(self, payer, amount, shared_by=None):
                    sharers = list(self.owed) if shared_by is None else list(shared_by)
                    if amount < 1 or not sharers or not {payer, *sharers} <= self.owed.keys():
                        raise ValueError("check the amount and the names")
                    share, extra = divmod(amount, len(sharers))
                    self.owed[payer] += amount
                    for i, person in enumerate(sharers):
                        self.owed[person] -= share + (i < extra)

                def balances(self):
                    return dict(self.owed)

                def settle(self):
                    left = self.balances()
                    payments = []
                    while any(left.values()):
                        debtor, creditor = min(left, key=left.get), max(left, key=left.get)
                        amount = min(-left[debtor], left[creditor])
                        left[debtor] += amount
                        left[creditor] -= amount
                        payments.append((debtor, creditor, amount))
                    return payments
        ''',
    },
    '''
    from trip import Trip

    def test_even():
        """Two people share a dinner"""
        trip = Trip(["ana", "bo"])
        trip.spend("ana", 3000)
        eq(trip.balances(), {"ana": 1500, "bo": -1500})
        eq(trip.settle(), [("bo", "ana", 1500)])

    def test_some_people():
        """Not everyone has to share"""
        trip = Trip(["ana", "bo", "cy"])
        trip.spend("ana", 1000, ["bo", "cy"])
        eq(trip.balances(), {"ana": 1000, "bo": -500, "cy": -500})
    ''',
    '''
    import random
    from trip import Trip

    def test_cents():
        """Odd cents go to the first people"""
        trip = Trip(["ana", "bo", "cy"])
        trip.spend("cy", 100)
        eq(trip.balances(), {"ana": -34, "bo": -33, "cy": 67})

    def test_settles():
        """The payments always settle the trip, with few payments"""
        rng = random.Random(1)
        for _ in range(50):
            people = list("abcdefg")
            trip = Trip(people)
            for _ in range(10):
                trip.spend(rng.choice(people), rng.randint(1, 9999), rng.sample(people, rng.randint(1, 7)))
            left = trip.balances()
            eq(sum(left.values()), 0)
            involved = sum(v != 0 for v in left.values())
            payments = trip.settle()
            for source, target, amount in payments:
                assert amount > 0
                left[source] += amount
                left[target] -= amount
            eq(set(left.values()), {0})
            assert len(payments) <= max(0, involved - 1), f"{len(payments)} payments for {involved} people"

    def test_settle_changes_nothing():
        """Asking who owes whom doesn't change the balances"""
        trip = Trip(["ana", "bo"])
        trip.spend("ana", 10)
        trip.settle()
        eq(trip.balances(), {"ana": 5, "bo": -5})

    def test_bad_input():
        """Bad input is refused and changes nothing"""
        trip = Trip(["ana", "bo"])
        for args in [("cy", 10), ("ana", 0), ("ana", 10, []), ("ana", 10, ["bo", "cy"])]:
            raises(ValueError, trip.spend, *args)
        eq(trip.balances(), {"ana": 0, "bo": 0})
    ''',
    starter={
        "trip.py": '''
            class Trip:
                def __init__(self, people):
                    raise NotImplementedError

                def spend(self, payer, amount, shared_by=None):
                    raise NotImplementedError

                def balances(self):
                    raise NotImplementedError

                def settle(self):
                    raise NotImplementedError
        ''',
    },
)

exercise(
    "template-engine", "Email templates", "Building", "Medium", 50, "Startup", ["Parsing", "Recursion"],
    """
    Build `render(template, data)` for marketing emails:

    - `{{ name }}` puts in a value. `{{ user.city }}` reaches into nested dicts. A missing value raises `TemplateError`.
    - Values are HTML-escaped (`& < > "`). `{{ raw name }}` doesn't escape.
    - `{% if name %}…{% end %}` shows the inside if the value is truthy. Here a missing value counts as false.
    - `{% for item in items %}…{% end %}` repeats the inside. `item` is only known inside the loop.
    - Blocks can be nested. A block that's never closed, an `end` too many or an unknown tag raises `TemplateError`.
    """,
    {
        "template.py": '''
            import re

            TAG = re.compile(r"(\\{\\{.*?\\}\\}|\\{%.*?%\\})", re.S)


            class TemplateError(Exception):
                pass


            def render(template, data):
                pieces = TAG.split(template)
                text, end = render_block(pieces, 0, data, True)
                if end != len(pieces):
                    raise TemplateError("an end without a block")
                return text


            def render_block(pieces, position, data, visible):
                """The text up to the matching end, and the position after it. Hidden blocks are still checked."""
                out = []
                while position < len(pieces):
                    piece = pieces[position]
                    position += 1
                    if piece.startswith("{{") and piece.endswith("}}"):
                        if visible:
                            out.append(value_of(piece[2:-2].split(), data))
                    elif piece.startswith("{%") and piece.endswith("%}"):
                        words = piece[2:-2].split()
                        if words == ["end"]:
                            return "".join(out), position - 1
                        text, position = render_tag(words, pieces, position, data, visible)
                        if position == len(pieces):
                            raise TemplateError(f"{piece} is never closed")
                        position += 1
                        out.append(text)
                    elif visible:
                        out.append(piece)
                return "".join(out), position


            def render_tag(words, pieces, position, data, visible):
                if len(words) == 2 and words[0] == "if":
                    return render_block(pieces, position, data, visible and bool(lookup(words[1], data, None)))
                if len(words) == 4 and words[0] == "for" and words[2] == "in":
                    texts, end = [], None
                    for item in lookup(words[3], data) if visible else ():
                        text, end = render_block(pieces, position, {**data, words[1]: item}, True)
                        texts.append(text)
                    if end is None:  # nothing to repeat: skip the inside
                        _, end = render_block(pieces, position, data, False)
                    return "".join(texts), end
                raise TemplateError(f"unknown tag: {\' \'.join(words)}")


            def value_of(words, data):
                if len(words) == 2 and words[0] == "raw":
                    return str(lookup(words[1], data))
                if len(words) != 1:
                    raise TemplateError(f"can\'t read {\' \'.join(words)}")
                text = str(lookup(words[0], data))
                for char, safe in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), (\'"\', "&quot;")):
                    text = text.replace(char, safe)
                return text


            REQUIRED = object()


            def lookup(path, data, default=REQUIRED):
                for part in path.split("."):
                    if not isinstance(data, dict) or part not in data:
                        if default is REQUIRED:
                            raise TemplateError(f"{path} is missing")
                        return default
                    data = data[part]
                return data
        ''',
    },
    '''
    from template import TemplateError, render

    def test_values():
        """Values are filled in"""
        eq(render("Hi {{ name }} from {{user.city}}!", {"name": "Ana", "user": {"city": "Oslo"}}), "Hi Ana from Oslo!")

    def test_loop():
        """A loop repeats its inside"""
        eq(render("{% for x in items %}[{{ x }}]{% end %}", {"items": [1, 2]}), "[1][2]")

    def test_if():
        """An if hides its inside"""
        eq([render("a{% if vip %}b{% end %}c", {"vip": v}) for v in (True, False)], ["abc", "ac"])
    ''',
    '''
    from template import TemplateError, render

    def test_escape():
        """Values are escaped once, unless they're raw"""
        eq(render("{{ x }} {{ raw x }}", {"x": '<b>"A&B"</b>'}), '&lt;b&gt;&quot;A&amp;B&quot;&lt;/b&gt; <b>"A&B"</b>')

    def test_values_are_not_templates():
        """A value that looks like a tag stays text"""
        eq(render("{{ x }}", {"x": "{% end %}"}), "{% end %}")

    def test_nested():
        """Blocks can be nested"""
        text = "{% for u in users %}{% if u.admin %}{% for r in u.roles %}{{ u.name }}:{{ r }} {% end %}{% end %}{% end %}"
        users = [{"name": "a", "admin": True, "roles": [1, 2]}, {"name": "b", "admin": False, "roles": [3]}]
        eq(render(text, {"users": users}), "a:1 a:2 ")

    def test_missing():
        """A missing value is an error, but not in an if or a hidden block"""
        raises(TemplateError, render, "{{ x }}", {})
        raises(TemplateError, render, "{% for x in xs %}{% end %}", {})
        eq(render("{% if x %}{{ x }}{% end %}ok", {}), "ok")

    def test_loop_variable():
        """The loop variable is gone after the loop, and hides an outer one inside it"""
        raises(TemplateError, render, "{% for x in xs %}{% end %}{{ x }}", {"xs": [1]})
        eq(render("{% for x in xs %}{{ x }}{% end %}{{ x }}", {"xs": [1, 2], "x": 9}), "129")

    def test_broken():
        """Broken templates are refused, even inside hidden blocks"""
        for text in ("{% if x %}", "{% end %}", "{% nope %}", "{% for x %}{% end %}", "{% if x %}{% nope %}{% end %}{% end %}",
                     "{% for x in xs %}{% if y %}{% end %}"):
            raises(TemplateError, render, text, {"x": 0, "xs": []})

    def test_plain():
        """Text without tags is unchanged"""
        eq(render("a { b } 100%\\n", {}), "a { b } 100%\\n")
    ''',
    starter={
        "template.py": '''
            class TemplateError(Exception):
                pass


            def render(template, data):
                raise NotImplementedError
        ''',
    },
)

exercise(
    "web-router", "Web router with middleware", "Building", "Hard", 60, "Startup", ["APIs", "Functions"],
    """
    Build the core of a small web framework. A request is a dict with `method` and `path`. A response is `(status, body)`.

    - `@app.route("GET", "/users/<id>")` registers a handler, called as `handler(request, id="7")`. `<id:int>` matches digits only and passes a number.
    - `app.handle(request)` returns the handler's response. A handler that returns only a body means status 200.
    - A path nobody knows is `(404, "Not found")`. A known path with another method is `(405, "Method not allowed")`.
    - Fixed parts beat parameters: `/users/me` wins over `/users/<id>`, whatever order they were added in.
    - `@app.middleware` registers `function(request, next)`, which returns `next(request)` or its own response. The first one registered is the outermost, and they also run for 404s.
    - A handler or middleware that raises an exception gives `(500, "Server error")`. Outer middleware sees that response, not the exception.
    """,
    {
        "app.py": '''
            class App:
                def __init__(self):
                    self.routes = []  # (method, parts, handler)
                    self.middlewares = []

                def route(self, method, pattern):
                    def register(handler):
                        self.routes.append((method, [read_part(p) for p in split(pattern)], handler))
                        return handler

                    return register

                def middleware(self, function):
                    self.middlewares.append(function)
                    return function

                def handle(self, request):
                    run = guarded(self._dispatch)
                    for function in reversed(self.middlewares):
                        run = guarded(wrap(function, run))
                    return run(request)

                def _dispatch(self, request):
                    found = []
                    for method, parts, handler in self.routes:
                        values = match(parts, split(request["path"]))
                        if values is not None:
                            # Fixed parts first, then numbers, then anything, compared from the left.
                            found.append(([kind for kind, _ in parts], method, handler, values))
                    if not found:
                        return 404, "Not found"
                    found = [f for f in found if f[1] == request["method"]]
                    if not found:
                        return 405, "Method not allowed"
                    _, _, handler, values = min(found, key=lambda f: f[0])
                    return handler(request, **values)


            FIXED, NUMBER, ANYTHING = range(3)


            def split(path):
                return path.strip("/").split("/")


            def read_part(part):
                if part.startswith("<") and part.endswith(":int>"):
                    return NUMBER, part[1:-5]
                if part.startswith("<") and part.endswith(">"):
                    return ANYTHING, part[1:-1]
                return FIXED, part


            def match(parts, path):
                """The values of the parameters, or None if the path doesn\'t fit."""
                if len(parts) != len(path):
                    return None
                values = {}
                for (kind, name), text in zip(parts, path):
                    if kind == FIXED:
                        if name != text:
                            return None
                    elif not text or (kind == NUMBER and not (text.isascii() and text.isdigit())):
                        return None
                    else:
                        values[name] = int(text) if kind == NUMBER else text
                return values


            def wrap(function, run):
                return lambda request: function(request, run)


            def guarded(function):
                def run(request):
                    try:
                        response = function(request)
                    except Exception:
                        return 500, "Server error"
                    return response if isinstance(response, tuple) else (200, response)

                return run
        ''',
    },
    '''
    from app import App

    def get(app, path, method="GET"):
        return app.handle({"method": method, "path": path})

    def test_route():
        """A handler gets the values from the path"""
        app = App()
        @app.route("GET", "/users/<id>")
        def user(request, id):
            return f"user {id}"
        eq(get(app, "/users/7"), (200, "user 7"))

    def test_not_found():
        """Unknown paths and wrong methods"""
        app = App()
        app.route("GET", "/a")(lambda request: (201, "made"))
        eq([get(app, "/a"), get(app, "/b"), get(app, "/a", "POST")], [(201, "made"), (404, "Not found"), (405, "Method not allowed")])
    ''',
    '''
    from app import App

    def get(app, path, method="GET"):
        return app.handle({"method": method, "path": path})

    def test_numbers():
        """An int parameter only matches digits"""
        app = App()
        app.route("GET", "/posts/<id:int>")(lambda request, id: id + 1)
        eq([get(app, "/posts/41"), get(app, "/posts/x"), get(app, "/posts/")], [(200, 42), (404, "Not found"), (404, "Not found")])

    def test_fixed_wins():
        """Fixed parts win, whatever the order"""
        app = App()
        app.route("GET", "/users/<id>")(lambda request, id: "any")
        app.route("GET", "/users/me")(lambda request: "me")
        app.route("GET", "/<a>/me")(lambda request, a: "far")
        eq([get(app, p)[1] for p in ("/users/me", "/users/7", "/x/me")], ["me", "any", "far"])

    def test_methods():
        """The same path can have a handler per method"""
        app = App()
        app.route("GET", "/a")(lambda request: "got")
        app.route("POST", "/<x>")(lambda request, x: "posted")
        eq([get(app, "/a"), get(app, "/a", "POST"), get(app, "/a", "PUT")[0]], [(200, "got"), (200, "posted"), 405])

    def test_middleware_order():
        """The first middleware is the outermost, and 404s pass through it"""
        app, log = App(), []
        for name in "ab":
            def add(name):
                @app.middleware
                def run(request, next):
                    log.append(name)
                    response = next(request)
                    log.append(name.upper())
                    return response
            add(name)
        eq(get(app, "/"), (404, "Not found"))
        eq("".join(log), "abBA")

    def test_middleware_stops():
        """Middleware can answer by itself"""
        app = App()
        app.middleware(lambda request, next: next(request) if request.get("user") else (401, "Log in"))
        app.route("GET", "/")(lambda request: "home")
        eq(get(app, "/"), (401, "Log in"))
        eq(app.handle({"method": "GET", "path": "/", "user": 1}), (200, "home"))

    def test_errors():
        """An exception becomes a 500 that outer middleware can see"""
        app, seen = App(), []
        @app.middleware
        def log(request, next):
            response = next(request)
            seen.append(response)
            return response
        @app.middleware
        def broken(request, next):
            return next(request) if request["path"] == "/a" else 1 / 0
        app.route("GET", "/a")(lambda request: {}["x"])
        eq([get(app, "/a"), get(app, "/b")], [(500, "Server error")] * 2)
        eq(seen, [(500, "Server error")] * 2)
    ''',
    starter={
        "app.py": '''
            class App:
                def route(self, method, pattern):
                    raise NotImplementedError

                def middleware(self, function):
                    raise NotImplementedError

                def handle(self, request):
                    raise NotImplementedError
        ''',
    },
)

exercise(
    "query-engine", "A tiny SQL engine", "Building", "Hard", 70, "Big tech", ["Parsing", "Data"],
    """
    Build `query(sql, tables)`. `tables` maps a name to a list of rows (dicts). It returns a list of new dicts.

    ```
    SELECT name, age FROM people WHERE age >= 30 AND city = 'Oslo' ORDER BY age DESC, name LIMIT 5
    SELECT city, COUNT(*), SUM(age) FROM people GROUP BY city
    ```

    - `SELECT *` or a list of columns. `WHERE`, `GROUP BY`, `ORDER BY` and `LIMIT` are optional and come in that order.
    - Conditions are `= != < <= > >=` between a column and a whole number or a `'text'`, joined by `AND` and `OR`. `AND` binds tighter. No brackets.
    - `COUNT(*)`, `SUM(column)`, `MIN(column)` and `MAX(column)`, with or without `GROUP BY`. The result column is named as written, in this exact form.
    - Groups come in the order they first appear. `ORDER BY` can use any column of the result, or of the table if nothing is grouped.
    - Keywords work in any case. Without `GROUP BY`, a query with `COUNT` or `SUM` always gives one row, with 0 when nothing matches; `MIN` and `MAX` then give `None`.
    - Raise `QueryError` for queries that can't be read, and for unknown tables and columns.
    """,
    {
        "engine.py": '''
            import operator
            import re

            TOKEN = re.compile(r"\\s*(?:(\'[^\']*\')|(-?\\d+)|(\\w+)|(!=|<=|>=|[=<>,*()]))")
            COMPARE = {
                "=": operator.eq, "!=": operator.ne, "<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge,
            }
            AGGREGATES = {
                "COUNT": len,
                "SUM": sum,
                "MIN": lambda values: min(values, default=None),
                "MAX": lambda values: max(values, default=None),
            }


            class QueryError(Exception):
                pass


            class Reader:
                def __init__(self, sql):
                    self.tokens, self.position = [], 0
                    end, sql = 0, sql.rstrip()
                    while end < len(sql):
                        match = TOKEN.match(sql, end)
                        if not match:
                            raise QueryError(f"can\'t read {sql[end:]}")
                        self.tokens.append(match[0].strip())
                        end = match.end()

                def peek(self, *words):
                    found = [t.upper() for t in self.tokens[self.position : self.position + len(words)]]
                    return found == list(words)

                def accept(self, *words):
                    if self.peek(*words):
                        self.position += len(words)
                        return True
                    return False

                def expect(self, *words):
                    if not self.accept(*words):
                        raise QueryError(f"expected {\' \'.join(words)}")

                def token(self):
                    if self.position == len(self.tokens):
                        raise QueryError("the query ends too early")
                    self.position += 1
                    return self.tokens[self.position - 1]

                def name(self):
                    token = self.token()
                    if not re.fullmatch(r"[A-Za-z_]\\w*", token):
                        raise QueryError(f"expected a name, not {token}")
                    return token

                def number(self):
                    token = self.token()
                    if not token.isdigit():
                        raise QueryError(f"expected a number, not {token}")
                    return int(token)

                def many(self, read):
                    items = [read()]
                    while self.accept(","):
                        items.append(read())
                    return items


            def read_column(reader):
                """(aggregate or None, column)"""
                name = reader.name()
                if not reader.accept("("):
                    return None, name
                function = name.upper()
                if function not in AGGREGATES:
                    raise QueryError(f"unknown function {name}")
                column = "*" if function == "COUNT" and reader.accept("*") else reader.name()
                if function == "COUNT" and column != "*":
                    raise QueryError("only COUNT(*) is supported")
                reader.expect(")")
                return function, column


            def label(column):
                function, name = column
                return f"{function}({name})" if function else name


            def read_condition(reader):
                """Alternatives (OR), each a list of comparisons that must all hold (AND)."""
                alternatives = [[]]
                while True:
                    column, symbol, text = reader.name(), reader.token(), reader.token()
                    if symbol not in COMPARE:
                        raise QueryError(f"unknown comparison {symbol}")
                    if text.startswith("\'"):
                        value = text[1:-1]
                    elif re.fullmatch(r"-?\\d+", text):
                        value = int(text)
                    else:
                        raise QueryError(f"expected a value, not {text}")
                    alternatives[-1].append((column, COMPARE[symbol], value))
                    if reader.accept("OR"):
                        alternatives.append([])
                    elif not reader.accept("AND"):
                        return alternatives


            def read_order(reader):
                column = label(read_column(reader))
                if reader.accept("DESC"):
                    return column, True
                reader.accept("ASC")
                return column, False


            def value(row, column):
                if column not in row:
                    raise QueryError(f"unknown column {column}")
                return row[column]


            def compare(row, column, test, wanted):
                found = value(row, column)
                try:
                    return test(found, wanted)
                except TypeError:
                    raise QueryError(f"can\'t compare {column}") from None


            def query(sql, tables):
                reader = Reader(sql)
                reader.expect("SELECT")
                columns = None if reader.accept("*") else reader.many(lambda: read_column(reader))
                reader.expect("FROM")
                table = reader.name()
                condition = read_condition(reader) if reader.accept("WHERE") else [[]]
                group = reader.many(reader.name) if reader.accept("GROUP", "BY") else []
                order = reader.many(lambda: read_order(reader)) if reader.accept("ORDER", "BY") else []
                limit = reader.number() if reader.accept("LIMIT") else None
                if reader.position != len(reader.tokens):
                    raise QueryError(f"unexpected {reader.token()}")
                if table not in tables:
                    raise QueryError(f"unknown table {table}")

                rows = [r for r in tables[table] if any(all(compare(r, *c) for c in option) for option in condition)]
                if group or any(function for function, _ in columns or []):
                    # Pairs of (row for sorting, row for the result)
                    pairs = [(row, row) for row in grouped(rows, columns, group)]
                elif columns is None:
                    pairs = [(row, dict(row)) for row in rows]
                else:
                    pairs = [(row, {name: value(row, name) for _, name in columns}) for row in rows]
                for column, descending in reversed(order):
                    pairs.sort(key=lambda pair: value(pair[0], column), reverse=descending)
                return [result for _, result in pairs][:limit]


            def grouped(rows, columns, group):
                if columns is None or any(not function and name not in group for function, name in columns):
                    raise QueryError("a column is neither grouped nor counted")
                groups = {} if group else {(): []}
                for row in rows:
                    groups.setdefault(tuple(value(row, name) for name in group), []).append(row)
                result = []
                for key, members in groups.items():
                    known = dict(zip(group, key))
                    result.append(
                        {
                            label((function, name)): AGGREGATES[function](
                                members if name == "*" else [value(row, name) for row in members]
                            ) if function else known[name]
                            for function, name in columns
                        }
                    )
                return result
        ''',
    },
    '''
    from engine import QueryError, query

    PEOPLE = {"people": [
        {"name": "Ana", "age": 34, "city": "Oslo"},
        {"name": "Bo", "age": 28, "city": "Bergen"},
        {"name": "Cy", "age": 41, "city": "Oslo"},
    ]}

    def test_select():
        """Pick columns and filter rows"""
        eq(query("SELECT name FROM people WHERE age > 30", PEOPLE), [{"name": "Ana"}, {"name": "Cy"}])

    def test_order():
        """Sort and limit"""
        eq(query("select name, age from people order by age desc limit 2", PEOPLE),
           [{"name": "Cy", "age": 41}, {"name": "Ana", "age": 34}])

    def test_group():
        """Count per group"""
        eq(query("SELECT city, COUNT(*) FROM people GROUP BY city", PEOPLE),
           [{"city": "Oslo", "COUNT(*)": 2}, {"city": "Bergen", "COUNT(*)": 1}])
    ''',
    '''
    from engine import QueryError, query

    PEOPLE = {"people": [
        {"name": "Ana", "age": 34, "city": "Oslo"},
        {"name": "Bo", "age": 28, "city": "Bergen"},
        {"name": "Cy", "age": 41, "city": "Oslo"},
        {"name": "Di", "age": 28, "city": "Oslo"},
    ]}
    run = lambda sql: query(sql, PEOPLE)
    names = lambda sql: [row["name"] for row in run(sql)]

    def test_star():
        """SELECT * returns copies"""
        rows = run("SELECT * FROM people LIMIT 1")
        eq(rows, [PEOPLE["people"][0]])
        rows[0]["name"] = "changed"
        eq(PEOPLE["people"][0]["name"], "Ana")

    def test_and_or():
        """AND binds tighter than OR"""
        eq(names("SELECT name FROM people WHERE name = 'Bo' OR city = 'Oslo' AND age < 30"), ["Bo", "Di"])

    def test_sort_by_two():
        """Sort by several columns, also ones that aren't shown"""
        eq(names("SELECT name FROM people ORDER BY age, name DESC"), ["Di", "Bo", "Ana", "Cy"])

    def test_totals():
        """Totals per group can be sorted on"""
        eq(run("SELECT city, SUM(age), MIN(age) FROM people GROUP BY city ORDER BY SUM(age)"),
           [{"city": "Bergen", "SUM(age)": 28, "MIN(age)": 28}, {"city": "Oslo", "SUM(age)": 103, "MIN(age)": 28}])

    def test_nothing_matches():
        """Totals over nothing still give one row"""
        eq(run("SELECT COUNT(*), SUM(age), MAX(age) FROM people WHERE age > 99"), [{"COUNT(*)": 0, "SUM(age)": 0, "MAX(age)": None}])
        eq(run("SELECT city, COUNT(*) FROM people WHERE age > 99 GROUP BY city"), [])

    def test_text():
        """Text can contain spaces and keywords"""
        eq(names("SELECT name FROM people WHERE city != 'New York AND more' LIMIT 1"), ["Ana"])

    def test_errors():
        """Queries that can't be read are refused"""
        for sql in ("", "SELECT", "SELECT name people", "SELECT nope FROM people", "SELECT * FROM nope", "SELECT * FROM people WHERE",
                    "SELECT * FROM people LIMIT x", "SELECT * FROM people LIMIT 1 WHERE age = 1", "SELECT * FROM people WHERE age ~ 3",
                    "SELECT name, COUNT(*) FROM people", "SELECT * FROM people ORDER BY nope", "SELECT * FROM people WHERE name > 3"):
            raises(QueryError, query, sql, PEOPLE)
    ''',
    starter={
        "engine.py": '''
            class QueryError(Exception):
                pass


            def query(sql, tables):
                raise NotImplementedError
        ''',
    },
)
