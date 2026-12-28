"""Extend-the-code exercises: a small working program and a feature request."""

from .core import exercise

exercise(
    "todo-filters", "Add filters to a to-do list", "Extending code", "Easy", 25, "Startup", ["Filtering", "Sorting"],
    """
    The to-do app works, but people with long lists get lost. Add to `TodoList.find`:

    1. `tag`: only tasks with that tag.
    2. `done`: `True` for finished tasks, `False` for open ones, `None` (the default) for both.
    3. Results sorted by due date, earliest first. Tasks without a due date come last. Ties keep the order they were added in.

    Filters can be combined. Due dates are strings such as `"2026-03-01"`.
    """,
    {
        "todo.py": '''
            class TodoList:
                def __init__(self):
                    self.tasks = []

                def add(self, title, due=None, tags=()):
                    task = {"title": title, "due": due, "tags": set(tags), "done": False}
                    self.tasks.append(task)
                    return task

                def finish(self, title):
                    for task in self.tasks:
                        if task["title"] == title:
                            task["done"] = True

                def find(self, tag=None, done=None):
                    """Titles of the matching tasks."""
                    found = [
                        t for t in self.tasks
                        if (tag is None or tag in t["tags"]) and (done is None or t["done"] == done)
                    ]
                    found.sort(key=lambda t: (t["due"] is None, t["due"] or ""))
                    return [t["title"] for t in found]
        ''',
    },
    '''
    from todo import TodoList

    def make():
        todo = TodoList()
        todo.add("report", "2026-03-05", ["work"])
        todo.add("milk", None, ["home"])
        todo.add("invoice", "2026-03-01", ["work", "money"])
        todo.finish("report")
        return todo

    def test_everything():
        """Without filters, everything is listed by due date"""
        eq(make().find(), ["invoice", "report", "milk"])

    def test_tag():
        """Filter by tag"""
        eq(make().find(tag="work"), ["invoice", "report"])
    ''',
    '''
    from todo import TodoList

    def test_done():
        """Filter by finished or open"""
        todo = TodoList()
        todo.add("a"); todo.add("b")
        todo.finish("a")
        eq([todo.find(done=True), todo.find(done=False)], [["a"], ["b"]])

    def test_combined():
        """Filters work together"""
        todo = TodoList()
        todo.add("a", tags=["x"]); todo.add("b", tags=["x"]); todo.add("c")
        todo.finish("a"); todo.finish("c")
        eq(todo.find(tag="x", done=True), ["a"])

    def test_ties():
        """Ties keep the order they were added in, and the list itself isn't reordered"""
        todo = TodoList()
        for title, due in [("z", None), ("b", "2026-01-02"), ("a", "2026-01-02"), ("c", None)]:
            todo.add(title, due)
        eq(todo.find(), ["b", "a", "z", "c"])
        eq([t["title"] for t in todo.tasks], ["z", "b", "a", "c"])
    ''',
    starter={
        "todo.py": '''
            class TodoList:
                def __init__(self):
                    self.tasks = []

                def add(self, title, due=None, tags=()):
                    task = {"title": title, "due": due, "tags": set(tags), "done": False}
                    self.tasks.append(task)
                    return task

                def finish(self, title):
                    for task in self.tasks:
                        if task["title"] == title:
                            task["done"] = True

                def find(self):
                    """Titles of the matching tasks."""
                    return [t["title"] for t in self.tasks]
        ''',
    },
)

