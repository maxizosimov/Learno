"""Find-the-bug exercises: working code with one or two realistic bugs put in."""

from .core import exercise

exercise(
    "cart-totals", "Checkout totals are wrong", "Debugging", "Easy", 15, "Startup", ["Money", "Boundaries"],
    """
    Support has two complaints about the checkout:

    - "I bought three mugs and was charged for one."
    - "The site says free shipping from $50. My order was exactly $50 and I paid shipping."

    All prices are in cents. Find and fix the problems.
    """,
    {
        "pricing.py": '''
            FREE_SHIPPING_FROM = 5000
            SHIPPING = 599


            def line_total(item):
                return item["price"] * item["quantity"]


            def shipping(subtotal):
                """Shipping is free from FREE_SHIPPING_FROM, and for an empty cart."""
                if subtotal == 0 or subtotal >= FREE_SHIPPING_FROM:
                    return 0
                return SHIPPING
        ''',
        "cart.py": '''
            from pricing import line_total, shipping


            class Cart:
                def __init__(self):
                    self.items = {}

                def add(self, sku, price, quantity=1):
                    if sku in self.items:
                        self.items[sku]["quantity"] += quantity
                    else:
                        self.items[sku] = {"price": price, "quantity": quantity}

                def subtotal(self):
                    return sum(line_total(item) for item in self.items.values())

                def total(self):
                    subtotal = self.subtotal()
                    return subtotal + shipping(subtotal)
        ''',
    },
    '''
    from cart import Cart

    def test_quantity():
        """Three mugs cost three times as much"""
        cart = Cart()
        cart.add("mug", 1200, 3)
        eq(cart.subtotal(), 3600)

    def test_shipping_added():
        """Small orders pay shipping"""
        cart = Cart()
        cart.add("pen", 300)
        eq(cart.total(), 899)
    ''',
    '''
    from cart import Cart

    def test_exactly_free():
        """An order of exactly $50 ships free"""
        cart = Cart()
        cart.add("lamp", 5000)
        eq(cart.total(), 5000)

    def test_added_twice():
        """Adding the same product twice adds up"""
        cart = Cart()
        cart.add("mug", 1200)
        cart.add("mug", 1200, 2)
        eq(cart.subtotal(), 3600)

    def test_empty():
        """An empty cart costs nothing"""
        eq(Cart().total(), 0)
    ''',
    bugs=[
        ("pricing.py", 'return item["price"] * item["quantity"]', 'return item["price"]'),
        ("pricing.py", "subtotal >= FREE_SHIPPING_FROM", "subtotal > FREE_SHIPPING_FROM"),
    ],
)

exercise(
    "access-log-report", "The error report misses errors", "Debugging", "Easy", 15, "Big tech", ["Parsing", "Strings"],
    """
    `report.py` summarises web server logs. A log line looks like this:

    ```
    10.0.0.7 GET /search?q=red+shoes 200 35ms
    ```

    The on-call engineer says the report shows zero errors during an outage, and that the slowest request is never the
    one they'd expect. Find out why.
    """,
    {
        "parser.py": '''
            def parse_line(line):
                """One log line as a dict, or None if the line isn't complete."""
                parts = line.split()
                if len(parts) != 5:
                    return None
                ip, method, path, status, duration = parts
                return {
                    "ip": ip,
                    "method": method,
                    "path": path,
                    "status": int(status),
                    "ms": int(duration.removesuffix("ms")),
                }
        ''',
        "report.py": '''
            from parser import parse_line


            def read(text):
                entries = [parse_line(line) for line in text.splitlines()]
                return [entry for entry in entries if entry]


            def summary(text):
                entries = read(text)
                errors = [e for e in entries if e["status"] >= 500]
                slowest = max(entries, key=lambda e: e["ms"], default=None)
                return {
                    "requests": len(entries),
                    "errors": len(errors),
                    "slowest": slowest and slowest["path"],
                }
        ''',
    },
    '''
    from report import summary

    LOG = """10.0.0.7 GET /search 200 35ms
    10.0.0.8 GET /home 500 7ms
    10.0.0.9 POST /pay 503 120ms"""

    def test_errors():
        """Status 500 and above count as errors"""
        eq(summary(LOG)["errors"], 2)

    def test_requests():
        """Every complete line is a request"""
        eq(summary(LOG)["requests"], 3)
    ''',
    '''
    from report import summary

    def test_slowest():
        """120 ms is slower than 35 ms and 7 ms"""
        eq(summary("a GET /x 200 35ms\\nb GET /y 200 7ms\\nc GET /z 200 120ms")["slowest"], "/z")

    def test_client_errors():
        """A 404 isn't a server error"""
        eq(summary("a GET /x 404 35ms")["errors"], 0)

    def test_broken_lines():
        """Half-written lines are ignored"""
        eq(summary("a GET /x 200 5ms\\na GET /x"), {"requests": 1, "errors": 0, "slowest": "/x"})

    def test_empty():
        """An empty log has no slowest request"""
        eq(summary(""), {"requests": 0, "errors": 0, "slowest": None})
    ''',
    bugs=[
        ("report.py", 'e["status"] >= 500', 'e["status"] == 500'),
        ("parser.py", 'int(duration.removesuffix("ms"))', 'duration.removesuffix("ms")'),
    ],
)