exercise(
    "short-links", "Custom and expiring short links", "Extending code", "Easy", 25, "Startup", ["APIs", "Validation"],
    """
    The link shortener hands out codes `1`, `2`, `3`… Marketing wants more. Extend `Links.shorten(url, alias=None, expires=None)`:

    1. `alias`: use this code instead. Raise `ValueError` if it's taken, or if it isn't made of letters, digits and dashes only.
    2. `expires`: a time after which the link stops working. At exactly that time it's already gone.
    3. An automatic code must never clash with an alias, for example if somebody picked `2`.
    4. An alias can be used again once its link has expired.

    `resolve` returns the URL, or `None` for codes that don't exist or have expired.
    """,
    {
        "links.py": '''
            import re


            class Links:
                def __init__(self, clock):
                    self.clock = clock
                    self.links = {}  # code -> (url, expiry time or None)
                    self.counter = 0

                def shorten(self, url, alias=None, expires=None):
                    if alias is None:
                        code = self.next_code()
                    elif not re.fullmatch(r"[A-Za-z0-9-]+", alias):
                        raise ValueError("an alias can only have letters, digits and dashes")
                    elif self.resolve(alias) is not None:
                        raise ValueError("that alias is taken")
                    else:
                        code = alias
                    self.links[code] = (url, expires)
                    return code

                def next_code(self):
                    while True:
                        self.counter += 1
                        if str(self.counter) not in self.links:
                            return str(self.counter)

                def resolve(self, code):
                    url, expires = self.links.get(code, (None, None))
                    if expires is not None and self.clock() >= expires:
                        return None
                    return url
        ''',
    },
    '''
    from links import Links

    def test_still_works():
        """Automatic codes still count up"""
        links = Links(lambda: 0)
        eq([links.shorten("a.com"), links.shorten("b.com")], ["1", "2"])
        eq(links.resolve("2"), "b.com")

    def test_alias():
        """A link can have a custom code"""
        links = Links(lambda: 0)
        eq(links.shorten("a.com", alias="spring-sale"), "spring-sale")
        eq(links.resolve("spring-sale"), "a.com")
    ''',
    '''
    from links import Links

    def test_taken():
        """An alias can't be taken twice"""
        links = Links(lambda: 0)
        links.shorten("a.com", alias="x")
        raises(ValueError, links.shorten, "b.com", alias="x")
        eq(links.resolve("x"), "a.com")

    def test_bad_alias():
        """Aliases with other characters, or none at all, are refused"""
        links = Links(lambda: 0)
        for alias in ("", "a b", "a/b", "x\\n"):
            raises(ValueError, links.shorten, "a.com", alias=alias)

    def test_no_clash():
        """Automatic codes skip aliases"""
        links = Links(lambda: 0)
        links.shorten("mine.com", alias="2")
        eq([links.shorten("a.com"), links.shorten("b.com")], ["1", "3"])
        eq(links.resolve("2"), "mine.com")

    def test_expiry():
        """A link stops working at its expiry time, and its alias is free again"""
        now = [0]
        links = Links(lambda: now[0])
        links.shorten("old.com", alias="x", expires=10)
        now[0] = 9
        eq(links.resolve("x"), "old.com")
        now[0] = 10
        eq(links.resolve("x"), None)
        links.shorten("new.com", alias="x")
        eq(links.resolve("x"), "new.com")
    ''',
    starter={
        "links.py": '''
            class Links:
                def __init__(self, clock):
                    self.clock = clock  # call it to get the current time
                    self.links = {}
                    self.counter = 0

                def shorten(self, url):
                    self.counter += 1
                    code = str(self.counter)
                    self.links[code] = url
                    return code

                def resolve(self, code):
                    return self.links.get(code)
        ''',
    },
)

exercise(
    "report-formats", "A second format for the sales report", "Extending code", "Easy", 25, "Big tech", ["Refactoring", "Formatting"],
    """
    `sales_report` returns plain text. Finance wants the same numbers as CSV. Add `sales_report(sales, format="text")`:

    1. `format="text"` gives exactly what it gives today.
    2. `format="csv"` gives a header `region,orders,total`, then the same rows, with totals such as `1234.50`.
    3. In CSV, put a region in double quotes if it contains a comma or a quote, and double any quotes inside it.
    4. Any other format raises `ValueError`.

    Try not to repeat the code that adds up the numbers. Amounts are in cents.
    """,
    {
        "report.py": '''
            def sales_report(sales, format="text"):
                """`sales` is a list of (region, amount in cents)."""
                if format not in FORMATS:
                    raise ValueError(f"unknown format: {format}")
                return FORMATS[format](summarise(sales))


            def summarise(sales):
                totals = {}
                for region, cents in sales:
                    orders, total = totals.get(region, (0, 0))
                    totals[region] = (orders + 1, total + cents)
                return [(region, *totals[region]) for region in sorted(totals)]


            def as_text(rows):
                lines = [f"{region}: {orders} orders, ${cents / 100:,.2f}" for region, orders, cents in rows]
                return "\\n".join(lines) or "No sales"


            def as_csv(rows):
                lines = [f"{quote(region)},{orders},{cents / 100:.2f}" for region, orders, cents in rows]
                return "\\n".join(["region,orders,total", *lines])


            def quote(text):
                if "," in text or '"' in text:
                    return '"' + text.replace('"', '""') + '"'
                return text


            FORMATS = {"text": as_text, "csv": as_csv}
        ''',
    },
    '''
    from report import sales_report

    SALES = [("West", 100000), ("East", 2550), ("West", 23450)]

    def test_text():
        """The text report hasn't changed"""
        eq(sales_report(SALES), "East: 1 orders, $25.50\\nWest: 2 orders, $1,234.50")

    def test_csv():
        """The CSV report has the same numbers"""
        eq(sales_report(SALES, format="csv"), "region,orders,total\\nEast,1,25.50\\nWest,2,1234.50")
    ''',
    '''
    from report import sales_report

    def test_quotes():
        """Commas and quotes in a region are escaped"""
        eq(sales_report([("Bergen, NO", 100), ('The "Hub"', 200)], format="csv"),
           'region,orders,total\\n"Bergen, NO",1,1.00\\n"The ""Hub""",1,2.00')

    def test_empty():
        """No sales"""
        eq([sales_report([]), sales_report([], "csv")], ["No sales", "region,orders,total"])

    def test_unknown():
        """Other formats are refused"""
        raises(ValueError, sales_report, [], "pdf")
    ''',
    starter={
        "report.py": '''
            def sales_report(sales):
                """`sales` is a list of (region, amount in cents)."""
                totals = {}
                for region, cents in sales:
                    orders, total = totals.get(region, (0, 0))
                    totals[region] = (orders + 1, total + cents)
                lines = []
                for region in sorted(totals):
                    orders, cents = totals[region]
                    lines.append(f"{region}: {orders} orders, ${cents / 100:,.2f}")
                return "\\n".join(lines) or "No sales"
        ''',
    },
)

exercise(
    "store-transactions", "Transactions for a key-value store", "Extending code", "Medium", 40, "Big tech", ["State", "Transactions"],
    """
    Add transactions to the in-memory store:

    - `begin()` starts one. They can be nested.
    - `rollback()` undoes everything since the latest `begin()`.
    - `commit()` keeps the changes, as part of the transaction around it if there is one.
    - `rollback` and `commit` raise `RuntimeError` when no transaction is open.

    `get`, `set`, `delete` and `count` must see changes made inside open transactions. `count(value)` says how many keys
    have that value, and it should stay fast on a big store. Avoid copying the whole store on `begin`.
    """,
    {
        "store.py": '''
            from collections import Counter

            MISSING = object()


            class Store:
                def __init__(self):
                    self.data = {}
                    self.counts = Counter()
                    self.undo = []  # one dict per open transaction: key -> value before it

                def get(self, key, default=None):
                    return self.data.get(key, default)

                def set(self, key, value):
                    self._change(key, value)

                def delete(self, key):
                    self._change(key, MISSING)

                def count(self, value):
                    return self.counts[value]

                def begin(self):
                    self.undo.append({})

                def rollback(self):
                    for key, value in self._close().items():
                        self._apply(key, value)

                def commit(self):
                    changes = self._close()
                    if self.undo:
                        self.undo[-1] = {**changes, **self.undo[-1]}  # the outer one's older values win

                def _close(self):
                    if not self.undo:
                        raise RuntimeError("no open transaction")
                    return self.undo.pop()

                def _change(self, key, value):
                    if self.undo:
                        self.undo[-1].setdefault(key, self.data.get(key, MISSING))
                    self._apply(key, value)

                def _apply(self, key, value):
                    if key in self.data:
                        self.counts[self.data.pop(key)] -= 1
                    if value is not MISSING:
                        self.data[key] = value
                        self.counts[value] += 1
        ''',
    },
    '''
    from store import Store

    def test_basics():
        """The store still works without transactions"""
        store = Store()
        store.set("a", 1); store.set("b", 1); store.delete("a")
        eq([store.get("a"), store.get("b"), store.count(1)], [None, 1, 1])

    def test_rollback():
        """Rolling back restores the old value"""
        store = Store()
        store.set("a", 1)
        store.begin()
        store.set("a", 2)
        eq(store.get("a"), 2)
        store.rollback()
        eq(store.get("a"), 1)
    ''',
    '''
    from store import Store

    def test_nested():
        """An inner rollback leaves the outer changes alone"""
        store = Store()
        store.begin(); store.set("a", 1)
        store.begin(); store.set("a", 2); store.set("b", 9)
        store.rollback()
        eq([store.get("a"), store.get("b")], [1, None])
        store.commit()
        eq(store.get("a"), 1)

    def test_inner_commit_outer_rollback():
        """Rolling back the outer transaction undoes a committed inner one"""
        store = Store()
        store.set("a", 0)
        store.begin(); store.set("a", 1)
        store.begin(); store.set("a", 2); store.set("b", 2)
        store.commit()
        eq(store.get("a"), 2)
        store.rollback()
        eq([store.get("a"), store.get("b")], [0, None])

    def test_delete():
        """Deleting can be undone, and new keys disappear"""
        store = Store()
        store.set("a", 1)
        store.begin(); store.delete("a"); store.set("n", 1); store.set("a", 5)
        store.rollback()
        eq([store.get("a"), store.get("n"), store.count(1), store.count(5)], [1, None, 1, 0])

    def test_nothing_open():
        """There must be a transaction to end"""
        store = Store()
        raises(RuntimeError, store.rollback)
        store.begin(); store.commit()
        raises(RuntimeError, store.commit)

    def test_none_is_a_value():
        """A stored None survives a rollback"""
        store = Store()
        store.set("a", None)
        store.begin(); store.set("a", 1); store.rollback()
        eq([store.get("a", "gone"), store.count(None)], [None, 1])

    def test_big_store():
        """Many small transactions on a big store are quick"""
        store = Store()
        for i in range(20000):
            store.set(i, i)
        for i in range(2000):
            store.begin(); store.set(i, -1); store.rollback(); store.count(i)
        eq(store.count(-1), 0)
    ''',
    starter={
        "store.py": '''
            class Store:
                def __init__(self):
                    self.data = {}

                def get(self, key, default=None):
                    return self.data.get(key, default)

                def set(self, key, value):
                    self.data[key] = value

                def delete(self, key):
                    self.data.pop(key, None)

                def count(self, value):
                    return sum(v == value for v in self.data.values())
        ''',
    },
)