exercise(
    "pagination", "The last page is missing", "Debugging", "Easy", 15, "Startup", ["Boundaries", "APIs"],
    """
    The product list API returns results in pages, starting at page 1. Customers say some products can only be found
    by searching: they never show up when you click through all the pages.

    Fix `paginate`. An empty list still has one (empty) page.
    """,
    {
        "pagination.py": '''
            def page_count(total, size):
                return max(1, (total + size - 1) // size)


            def paginate(items, page, size):
                if size < 1:
                    raise ValueError("size must be at least 1")
                pages = page_count(len(items), size)
                if not 1 <= page <= pages:
                    raise ValueError(f"page must be between 1 and {pages}")
                start = (page - 1) * size
                return {
                    "items": items[start : start + size],
                    "page": page,
                    "pages": pages,
                    "has_next": page < pages,
                }
        ''',
    },
    '''
    from pagination import paginate

    def test_first_page():
        """The first page has the first items"""
        eq(paginate(list("abcde"), 1, 2)["items"], ["a", "b"])

    def test_page_count():
        """Five items in pages of two need three pages"""
        eq(paginate(list("abcde"), 1, 2)["pages"], 3)
    ''',
    '''
    from pagination import paginate

    def test_walk():
        """Clicking next until the end shows every item once"""
        for total in range(0, 12):
            for size in range(1, 5):
                seen, page = [], 1
                while True:
                    found = paginate(list(range(total)), page, size)
                    seen += found["items"]
                    if not found["has_next"]:
                        break
                    page += 1
                eq(seen, list(range(total)))

    def test_exact():
        """Four items in pages of two need exactly two pages"""
        eq(paginate(list("abcd"), 2, 2), {"items": ["c", "d"], "page": 2, "pages": 2, "has_next": False})

    def test_bounds():
        """Page 0 and pages past the end are refused"""
        raises(ValueError, paginate, [1], 0, 1)
        raises(ValueError, paginate, [1], 2, 1)
    ''',
    bugs=[
        ("pagination.py", "max(1, (total + size - 1) // size)", "max(1, total // size)"),
        ("pagination.py", '"has_next": page < pages', '"has_next": page < pages - 1'),
    ],
)

exercise(
    "team-roster", "New teams start with someone else's members", "Debugging", "Easy", 15, "Big tech", ["Python traps", "State"],
    """
    An admin made a brand new team and it already had members in it. They also say that sorting the roster on the
    team page changes the order everywhere else.

    Find both causes in `roster.py`.
    """,
    {
        "roster.py": '''
            class Team:
                def __init__(self, name, members=None):
                    self.name = name
                    self.members = list(members or [])

                def join(self, person):
                    if person not in self.members:
                        self.members.append(person)

                def leave(self, person):
                    if person in self.members:
                        self.members.remove(person)

                def alphabetical(self):
                    """Members in A to Z order. The joining order is kept in `members`."""
                    return sorted(self.members, key=str.lower)
        ''',
    },
    '''
    from roster import Team

    def test_new_team_is_empty():
        """A new team has nobody in it"""
        Team("web").join("Ana")
        eq(Team("data").members, [])

    def test_join_once():
        """Joining twice counts once"""
        team = Team("web")
        team.join("Ana")
        team.join("Ana")
        eq(team.members, ["Ana"])
    ''',
    '''
    from roster import Team

    def test_sorting_keeps_order():
        """Asking for A to Z doesn't change the joining order"""
        team = Team("web", ["Zoe", "ana", "Bo"])
        eq(team.alphabetical(), ["ana", "Bo", "Zoe"])
        eq(team.members, ["Zoe", "ana", "Bo"])

    def test_own_copy():
        """Changing a team doesn't change the list it was made from"""
        people = ["Ana"]
        Team("web", people).join("Bo")
        eq(people, ["Ana"])

    def test_leave():
        """Leaving a team you aren't in does nothing"""
        team = Team("web", ["Ana"])
        team.leave("Bo")
        eq(team.members, ["Ana"])
    ''',
    bugs=[
        ("roster.py", "members=None):\n        self.name = name\n        self.members = list(members or [])",
         "members=[]):\n        self.name = name\n        self.members = members"),
        ("roster.py", "return sorted(self.members, key=str.lower)", "self.members.sort(key=str.lower)\n        return self.members"),
    ],
)

exercise(
    "expiring-cache", "The cache serves old data", "Debugging", "Medium", 25, "Big tech", ["Caching", "Time"],
    """
    `TTLCache` keeps values for a limited time. The pricing team reports that a busy product page kept showing
    yesterday's price all day, while pages nobody visits update fine. Memory use also grows without end.

    An entry lives for `ttl` seconds after it was **written**. At exactly `ttl` seconds it's gone.
    """,
    {
        "cache.py": '''
            class TTLCache:
                def __init__(self, ttl, clock):
                    self.ttl = ttl
                    self.clock = clock
                    self.entries = {}  # key -> (value, time written)

                def set(self, key, value):
                    self.purge()
                    self.entries[key] = (value, self.clock())

                def get(self, key, default=None):
                    if key not in self.entries:
                        return default
                    value, written = self.entries[key]
                    if self.expired(written):
                        del self.entries[key]
                        return default
                    return value

                def expired(self, written):
                    return self.clock() - written >= self.ttl

                def purge(self):
                    for key in [k for k, (_, written) in self.entries.items() if self.expired(written)]:
                        del self.entries[key]
        ''',
        "prices.py": '''
            from cache import TTLCache


            class Prices:
                """Looks prices up through a cache, because `load` is slow."""

                def __init__(self, load, ttl, clock):
                    self.load = load
                    self.cache = TTLCache(ttl, clock)

                def price(self, sku):
                    missing = object()
                    found = self.cache.get(sku, missing)
                    if found is missing:
                        found = self.load(sku)
                        self.cache.set(sku, found)
                    return found
        ''',
    },
    '''
    from cache import TTLCache

    class Clock:
        now = 0
        def __call__(self):
            return self.now

    def test_expires():
        """A value is gone after its time is up"""
        clock = Clock()
        cache = TTLCache(10, clock)
        cache.set("a", 1)
        clock.now = 11
        eq(cache.get("a"), None)

    def test_busy_key_expires():
        """Reading a value often doesn't keep it alive"""
        clock = Clock()
        cache = TTLCache(10, clock)
        cache.set("a", 1)
        for clock.now in (4, 8, 12):
            found = cache.get("a")
        eq(found, None)
    ''',
    '''
    from cache import TTLCache
    from prices import Prices

    class Clock:
        now = 0
        def __call__(self):
            return self.now

    def test_exact_limit():
        """At exactly ttl seconds the value is gone"""
        clock = Clock()
        cache = TTLCache(10, clock)
        cache.set("a", 1)
        clock.now = 10
        eq(cache.get("a"), None)

    def test_memory():
        """Old entries nobody asks for are cleaned up"""
        clock = Clock()
        cache = TTLCache(10, clock)
        for i in range(100):
            clock.now = i
            cache.set(i, i)
        eq(len(cache.entries), 10)

    def test_free_products():
        """A price of 0 is cached like any other"""
        calls = []
        prices = Prices(lambda sku: calls.append(sku) or 0, 10, Clock())
        eq([prices.price("gift"), prices.price("gift")], [0, 0])
        eq(calls, ["gift"])
    ''',
    bugs=[
        ("cache.py", "            return default\n        return value\n", "            return default\n        self.entries[key] = (value, self.clock())\n        return value\n"),
        ("cache.py", "        self.purge()\n", ""),
    ],
)

exercise(
    "room-booking", "Two meetings, one room", "Debugging", "Medium", 25, "Startup", ["Intervals", "State"],
    """
    The booking tool has two problems:

    - It refuses a 10:00 to 11:00 meeting when another one ends at exactly 10:00.
    - Sometimes a long meeting is accepted on top of a short one.

    After someone cancels, the room should be free again straight away. Times are minutes since midnight.
    """,
    {
        "booking.py": '''
            class Room:
                def __init__(self, name):
                    self.name = name
                    self.bookings = {}
                    self.next_id = 1

                def is_free(self, start, end):
                    return all(end <= b_start or start >= b_end for b_start, b_end in self.bookings.values())

                def book(self, start, end):
                    """The booking's id, or None if the room is taken."""
                    if start >= end:
                        raise ValueError("a meeting must end after it starts")
                    if not self.is_free(start, end):
                        return None
                    booking_id = self.next_id
                    self.next_id += 1
                    self.bookings[booking_id] = (start, end)
                    return booking_id

                def cancel(self, booking_id):
                    return self.bookings.pop(booking_id, None) is not None
        ''',
        "office.py": '''
            class Office:
                def __init__(self, rooms):
                    self.rooms = rooms

                def book_any(self, start, end):
                    """Book the first free room: (room name, booking id), or None."""
                    for room in self.rooms:
                        booking_id = room.book(start, end)
                        if booking_id is not None:
                            return room.name, booking_id
                    return None
        ''',
    },
    '''
    from booking import Room

    def test_back_to_back():
        """A meeting can start when another ends"""
        room = Room("Oak")
        assert room.book(540, 600)
        assert room.book(600, 660), "10:00 to 11:00 was refused"

    def test_overlap():
        """Meetings can't overlap"""
        room = Room("Oak")
        room.book(540, 600)
        eq(room.book(570, 630), None)
    ''',
    '''
    from booking import Room
    from office import Office

    def test_around():
        """A long meeting can't cover a short one"""
        room = Room("Oak")
        room.book(600, 615)
        eq(room.book(540, 720), None)
        eq(room.book(605, 610), None)

    def test_cancel_and_rebook():
        """Ids stay unique after a cancellation"""
        room = Room("Oak")
        first, second = room.book(0, 10), room.book(10, 20)
        assert room.cancel(first)
        third = room.book(0, 10)
        assert third not in (None, second), "a new booking replaced an existing one"
        eq(room.is_free(10, 20), False)
        eq(room.cancel(999), False)

    def test_any_room():
        """The next free room is used"""
        office = Office([Room("Oak"), Room("Elm")])
        eq([office.book_any(0, 10)[0], office.book_any(5, 15)[0], office.book_any(5, 15)], ["Oak", "Elm", None])
    ''',
    bugs=[
        ("booking.py", "all(end <= b_start or start >= b_end for", "all(not (b_start <= start <= b_end or b_start < end < b_end) for"),
        ("booking.py", "booking_id = self.next_id\n        self.next_id += 1", "booking_id = len(self.bookings) + 1"),
    ],
)