exercise(
    "search-phrases", "Phrases and exclusions in search", "Extending code", "Medium", 40, "Big tech", ["Search", "Parsing"],
    """
    The help centre search finds articles that contain every word of the query. Extend it:

    1. `"reset password"` in double quotes only matches those words next to each other, in that order.
    2. `-billing` leaves out articles that contain the word. `-"credit card"` leaves out a phrase.
    3. Results are ordered by how often the wanted words and phrases appear in total, most first. Ties are in A to Z order of the id.

    Upper and lower case don't matter. A query with nothing wanted in it (empty, or only exclusions) finds nothing.
    """,
    {
        "words.py": '''
            import re


            def words(text):
                return re.findall(r"[a-z0-9]+", text.lower())
        ''',
        "search.py": '''
            import re

            from words import words


            class Search:
                def __init__(self):
                    self.articles = {}  # id -> its words, in order

                def add(self, article_id, text):
                    self.articles[article_id] = words(text)

                def find(self, query):
                    """Ids of the articles that match."""
                    wanted, unwanted = parse(query)
                    if not wanted:
                        return []
                    scores = {}
                    for article_id, text in self.articles.items():
                        counts = [occurrences(phrase, text) for phrase in wanted]
                        if all(counts) and not any(occurrences(phrase, text) for phrase in unwanted):
                            scores[article_id] = sum(counts)
                    return sorted(scores, key=lambda i: (-scores[i], i))


            def parse(query):
                """The wanted and the unwanted phrases, each a list of words."""
                wanted, unwanted = [], []
                for minus, quoted, plain in re.findall(r\'(?<!\\S)(-?)(?:"([^"]*)"|(\\S+))\', query):
                    if phrase := words(quoted or plain):
                        (unwanted if minus else wanted).append(phrase)
                return wanted, unwanted


            def occurrences(phrase, text):
                n = len(phrase)
                return sum(text[i : i + n] == phrase for i in range(len(text) - n + 1))
        ''',
    },
    '''
    from search import Search

    def make():
        search = Search()
        search.add("a", "Reset your password. The password must be new.")
        search.add("b", "How to reset password settings")
        search.add("c", "Billing and password help")
        return search

    def test_all_words():
        """Every word must appear"""
        eq(make().find("password reset"), ["a", "b"])

    def test_phrase():
        """Quoted words must be next to each other"""
        eq(make().find('"reset password"'), ["b"])
    ''',
    '''
    from search import Search

    def make(**articles):
        search = Search()
        for name, text in articles.items():
            search.add(name, text)
        return search

    def test_exclude():
        """A minus leaves out a word"""
        eq(make(a="password help", b="password billing").find("password -billing"), ["a"])

    def test_exclude_phrase():
        """A minus leaves out a phrase, but not its separate words"""
        search = make(a="card for credit", b="pay by credit card")
        eq(search.find('card -"credit card"'), ["a"])

    def test_order():
        """More mentions come first, then A to Z"""
        eq(make(c="x x y", b="x", a="x", d="x x x").find("x"), ["d", "c", "a", "b"])

    def test_nothing_wanted():
        """Nothing wanted finds nothing"""
        search = make(a="hello")
        eq([search.find(q) for q in ("", "-bye", '""', "?!")], [[], [], [], []])

    def test_case():
        """Upper and lower case don't matter"""
        eq(make(a="Reset PASSWORD").find('"reset Password"'), ["a"])

    def test_dash_inside():
        """A dash inside a word isn't an exclusion"""
        eq(make(a="sign in with a one time code").find("sign-in"), ["a"])
    ''',
    starter={
        "words.py": '''
            import re


            def words(text):
                return re.findall(r"[a-z0-9]+", text.lower())
        ''',
        "search.py": '''
            from words import words


            class Search:
                def __init__(self):
                    self.articles = {}  # id -> its words, in order

                def add(self, article_id, text):
                    self.articles[article_id] = words(text)

                def find(self, query):
                    """Ids of the articles that match."""
                    wanted = words(query)
                    return sorted(i for i, text in self.articles.items() if wanted and all(w in text for w in wanted))
        ''',
    },
)