exercise(
    "api-rate-limiter", "The rate limiter blocks good customers", "Debugging", "Medium", 25, "Big tech", ["Rate limiting", "Queues"],
    """
    Each customer may make `limit` requests in any `window` seconds. Two tickets came in:

    - "I spread my requests out, well under the limit, and I still get blocked."
    - "I hit the limit once, my script kept retrying, and it never recovered."

    A request that is refused must not count against the customer. A request made exactly `window` seconds ago no longer counts.
    """,
    {
        "limiter.py": '''
            from collections import defaultdict, deque


            class RateLimiter:
                def __init__(self, limit, window):
                    self.limit = limit
                    self.window = window
                    self.requests = defaultdict(deque)

                def allow(self, customer, now):
                    recent = self.requests[customer]
                    while recent and recent[0] <= now - self.window:
                        recent.popleft()
                    if len(recent) >= self.limit:
                        return False
                    recent.append(now)
                    return True

                def wait_time(self, customer, now):
                    """Seconds until the next request would be allowed."""
                    recent = [t for t in self.requests[customer] if t > now - self.window]
                    if len(recent) < self.limit:
                        return 0
                    return recent[-self.limit] + self.window - now
        ''',
    },
    '''
    from limiter import RateLimiter

    def test_limit():
        """The third request in a window of two is refused"""
        limiter = RateLimiter(2, 60)
        eq([limiter.allow("a", t) for t in (0, 1, 2)], [True, True, False])

    def test_recovers():
        """Two requests in any 60 seconds are always fine"""
        limiter = RateLimiter(2, 60)
        eq([limiter.allow("a", t) for t in (0, 50, 61, 111)], [True, True, True, True])
    ''',
    '''
    from limiter import RateLimiter

    def test_refused_requests_are_free():
        """Retrying while blocked doesn't make the wait longer"""
        limiter = RateLimiter(1, 10)
        eq([limiter.allow("a", t) for t in range(0, 12)], [t in (0, 10) for t in range(0, 12)])

    def test_customers_are_separate():
        """One customer can't block another"""
        limiter = RateLimiter(1, 10)
        eq([limiter.allow("a", 0), limiter.allow("b", 0)], [True, True])

    def test_wait_time():
        """The wait time says when to come back"""
        limiter = RateLimiter(2, 10)
        limiter.allow("a", 0)
        limiter.allow("a", 4)
        eq(limiter.wait_time("a", 5), 5)
        eq(limiter.allow("a", 9), False)
        eq(limiter.allow("a", 10), True)
        eq(limiter.wait_time("new", 0), 0)
    ''',
    bugs=[
        ("limiter.py", "recent[0] <= now", "recent[-1] <= now"),
        ("limiter.py", "        if len(recent) >= self.limit:\n            return False\n        recent.append(now)\n        return True",
         "        recent.append(now)\n        return len(recent) <= self.limit"),
    ],
)

exercise(
    "csv-import", "The import blames the wrong rows", "Debugging", "Medium", 25, "Startup", ["Parsing", "Error handling"],
    """
    Customers upload a CSV of contacts. Good rows are imported and bad rows are listed with their line number, as you'd
    see it in a text editor (the header is line 1).

    Reports: the line numbers are off when a file has blank lines, and names such as `"Smith, Ana"` are rejected.
    """,
    {
        "importer.py": '''
            from fields import split_row


            def import_contacts(text):
                lines = text.splitlines()
                if not lines:
                    return {"contacts": [], "errors": []}
                header = split_row(lines[0])
                contacts, errors = [], []
                for number, line in enumerate(lines[1:], start=2):
                    if not line.strip():
                        continue
                    row = split_row(line)
                    if len(row) != len(header):
                        errors.append((number, "wrong number of columns"))
                        continue
                    contact = dict(zip(header, row))
                    if "@" not in contact.get("email", ""):
                        errors.append((number, "bad email"))
                        continue
                    contacts.append(contact)
                return {"contacts": contacts, "errors": errors}
        ''',
        "fields.py": '''
            def split_row(line):
                """Split on commas, except inside double quotes. Two quotes in a row mean one quote."""
                fields, field, quoted = [], "", False
                i = 0
                while i < len(line):
                    char = line[i]
                    if char == '"':
                        if quoted and line[i + 1 : i + 2] == '"':
                            field += '"'
                            i += 1
                        else:
                            quoted = not quoted
                    elif char == "," and not quoted:
                        fields.append(field.strip())
                        field = ""
                    else:
                        field += char
                    i += 1
                fields.append(field.strip())
                return fields
        ''',
    },
    '''
    from importer import import_contacts

    def test_good_rows():
        """Good rows are imported"""
        eq(import_contacts("name,email\\nAna,ana@x.com")["contacts"], [{"name": "Ana", "email": "ana@x.com"}])

    def test_line_numbers():
        """Blank lines count when numbering lines"""
        eq(import_contacts("name,email\\n\\n\\nBo,nope")["errors"], [(4, "bad email")])
    ''',
    '''
    from importer import import_contacts

    def test_quotes():
        """A quoted field can contain commas"""
        eq(import_contacts('name,email\\n"Smith, Ana",ana@x.com')["contacts"], [{"name": "Smith, Ana", "email": "ana@x.com"}])

    def test_escaped_quotes():
        """Two quotes in a row are one quote"""
        eq(import_contacts('name,email\\n"Ana ""Ace"" Li",a@x.com')["contacts"][0]["name"], 'Ana "Ace" Li')

    def test_keeps_going():
        """A bad row doesn't stop the import"""
        found = import_contacts("name,email\\nAna\\nBo,b@x.com\\nCy,c")
        eq(found["errors"], [(2, "wrong number of columns"), (4, "bad email")])
        eq([c["name"] for c in found["contacts"]], ["Bo"])

    def test_empty_file():
        """An empty file imports nothing"""
        eq(import_contacts(""), {"contacts": [], "errors": []})
    ''',
    bugs=[
        ("importer.py", "    lines = text.splitlines()\n", "    lines = [line for line in text.splitlines() if line.strip()]\n"),
        ("fields.py", 'elif char == "," and not quoted:', 'elif char == ",":'),
    ],
)

exercise(
    "warehouse-cleanup", "Sold-out items won't go away", "Debugging", "Medium", 20, "Big tech", ["Python traps", "Aliasing"],
    """
    A nightly job removes sold-out products from each warehouse. The next morning some are still there, and now and then
    an undo restores the wrong stock.

    `snapshot()` must return a copy that later changes can't touch. Each shelf is a list of `[sku, count]`.
    """,
    {
        "warehouse.py": '''
            import copy


            class Warehouse:
                def __init__(self, shelves):
                    self.shelves = shelves  # shelf name -> list of [sku, count]

                def snapshot(self):
                    return copy.deepcopy(self.shelves)

                def restore(self, snapshot):
                    self.shelves = copy.deepcopy(snapshot)

                def sell(self, sku, count):
                    """Take `count` items, from several shelves if needed. False if there aren't enough."""
                    if self.stock(sku) < count:
                        return False
                    for items in self.shelves.values():
                        for item in items:
                            if item[0] == sku:
                                taken = min(count, item[1])
                                item[1] -= taken
                                count -= taken
                    return True

                def stock(self, sku):
                    return sum(n for items in self.shelves.values() for name, n in items if name == sku)

                def remove_sold_out(self):
                    for name, items in self.shelves.items():
                        self.shelves[name] = [item for item in items if item[1] > 0]
        ''',
    },
    '''
    from warehouse import Warehouse

    def test_cleanup():
        """Every sold-out item is removed"""
        w = Warehouse({"A": [["pen", 0], ["cup", 0], ["hat", 2]]})
        w.remove_sold_out()
        eq(w.shelves, {"A": [["hat", 2]]})

    def test_sell():
        """Selling can use more than one shelf"""
        w = Warehouse({"A": [["pen", 2]], "B": [["pen", 5]]})
        eq(w.sell("pen", 4), True)
        eq(w.shelves, {"A": [["pen", 0]], "B": [["pen", 3]]})
    ''',
    '''
    from warehouse import Warehouse

    def test_undo():
        """Restoring a snapshot brings back the old stock"""
        w = Warehouse({"A": [["pen", 5]]})
        before = w.snapshot()
        w.sell("pen", 3)
        w.restore(before)
        eq(w.stock("pen"), 5)

    def test_undo_twice():
        """A snapshot can be restored more than once"""
        w = Warehouse({"A": [["pen", 5]]})
        before = w.snapshot()
        for _ in range(2):
            w.restore(before)
            w.sell("pen", 3)
        w.restore(before)
        eq(w.stock("pen"), 5)

    def test_not_enough():
        """A sale that can't be filled changes nothing"""
        w = Warehouse({"A": [["pen", 2]], "B": [["pen", 1]]})
        eq(w.sell("pen", 4), False)
        eq(w.stock("pen"), 3)
    ''',
    bugs=[
        ("warehouse.py", "            self.shelves[name] = [item for item in items if item[1] > 0]",
         "            for item in items:\n                if item[1] <= 0:\n                    items.remove(item)"),
        ("warehouse.py", "return copy.deepcopy(self.shelves)", "return {name: list(items) for name, items in self.shelves.items()}"),
    ],
)

exercise(
    "retrying-client", "Retries that make things worse", "Debugging", "Medium", 25, "Big tech", ["Networking", "Error handling"],
    """
    `call_with_retries` retries a request when the other service is briefly unavailable. After an incident, the review found:

    - A payment refused as invalid was sent four times.
    - With `attempts=3`, services saw a fourth request.
    - Callers got `None` where they should have seen the error.

    The waits between tries should be 1, 2, 4… seconds, never more than `max_wait`, with no wait after the last try.
    """,
    {
        "errors.py": '''
            class ServiceError(Exception):
                """Anything the other service can answer with."""


            class Unavailable(ServiceError):
                """Try again later."""


            class Rejected(ServiceError):
                """The request itself is wrong. Trying again won't help."""
        ''',
        "client.py": '''
            from errors import Unavailable


            def call_with_retries(request, sleep, attempts=3, max_wait=30):
                wait = 1
                for attempt in range(1, attempts + 1):
                    try:
                        return request()
                    except Unavailable:
                        if attempt == attempts:
                            raise
                        sleep(min(wait, max_wait))
                        wait *= 2
        ''',
    },
    '''
    from client import call_with_retries
    from errors import Rejected, Unavailable

    class Service:
        def __init__(self, *answers):
            self.answers = list(answers)
            self.calls = 0
        def __call__(self):
            self.calls += 1
            answer = self.answers.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return answer

    def test_recovers():
        """A short outage is retried"""
        service, waits = Service(Unavailable(), Unavailable(), "ok"), []
        eq(call_with_retries(service, waits.append), "ok")
        eq(waits, [1, 2])

    def test_gives_up():
        """After the last try the caller sees the error"""
        service = Service(*[Unavailable() for _ in range(9)])
        raises(Unavailable, call_with_retries, service, lambda s: None)
    ''',
    '''
    from client import call_with_retries
    from errors import Rejected, Unavailable

    def failing(error, calls):
        def request():
            calls.append(1)
            raise error
        return request

    def test_rejected_once():
        """A rejected request is never sent again"""
        calls = []
        raises(Rejected, call_with_retries, failing(Rejected(), calls), lambda s: None)
        eq(len(calls), 1)

    def test_attempt_count():
        """attempts=3 means three requests and two waits"""
        calls, waits = [], []
        raises(Unavailable, call_with_retries, failing(Unavailable(), calls), waits.append, attempts=3)
        eq((len(calls), waits), (3, [1, 2]))

    def test_longest_wait():
        """Waits stop growing at max_wait"""
        waits = []
        raises(Unavailable, call_with_retries, failing(Unavailable(), []), waits.append, attempts=6, max_wait=5)
        eq(waits, [1, 2, 4, 5, 5])

    def test_falsy_answers():
        """An empty answer is still an answer"""
        eq(call_with_retries(lambda: 0, lambda s: None), 0)
    ''',
    bugs=[
        ("client.py", "from errors import Unavailable", "from errors import ServiceError as Unavailable"),
        ("client.py", "            if attempt == attempts:\n                raise\n", ""),
        ("client.py", "range(1, attempts + 1)", "range(0, attempts + 1)"),
    ],
)