exercise(
    "feature-flags", "Roll a feature out to 10% of users", "Extending code", "Medium", 35, "Startup", ["Hashing", "Rules"],
    """
    Flags are on or off for everyone. Extend `Flags.define(name, on=False, percent=None, allow=(), deny=())` so that `is_on(name, user)`
    follows these rules, first match wins:

    1. Users in `deny` never get the feature, and users in `allow` always do. `deny` beats `allow`.
    2. With `percent`, that share of users gets it. The same user always gets the same answer, even after a restart.
    3. Raising the percentage only adds users. Nobody who has the feature loses it.
    4. Different flags pick different users, so the same people don't get every experiment.
    5. Otherwise `on` decides. An unknown flag is off.

    Use the given `bucket` helper as your source of "randomness". Python's own `hash()` changes on every start.
    """,
    {
        "bucket.py": '''
            import hashlib


            def bucket(text):
                """A number from 0 to 99 that is always the same for the same text."""
                return int(hashlib.sha256(text.encode()).hexdigest(), 16) % 100
        ''',
        "flags.py": '''
            from bucket import bucket


            class Flags:
                def __init__(self):
                    self.flags = {}

                def define(self, name, on=False, percent=None, allow=(), deny=()):
                    if percent is not None and not 0 <= percent <= 100:
                        raise ValueError("percent must be from 0 to 100")
                    self.flags[name] = {"on": on, "percent": percent, "allow": set(allow), "deny": set(deny)}

                def is_on(self, name, user):
                    flag = self.flags.get(name)
                    if flag is None or user in flag["deny"]:
                        return False
                    if user in flag["allow"]:
                        return True
                    if flag["percent"] is not None:
                        return bucket(f"{name}:{user}") < flag["percent"]
                    return flag["on"]
        ''',
    },
    '''
    from flags import Flags

    USERS = [f"user{i}" for i in range(2000)]

    def test_on_off():
        """Flags can still be on or off for everyone"""
        flags = Flags()
        flags.define("a", on=True)
        flags.define("b")
        eq([flags.is_on(n, "ana") for n in ("a", "b", "unknown")], [True, False, False])

    def test_share():
        """10% means about 10% of users"""
        flags = Flags()
        flags.define("new", percent=10)
        share = sum(flags.is_on("new", u) for u in USERS) / len(USERS)
        assert 0.07 < share < 0.13, f"{share:.0%} of users got it"
    ''',
    '''
    from flags import Flags

    USERS = [f"user{i}" for i in range(2000)]

    def chosen(name, percent):
        flags = Flags()
        flags.define(name, percent=percent)
        return {u for u in USERS if flags.is_on(name, u)}

    def test_only_adds():
        """Raising the percentage keeps everyone who had it"""
        assert chosen("a", 10) < chosen("a", 30) < chosen("a", 80)

    def test_limits():
        """0% is nobody and 100% is everybody"""
        eq([len(chosen("a", 0)), len(chosen("a", 100))], [0, len(USERS)])

    def test_independent():
        """Two flags pick different users"""
        both = chosen("a", 50) & chosen("b", 50)
        assert 350 < len(both) < 650, f"{len(both)} of 2000 users are in both halves"

    def test_lists():
        """deny beats allow, and both beat the percentage"""
        flags = Flags()
        flags.define("a", percent=0, allow=["ana", "bo"], deny=["bo"])
        eq([flags.is_on("a", u) for u in ("ana", "bo", "cy")], [True, False, False])
        flags.define("b", on=True, deny=["bo"])
        eq([flags.is_on("b", u) for u in ("ana", "bo")], [True, False])

    def test_bad_percent():
        """The percentage must be from 0 to 100"""
        raises(ValueError, Flags().define, "a", percent=101)
        raises(ValueError, Flags().define, "a", percent=-1)
    ''',
    starter={
        "flags.py": '''
            class Flags:
                def __init__(self):
                    self.flags = {}

                def define(self, name, on=False):
                    self.flags[name] = on

                def is_on(self, name, user):
                    return self.flags.get(name, False)
        ''',
    },
)

exercise(
    "invoice-tax", "Tax for more than one country", "Extending code", "Medium", 35, "Startup", ["Money", "Rules"],
    """
    Invoices have a flat 20% tax. The company is expanding, so `invoice(lines, country)` needs real rules, in `tax.py`:

    | Country | Standard | Reduced | Rounding |
    |---|---|---|---|
    | GB | 20% | books 0% | tax rounded per line |
    | NO | 25% | food 15% | tax rounded once per rate, on the sum of its lines |
    | US | 0% | none | none |

    Each line has `kind`, `price` (cents) and `quantity`. Round halves up: 2.5 becomes 3. An unknown country raises `ValueError`.

    Return `{"net": ..., "tax": {rate: cents}, "total": ...}`. `tax` lists each rate above zero that was used. Another country
    should only need a new entry in a table.
    """,
    {
        "tax.py": '''
            RULES = {
                "GB": {"standard": 20, "reduced": {"book": 0}, "per_line": True},
                "NO": {"standard": 25, "reduced": {"food": 15}, "per_line": False},
                "US": {"standard": 0, "reduced": {}, "per_line": False},
            }


            def percent(amount, rate):
                """`rate`% of `amount`, with halves rounded up."""
                return (amount * rate + 50) // 100


            def tax_by_rate(lines, country):
                if country not in RULES:
                    raise ValueError(f"no tax rules for {country}")
                rules = RULES[country]
                amounts = {}
                for line in lines:
                    rate = rules["reduced"].get(line["kind"], rules["standard"])
                    if rate:
                        amounts.setdefault(rate, []).append(line["price"] * line["quantity"])
                if rules["per_line"]:
                    return {rate: sum(percent(a, rate) for a in found) for rate, found in amounts.items()}
                return {rate: percent(sum(found), rate) for rate, found in amounts.items()}
        ''',
        "invoice.py": '''
            from tax import tax_by_rate


            def invoice(lines, country):
                net = sum(line["price"] * line["quantity"] for line in lines)
                tax = tax_by_rate(lines, country)
                return {"net": net, "tax": tax, "total": net + sum(tax.values())}
        ''',
    },
    '''
    from invoice import invoice

    def line(kind, price, quantity=1):
        return {"kind": kind, "price": price, "quantity": quantity}

    def test_norway():
        """Norway has two rates"""
        eq(invoice([line("food", 1000), line("toy", 2000)], "NO"), {"net": 3000, "tax": {15: 150, 25: 500}, "total": 3650})

    def test_britain():
        """Books have no tax in Britain"""
        eq(invoice([line("book", 1000), line("toy", 500, 2)], "GB"), {"net": 2000, "tax": {20: 200}, "total": 2200})
    ''',
    '''
    from invoice import invoice

    def line(kind, price, quantity=1):
        return {"kind": kind, "price": price, "quantity": quantity}

    def test_rounding_per_line():
        """Britain rounds every line"""
        eq(invoice([line("toy", 3), line("toy", 3), line("toy", 3)], "GB")["tax"], {20: 3})

    def test_rounding_per_rate():
        """Norway rounds once per rate"""
        eq(invoice([line("toy", 1), line("toy", 1), line("toy", 1)], "NO")["tax"], {25: 1})

    def test_halves_go_up():
        """Halves round up, not to the nearest even number"""
        eq(invoice([line("toy", 10)], "NO")["tax"], {25: 3})
        eq(invoice([line("toy", 18)], "NO")["tax"], {25: 5})

    def test_big_amounts():
        """Large invoices are exact"""
        eq(invoice([line("toy", 10**17 + 4)], "NO")["tax"], {25: 25 * 10**15 + 1})

    def test_no_tax():
        """The US has no tax here"""
        eq(invoice([line("toy", 999)], "US"), {"net": 999, "tax": {}, "total": 999})

    def test_unknown_country():
        """An unknown country is refused, even for an empty invoice"""
        raises(ValueError, invoice, [], "XX")
    ''',
    starter={
        "tax.py": '''
            def tax(net):
                return round(net * 0.2)
        ''',
        "invoice.py": '''
            from tax import tax


            def invoice(lines):
                net = sum(line["price"] * line["quantity"] for line in lines)
                return {"net": net, "tax": tax(net), "total": net + tax(net)}
        ''',
    },
)