exercise(
    "write-back-cache", "Edits vanish under load", "Debugging", "Hard", 40, "Big tech", ["Caching", "Ordering"],
    """
    `DocumentCache` keeps the most recently **used** documents in memory and writes edits to storage later. When it's
    full, the least recently used document is dropped, and must be written to storage first if it has unsaved edits.

    Under load, users lose edits, and the cache drops documents people are working on. A document that hasn't changed
    shouldn't be written again.
    """,
    {
        "storage.py": '''
            class Storage:
                """Stands in for the database and counts what it's asked to do."""

                def __init__(self, documents=None):
                    self.documents = dict(documents or {})
                    self.writes = []

                def read(self, key):
                    return self.documents[key]

                def write(self, key, text):
                    self.documents[key] = text
                    self.writes.append(key)
        ''',
        "document_cache.py": '''
            from collections import OrderedDict


            class DocumentCache:
                def __init__(self, storage, capacity):
                    self.storage = storage
                    self.capacity = capacity
                    self.entries = OrderedDict()  # least recently used first
                    self.unsaved = set()

                def read(self, key):
                    if key in self.entries:
                        self.entries.move_to_end(key)
                        return self.entries[key]
                    text = self.storage.read(key)
                    self._keep(key, text)
                    return text

                def edit(self, key, text):
                    self._keep(key, text)
                    self.unsaved.add(key)

                def flush(self):
                    """Write every unsaved edit to storage."""
                    for key in sorted(self.unsaved):
                        self.storage.write(key, self.entries[key])
                    self.unsaved.clear()

                def _keep(self, key, text):
                    self.entries[key] = text
                    self.entries.move_to_end(key)
                    while len(self.entries) > self.capacity:
                        old, old_text = self.entries.popitem(last=False)
                        if old in self.unsaved:
                            self.storage.write(old, old_text)
                            self.unsaved.discard(old)
        ''',
    },
    '''
    from document_cache import DocumentCache
    from storage import Storage

    def test_edit_survives():
        """An edit is saved when its document is dropped"""
        storage = Storage()
        cache = DocumentCache(storage, 1)
        cache.edit("a", "new")
        cache.edit("b", "text")
        eq(cache.read("a"), "new")

    def test_flush():
        """flush writes unsaved edits once"""
        storage = Storage()
        cache = DocumentCache(storage, 5)
        cache.edit("a", "1")
        cache.flush()
        cache.flush()
        eq(storage.writes, ["a"])
    ''',
    '''
    from document_cache import DocumentCache
    from storage import Storage

    def test_reading_counts_as_use():
        """Reading a document keeps it in memory"""
        storage = Storage({"a": "A", "b": "B", "c": "C"})
        cache = DocumentCache(storage, 2)
        cache.read("a"); cache.read("b"); cache.read("a"); cache.read("c")
        eq(list(cache.entries), ["a", "c"])

    def test_editing_counts_as_use():
        """Editing a document again keeps it in memory"""
        cache = DocumentCache(Storage(), 2)
        cache.edit("a", "1"); cache.edit("b", "1"); cache.edit("a", "2"); cache.edit("c", "1")
        eq(list(cache.entries), ["a", "c"])

    def test_no_needless_writes():
        """Documents without edits aren't written"""
        storage = Storage({"a": "A", "b": "B"})
        cache = DocumentCache(storage, 1)
        cache.read("a"); cache.read("b"); cache.read("a")
        eq(storage.writes, [])

    def test_saved_once():
        """A dropped document isn't written again by flush"""
        storage = Storage()
        cache = DocumentCache(storage, 1)
        cache.edit("a", "1"); cache.edit("b", "1")
        cache.flush()
        eq(storage.writes, ["a", "b"])
        eq(storage.documents, {"a": "1", "b": "1"})
    ''',
    bugs=[
        ("document_cache.py", "                self.storage.write(old, old_text)\n", ""),
        ("document_cache.py", "        self.entries[key] = text\n        self.entries.move_to_end(key)\n", "        self.entries[key] = text\n"),
        ("document_cache.py", "        self.unsaved.clear()\n", "        self.unsaved = self.unsaved\n"),
    ],
)