exercise(
    "spreadsheet-formulas", "Formulas for a spreadsheet", "Extending code", "Hard", 60, "Big tech", ["Graphs", "Parsing", "Caching"],
    """
    `Sheet` stores numbers. Add formulas:

    - `set("C1", "=A1+B2-3")`: cell names and whole numbers joined by `+` and `-`. A formula never starts with a sign.
    - `get` returns the current value. An empty cell counts as 0.
    - Changing a cell changes everything that depends on it.
    - A formula that would create a loop raises `ValueError` and changes nothing.
    - A cell can be used by thousands of others, and shared cells mustn't be worked out again and again: `get` must be quick
      even in a long chain where every cell uses the one before it twice.
    """,
    {
        "formula.py": '''
            import re

            TERM = re.compile(r"([+-]?)([A-Z]+[0-9]+|[0-9]+)")


            def parse(formula):
                """[(sign, cell name or number)] for a formula such as "=A1+B2-3"."""
                body = formula[1:].replace(" ", "")
                terms, end = [], 0
                while end < len(body):
                    match = TERM.match(body, end)
                    if not match or bool(match[1]) != bool(terms):
                        raise ValueError(f"can't read {formula}")
                    name = match[2]
                    terms.append((-1 if match[1] == "-" else 1, int(name) if name.isdigit() else name))
                    end = match.end()
                if not terms:
                    raise ValueError("empty formula")
                return terms
        ''',
        "sheet.py": '''
            from formula import parse


            class Sheet:
                def __init__(self):
                    self.cells = {}  # name -> list of (sign, cell name or number)
                    self.values = {}  # worked out values; emptied on every change

                def set(self, name, content):
                    terms = parse(content) if isinstance(content, str) else [(1, content)]
                    if self._reaches(terms, name):
                        raise ValueError(f"{name} would depend on itself")
                    self.cells[name] = terms
                    self.values.clear()

                def get(self, name):
                    waiting = [name]
                    while waiting:  # a loop instead of recursion, because chains can be long
                        cell = waiting[-1]
                        needs = [other for other in self._uses(cell) if other not in self.values]
                        if needs:
                            waiting += needs
                            continue
                        waiting.pop()
                        self.values[cell] = sum(
                            sign * (self.values[t] if isinstance(t, str) else t) for sign, t in self.cells.get(cell, [])
                        )
                    return self.values[name]

                def _uses(self, name):
                    return [t for _, t in self.cells.get(name, []) if isinstance(t, str)]

                def _reaches(self, terms, target):
                    waiting, seen = [t for _, t in terms if isinstance(t, str)], set()
                    while waiting:
                        cell = waiting.pop()
                        if cell == target:
                            return True
                        if cell not in seen:
                            seen.add(cell)
                            waiting += self._uses(cell)
                    return False
        ''',
    },
    '''
    from sheet import Sheet

    def test_numbers():
        """Numbers still work, and empty cells are 0"""
        sheet = Sheet()
        sheet.set("A1", 5)
        eq([sheet.get("A1"), sheet.get("Z9")], [5, 0])

    def test_formula():
        """A formula adds and subtracts cells and numbers"""
        sheet = Sheet()
        sheet.set("A1", 5); sheet.set("B2", 10); sheet.set("C1", "=A1+B2-3")
        eq(sheet.get("C1"), 12)
    ''',
    '''
    from sheet import Sheet

    def test_updates():
        """A change reaches everything that depends on it"""
        sheet = Sheet()
        sheet.set("B1", "=A1+1"); sheet.set("C1", "=B1+B1")
        eq(sheet.get("C1"), 2)
        sheet.set("A1", 9)
        eq(sheet.get("C1"), 20)
        sheet.set("B1", 1)
        eq(sheet.get("C1"), 2)

    def test_loops():
        """A loop is refused and nothing changes"""
        sheet = Sheet()
        sheet.set("A1", 1); sheet.set("B1", "=A1"); sheet.set("C1", "=B1")
        raises(ValueError, sheet.set, "A1", "=C1+1")
        raises(ValueError, sheet.set, "D1", "=D1")
        eq([sheet.get("A1"), sheet.get("C1"), sheet.get("D1")], [1, 1, 0])

    def test_shared_is_not_a_loop():
        """Using the same cell in two ways is fine"""
        sheet = Sheet()
        sheet.set("A1", 2); sheet.set("B1", "=A1"); sheet.set("C1", "=A1"); sheet.set("D1", "=B1+C1-A1")
        eq(sheet.get("D1"), 2)

    def test_doubling_chain():
        """A chain that doubles 60 times is quick"""
        sheet = Sheet()
        sheet.set("A1", 1)
        for i in range(2, 62):
            sheet.set(f"A{i}", f"=A{i-1}+A{i-1}")
        eq(sheet.get("A61"), 2**60)

    def test_long_chain():
        """A chain of 3000 cells works"""
        sheet = Sheet()
        for i in range(3000, 1, -1):
            sheet.set(f"A{i}", f"=A{i-1}+1")
        sheet.set("A1", 1)
        eq(sheet.get("A3000"), 3000)

    def test_bad_formulas():
        """Formulas that can't be read are refused"""
        sheet = Sheet()
        for text in ("=", "=A1+", "=A1 B1", "=-A1", "=a1", "=A1*2"):
            raises(ValueError, sheet.set, "C1", text)
    ''',
    starter={
        "formula.py": '''
            def parse(formula):
                """[(sign, cell name or number)] for a formula such as "=A1+B2-3"."""
                raise NotImplementedError
        ''',
        "sheet.py": '''
            class Sheet:
                def __init__(self):
                    self.cells = {}

                def set(self, name, content):
                    """`content` is a whole number, or a formula that starts with "="."""
                    self.cells[name] = content

                def get(self, name):
                    return self.cells.get(name, 0)
        ''',
    },
)

exercise(
    "job-queue", "Priorities, delays and retries for a job queue", "Extending code", "Hard", 60, "Startup", ["Queues", "Heaps", "Reliability"],
    """
    The job queue is first in, first out. Extend it:

    1. `add(job, priority=0, delay=0)`: higher priority runs first, then the order the jobs were added in. A delayed job can't be
       taken until `delay` seconds have passed.
    2. `take()` returns a job that's ready, or `None`. The worker then has `timeout` seconds to call `finish(job)`. If it doesn't,
       the job becomes ready again, because the worker probably crashed.
    3. `fail(job)` puts the job back, ready after 1, then 2, then 4… seconds.
    4. After `max_tries` takes without a `finish`, the job goes to `queue.dead` instead of back in the queue.

    A returned job keeps its priority and its original place in the order. Times come from `clock()`. Job names are unique.
    `finish` and `fail` return `False` if the job isn't being worked on.
    """,
    {
        "job_queue.py": '''
            import heapq
            from dataclasses import dataclass


            @dataclass
            class Entry:
                job: str
                priority: int
                number: int
                tries: int = 0


            class JobQueue:
                def __init__(self, clock, timeout=30, max_tries=3):
                    self.clock = clock
                    self.timeout = timeout
                    self.max_tries = max_tries
                    self.added = 0
                    self.ready = []  # (-priority, number, entry)
                    self.waiting = []  # (time it's ready, number, entry)
                    self.running = {}  # job -> (entry, deadline)
                    self.dead = []

                def add(self, job, priority=0, delay=0):
                    self.added += 1
                    self._put(Entry(job, priority, self.added), delay)

                def take(self):
                    now = self.clock()
                    for job, (_, deadline) in list(self.running.items()):
                        if deadline <= now:
                            self._return(job, 0)
                    while self.waiting and self.waiting[0][0] <= now:
                        _, number, entry = heapq.heappop(self.waiting)
                        heapq.heappush(self.ready, (-entry.priority, number, entry))
                    if not self.ready:
                        return None
                    entry = heapq.heappop(self.ready)[2]
                    entry.tries += 1
                    self.running[entry.job] = (entry, now + self.timeout)
                    return entry.job

                def finish(self, job):
                    return self.running.pop(job, None) is not None

                def fail(self, job):
                    if job not in self.running:
                        return False
                    self._return(job, 2 ** (self.running[job][0].tries - 1))
                    return True

                def _return(self, job, delay):
                    entry, _ = self.running.pop(job)
                    if entry.tries >= self.max_tries:
                        self.dead.append(job)
                    else:
                        self._put(entry, delay)

                def _put(self, entry, delay):
                    heapq.heappush(self.waiting, (self.clock() + delay, entry.number, entry))
        ''',
    },
    '''
    from job_queue import JobQueue

    def test_first_in_first_out():
        """Jobs still run in the order they were added"""
        queue = JobQueue(lambda: 0)
        queue.add("a"); queue.add("b")
        eq([queue.take(), queue.take(), queue.take()], ["a", "b", None])

    def test_priority():
        """A higher priority goes first"""
        queue = JobQueue(lambda: 0)
        queue.add("low"); queue.add("high", priority=5); queue.add("high2", priority=5)
        eq([queue.take(), queue.take(), queue.take()], ["high", "high2", "low"])
    ''',
    '''
    from job_queue import JobQueue

    class Clock:
        now = 0
        def __call__(self):
            return self.now

    def test_delay():
        """A delayed job waits, even with a high priority"""
        clock = Clock()
        queue = JobQueue(clock)
        queue.add("later", priority=9, delay=10); queue.add("now")
        eq([queue.take(), queue.take()], ["now", None])
        clock.now = 10
        eq(queue.take(), "later")

    def test_crashed_worker():
        """A job that isn't finished in time is taken again"""
        clock = Clock()
        queue = JobQueue(clock, timeout=30)
        queue.add("a"); queue.add("b")
        eq(queue.take(), "a")
        clock.now = 30
        eq([queue.take(), queue.take()], ["a", "b"])

    def test_finish():
        """A finished job doesn't come back"""
        clock = Clock()
        queue = JobQueue(clock)
        queue.add("a"); queue.take()
        eq([queue.finish("a"), queue.finish("a"), queue.fail("a")], [True, False, False])
        clock.now = 1000
        eq(queue.take(), None)

    def test_waits_double():
        """Failed jobs wait 1, 2, then 4 seconds"""
        clock = Clock()
        queue = JobQueue(clock, max_tries=4)
        queue.add("a")
        for wait in (1, 2, 4):
            eq(queue.take(), "a")
            eq(queue.fail("a"), True)
            clock.now += wait - 0.5
            eq(queue.take(), None)
            clock.now += 0.5

    def test_dead():
        """After max_tries a job is set aside, whether it failed or timed out"""
        clock = Clock()
        queue = JobQueue(clock, timeout=5, max_tries=2)
        queue.add("a")
        queue.take(); queue.fail("a")
        clock.now = 1
        eq(queue.take(), "a")
        clock.now = 6
        eq([queue.take(), queue.dead], [None, ["a"]])

    def test_place_in_line():
        """A returned job keeps its place"""
        clock = Clock()
        queue = JobQueue(clock)
        queue.add("a"); queue.add("b")
        queue.take(); queue.fail("a")
        clock.now = 1
        eq([queue.take(), queue.take()], ["a", "b"])
    ''',
    starter={
        "job_queue.py": '''
            from collections import deque


            class JobQueue:
                def __init__(self, clock, timeout=30, max_tries=3):
                    self.clock = clock
                    self.timeout = timeout
                    self.max_tries = max_tries
                    self.jobs = deque()
                    self.dead = []

                def add(self, job):
                    self.jobs.append(job)

                def take(self):
                    return self.jobs.popleft() if self.jobs else None

                def finish(self, job):
                    raise NotImplementedError

                def fail(self, job):
                    raise NotImplementedError
        ''',
    },
)