exercise(
    "ledger", "Money goes missing", "Debugging", "Hard", 40, "Startup", ["Money", "Atomicity"],
    """
    The finance team's books don't balance. All amounts are whole cents. They found:

    - After some failed transfers, money left one account and never arrived.
    - Splitting $10.00 three ways pays out $9.99.

    A transfer either happens completely or not at all, and the history lists only transfers that happened. When a split
    isn't even, the first accounts get the extra cents.
    """,
    {
        "accounts.py": '''
            class InsufficientFunds(Exception):
                pass


            class Accounts:
                def __init__(self, balances):
                    self.balances = dict(balances)

                def check(self, name):
                    if name not in self.balances:
                        raise KeyError(name)

                def add(self, name, amount):
                    self.check(name)
                    if self.balances[name] + amount < 0:
                        raise InsufficientFunds(name)
                    self.balances[name] += amount

                def total(self):
                    return sum(self.balances.values())
        ''',
        "ledger.py": '''
            class Ledger:
                def __init__(self, accounts):
                    self.accounts = accounts
                    self.history = []

                def transfer(self, source, target, amount):
                    if amount <= 0:
                        raise ValueError("amount must be positive")
                    self.accounts.check(target)
                    self.accounts.add(source, -amount)
                    self.accounts.add(target, amount)
                    self.history.append((source, target, amount))

                def split(self, source, targets, amount):
                    """Pay `amount` out to `targets` as evenly as possible."""
                    if amount < len(targets) or not targets:
                        raise ValueError("every target must get at least one cent")
                    for target in targets:
                        self.accounts.check(target)
                    if self.accounts.balances[source] < amount:
                        self.accounts.add(source, -amount)  # raises InsufficientFunds
                    share, extra = divmod(amount, len(targets))
                    for i, target in enumerate(targets):
                        self.transfer(source, target, share + (1 if i < extra else 0))
        ''',
    },
    '''
    from accounts import Accounts, InsufficientFunds
    from ledger import Ledger

    def test_transfer():
        """A transfer moves money"""
        accounts = Accounts({"a": 100, "b": 0})
        Ledger(accounts).transfer("a", "b", 30)
        eq(accounts.balances, {"a": 70, "b": 30})

    def test_unknown_target():
        """A transfer to nobody leaves the money where it was"""
        accounts = Accounts({"a": 100})
        raises(KeyError, Ledger(accounts).transfer, "a", "ghost", 30)
        eq(accounts.balances, {"a": 100})
    ''',
    '''
    from accounts import Accounts, InsufficientFunds
    from ledger import Ledger

    def test_split_evenly():
        """Splitting $10.00 three ways pays out $10.00"""
        accounts = Accounts({"a": 1000, "x": 0, "y": 0, "z": 0})
        Ledger(accounts).split("a", ["x", "y", "z"], 1000)
        eq(accounts.balances, {"a": 0, "x": 334, "y": 333, "z": 333})

    def test_split_is_all_or_nothing():
        """A split that can't be paid in full pays nobody"""
        accounts = Accounts({"a": 100, "x": 0, "y": 0})
        ledger = Ledger(accounts)
        raises(InsufficientFunds, ledger.split, "a", ["x", "y"], 150)
        raises(KeyError, ledger.split, "a", ["x", "ghost"], 50)
        eq(accounts.balances, {"a": 100, "x": 0, "y": 0})
        eq(ledger.history, [])

    def test_history():
        """The history lists only what happened"""
        accounts = Accounts({"a": 10, "b": 0})
        ledger = Ledger(accounts)
        raises(InsufficientFunds, ledger.transfer, "a", "b", 11)
        raises(ValueError, ledger.transfer, "a", "b", 0)
        ledger.transfer("a", "b", 10)
        eq(ledger.history, [("a", "b", 10)])
    ''',
    bugs=[
        ("ledger.py", "        self.accounts.check(target)\n        self.accounts.add(source, -amount)\n", "        self.accounts.add(source, -amount)\n"),
        ("ledger.py", "share + (1 if i < extra else 0)", "share"),
        ("ledger.py", "        if self.accounts.balances[source] < amount:\n            self.accounts.add(source, -amount)  # raises InsufficientFunds\n", ""),
    ],
)

exercise(
    "build-order", "The build says there's a loop. There isn't.", "Debugging", "Hard", 35, "Big tech", ["Graphs", "Recursion"],
    """
    `build_order` lists tasks so that every task comes after the ones it needs. Since the shared `utils` package was
    added, it reports a dependency loop that nobody can find. Someone also saw a task built twice.

    Real loops must still be reported, with the tasks in the loop in order, for example `["a", "b", "a"]`.
    """,
    {
        "graph.py": '''
            class DependencyLoop(Exception):
                def __init__(self, path):
                    super().__init__(" needs ".join(path))
                    self.path = path


            def build_order(needs):
                """`needs` maps each task to the tasks it needs. Tasks are visited in A to Z order."""
                order, done, path = [], set(), []

                def visit(task):
                    if task in done:
                        return
                    if task in path:
                        raise DependencyLoop(path[path.index(task):] + [task])
                    path.append(task)
                    for other in sorted(needs.get(task, [])):
                        visit(other)
                    path.pop()
                    done.add(task)
                    order.append(task)

                for task in sorted(needs):
                    visit(task)
                return order
        ''',
        "builder.py": '''
            from graph import build_order


            def rebuild(needs, changed):
                """The tasks to rebuild, in order: the changed ones and everything that depends on them."""
                stale = set(changed)
                order = build_order(needs)
                for task in order:
                    if any(other in stale for other in needs.get(task, [])):
                        stale.add(task)
                return [task for task in order if task in stale]
        ''',
    },
    '''
    from graph import DependencyLoop, build_order

    def test_order():
        """A task comes after what it needs"""
        eq(build_order({"app": ["lib"], "lib": []}), ["lib", "app"])

    def test_shared():
        """Two tasks can need the same one"""
        eq(build_order({"app": ["api", "web"], "api": ["utils"], "web": ["utils"]}), ["utils", "api", "web", "app"])
    ''',
    '''
    from builder import rebuild
    from graph import DependencyLoop, build_order

    def test_loop():
        """A real loop is reported"""
        eq(raises(DependencyLoop, build_order, {"a": ["b"], "b": ["a"]}).path, ["a", "b", "a"])

    def test_loop_path():
        """The report leaves out tasks that only lead to the loop"""
        eq(raises(DependencyLoop, build_order, {"a": ["b"], "b": ["c"], "c": ["b"]}).path, ["b", "c", "b"])

    def test_loop_only():
        """The report leaves out finished tasks along the way"""
        eq(raises(DependencyLoop, build_order, {"a": ["b", "c"], "b": [], "c": ["a"]}).path, ["a", "c", "a"])

    def test_self():
        """A task that needs itself is a loop"""
        eq(raises(DependencyLoop, build_order, {"a": ["a"]}).path, ["a", "a"])

    def test_once():
        """Every task is built once"""
        needs = {"a": ["b", "c", "d"], "b": ["d"], "c": ["d"], "d": []}
        eq(build_order(needs), ["d", "b", "c", "a"])

    def test_rebuild():
        """A change reaches everything built on top of it"""
        needs = {"app": ["api"], "api": ["utils"], "docs": [], "utils": []}
        eq(rebuild(needs, ["utils"]), ["utils", "api", "app"])
        eq(rebuild(needs, ["docs"]), ["docs"])
    ''',
    bugs=[
        ("graph.py", "        path.pop()\n", ""),
        ("graph.py", "        if task in done:\n            return\n        if task in path:\n            raise DependencyLoop(path[path.index(task):] + [task])",
         "        if task in path:\n            raise DependencyLoop(path[path.index(task):] + [task])"),
        ("graph.py", "path[path.index(task):] + [task]", "path + [task]"),
    ],
)
exercise(
    "event-bus", "Some listeners never hear the news", "Debugging", "Hard", 35, "Startup", ["Callbacks", "Python traps"],
    """
    Parts of the app talk through an `EventBus`. A listener on `"order.*"` hears `"order.paid"` and `"order.sent"`, but not
    `"orders.paid"` or `"order"`.

    Bugs reported: when a one-time listener fires, the listener after it is skipped; one failing listener silences the
    rest; and every counter made by `make_counters` counts the same topic.
    """,
    {
        "bus.py": '''
            class EventBus:
                def __init__(self):
                    self.listeners = []  # (pattern, function)
                    self.errors = []

                def on(self, pattern, function):
                    entry = (pattern, function)
                    self.listeners.append(entry)
                    return lambda: entry in self.listeners and self.listeners.remove(entry)

                def once(self, pattern, function):
                    def wrapper(topic, data):
                        stop()
                        function(topic, data)

                    stop = self.on(pattern, wrapper)
                    return stop

                def emit(self, topic, data=None):
                    """Tell every matching listener. Errors are collected, not raised."""
                    for pattern, function in list(self.listeners):
                        if matches(pattern, topic):
                            try:
                                function(topic, data)
                            except Exception as exc:
                                self.errors.append(exc)


            def matches(pattern, topic):
                if pattern.endswith(".*"):
                    return topic.startswith(pattern[:-1])
                return pattern == topic
        ''',
        "counters.py": '''
            def make_counters(bus, topics):
                """Count events per topic: {topic: number of events so far}."""
                counts = {topic: 0 for topic in topics}

                def counter(name):
                    def count(topic, data):
                        counts[name] += 1

                    return count

                for name in topics:
                    bus.on(name, counter(name))
                return counts
        ''',
    },
    '''
    from bus import EventBus

    def test_everyone_hears():
        """Every listener hears an event"""
        bus, heard = EventBus(), []
        bus.on("a", lambda t, d: heard.append(1))
        bus.on("a", lambda t, d: heard.append(2))
        bus.emit("a")
        eq(heard, [1, 2])

    def test_once():
        """A one-time listener doesn't get in the way of the next one"""
        bus, heard = EventBus(), []
        bus.once("a", lambda t, d: heard.append("once"))
        bus.on("a", lambda t, d: heard.append("always"))
        bus.emit("a")
        bus.emit("a")
        eq(heard, ["once", "always", "always"])
    ''',
    '''
    from bus import EventBus
    from counters import make_counters

    def test_wildcards():
        """order.* hears order.paid but not orders.paid"""
        bus, heard = EventBus(), []
        bus.on("order.*", lambda t, d: heard.append(t))
        for topic in ("order.paid", "orders.paid", "order", "order.sent"):
            bus.emit(topic)
        eq(heard, ["order.paid", "order.sent"])

    def test_failure():
        """A failing listener doesn't silence the rest"""
        bus, heard = EventBus(), []
        bus.on("a", lambda t, d: 1 / 0)
        bus.on("a", lambda t, d: heard.append(d))
        bus.emit("a", 5)
        eq(heard, [5])
        eq([type(e) for e in bus.errors], [ZeroDivisionError])

    def test_counters():
        """Each counter counts its own topic"""
        bus = EventBus()
        counts = make_counters(bus, ["x", "y"])
        for topic in "xxy":
            bus.emit(topic)
        eq(counts, {"x": 2, "y": 1})

    def test_stop_twice():
        """Stopping a listener twice is harmless"""
        bus, heard = EventBus(), []
        stop = bus.on("a", lambda t, d: heard.append(1))
        stop()
        stop()
        bus.emit("a")
        eq(heard, [])
    ''',
    bugs=[
        ("bus.py", "in list(self.listeners):", "in self.listeners:"),
        ("bus.py", "topic.startswith(pattern[:-1])", "topic.startswith(pattern[:-2])"),
        ("bus.py", "            if matches(pattern, topic):\n                try:\n                    function(topic, data)\n                except Exception as exc:\n                    self.errors.append(exc)",
         "            try:\n                if matches(pattern, topic):\n                    function(topic, data)\n            except Exception as exc:\n                self.errors.append(exc)\n                break"),
        ("counters.py", "        bus.on(name, counter(name))", "        bus.on(name, lambda topic, data: counter(name)(topic, data))"),
    ],
)
