"""Python basics: one small idea per problem, in the order they should be done.

The order in this file is the order in the app. The last three of each topic are its checkpoint.
"""
from .core import basic, lesson

# ---------------- Numbers & Variables ----------------
T = "Numbers & Variables"
lesson(T, """
A **function** gets values in the brackets and gives one back with `return`. A **variable** is a name for a value.

```python
def price_with_tip(price):
    tip = price * 0.1
    return price + tip
```

- `return` hands the answer back. `print` only shows something on screen, which is useful for checking your work.
- `7 / 2` is `3.5`, `7 // 2` is `3` (rounded down), and `7 % 2` is `1` (what's left over).
- `2 ** 3` is `8`.
""")
basic("add_one", "Add One", T, "Return the number that comes right after `n`.", """
def add_one(n):
    return n + 1
""", [(4,), (0,)], [(-1,), (99,), (-10,)])
basic("rectangle_area", "Area of a Rectangle", T, "Return the area of a rectangle: its width times its height.", """
def area(width, height):
    return width * height
""", [(3, 4), (5, 1)], [(10, 10), (7, 0), (12, 9)])
basic("minutes_to_seconds", "Minutes to Seconds", T, "Return how many seconds there are in `minutes` minutes and `seconds` seconds together.", """
def to_seconds(minutes, seconds):
    return minutes * 60 + seconds
""", [(2, 5), (0, 40)], [(1, 0), (59, 59), (0, 0)])
basic("last_digit", "Last Digit", T, "Return the last digit of the positive number `n`. Think about what is left over when you divide by 10.", """
def last_digit(n):
    return n % 10
""", [(347,), (20,)], [(5,), (99991,), (1000,)])
basic("drop_last_digit", "Drop the Last Digit", T, "Return the positive number `n` without its last digit. A number with one digit becomes `0`.", """
def drop_last(n):
    return n // 10
""", [(347,), (20,)], [(5,), (99991,), (1000,)])
basic("full_boxes", "Full Boxes", T, "Each box holds `size` eggs. Return how many boxes you can fill **completely** with `eggs` eggs.", """
def full_boxes(eggs, size):
    return eggs // size
""", [(25, 6), (12, 12)], [(5, 6), (100, 10), (0, 6)])
basic("average_of_three", "Average of Three", T, "Return the average of three numbers: add them up and divide by 3.", """
def average(a, b, c):
    return (a + b + c) / 3
""", [(3, 4, 5), (1, 1, 2)], [(0, 0, 0), (10, 20, 40), (-3, 3, 6)], compare="approx")
basic("tens_digit", "Tens Digit", T, "Return the second digit from the right of `n`. For a number with one digit, that's `0`.", """
def tens(n):
    return n // 10 % 10
""", [(347,), (8,)], [(10,), (905,), (99991,)])
basic("swap_two", "Swap Two Values", T, "Return a list with the two values in the opposite order. A list is written with square brackets, like `[x, y]`.", """
def swap(a, b):
    return [b, a]
""", [(1, 2), (9, 9)], [(0, 5), (-1, 1), (100, 3)])
basic("boxes_needed", "Boxes Needed", T, "Each box holds `size` eggs. Return how many boxes you need for **all** the eggs, even if the last one isn't full.", """
def boxes_needed(eggs, size):
    return (eggs + size - 1) // size
""", [(25, 6), (12, 12)], [(1, 6), (0, 6), (101, 10), (13, 6)])
basic("hours_and_minutes", "Hours and Minutes", T, "Return `total` minutes as a list `[hours, minutes]`, where the minutes are below 60.", """
def split_time(total):
    return [total // 60, total % 60]
""", [(135,), (45,)], [(60,), (0,), (1439,)])
basic("two_digit_reverse", "Flip Two Digits", T, "`n` has exactly two digits. Return the number with its digits the other way round. `40` becomes `4`.", """
def flip(n):
    return n % 10 * 10 + n // 10
""", [(37,), (40,)], [(11,), (98,), (10,)])

# ---------------- If Statements ----------------
T = "If Statements"
lesson(T, """
An `if` runs its indented lines only when something is true. `elif` tries another test, and `else` catches the rest.

```python
def water(temperature):
    if temperature <= 0:
        return "ice"
    elif temperature < 100:
        return "liquid"
    else:
        return "steam"
```

- Compare with `==`, `!=`, `<`, `<=`, `>`, `>=`. One `=` stores a value, two compare.
- Combine tests with `and`, `or` and `not`.
- True and false are written `True` and `False` in Python.
""")
basic("is_even", "Is It Even?", T, "Return `True` if `n` is even, otherwise `False`. An even number leaves nothing over when you divide by 2.", """
def is_even(n):
    return n % 2 == 0
""", [(4,), (7,)], [(0,), (1,), (-2,), (-3,)])
basic("bigger_of_two", "Bigger of Two", T, "Return the bigger of two numbers. Write it with an `if`, without `max`.", """
def bigger(a, b):
    if a > b:
        return a
    return b
""", [(3, 8), (5, 2)], [(4, 4), (-1, -5), (0, 1)])
basic("positive_negative_zero", "Positive, Negative or Zero", T, 'Return `"positive"`, `"negative"` or `"zero"` for the number `n`.', """
def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    return "zero"
""", [(5,), (-2,), (0,)], [(1,), (-100,)])
basic("remove_the_minus", "Remove the Minus", T, "Return `n` without its minus sign, if it has one. Don't use `abs`.", """
def no_minus(n):
    if n < 0:
        return -n
    return n
""", [(-5,), (3,)], [(0,), (-1,), (1000,)])
basic("can_ride", "Tall Enough", T, "A ride is open to people who are at least 120 cm tall **or** come with an adult. Return whether this person may ride.", """
def can_ride(height, with_adult):
    return height >= 120 or with_adult
""", [(130, False), (110, True), (110, False)], [(120, False), (119, False), (150, True)])
basic("between", "In Between", T, "Return `True` if `n` lies between `low` and `high`, counting both ends.", """
def between(n, low, high):
    return low <= n <= high
""", [(5, 1, 10), (11, 1, 10)], [(1, 1, 10), (10, 1, 10), (0, 1, 10), (3, 3, 3)])
basic("ticket_price", "Ticket Price", T, "Children under 5 pay 0, children from 5 to 17 pay 6, people of 65 or older pay 8, and everyone else pays 12. Return the price for `age`.", """
def price(age):
    if age < 5:
        return 0
    if age < 18:
        return 6
    if age >= 65:
        return 8
    return 12
""", [(3,), (10,), (30,)], [(5,), (17,), (18,), (64,), (65,), (4,)])
basic("letter_grade", "Letter Grade", T, 'Return `"A"` for 90 or more, `"B"` for 80 or more, `"C"` for 70 or more and `"F"` below that. The order of your tests matters.', """
def grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    return "F"
""", [(95,), (83,), (12,)], [(90,), (89,), (80,), (70,), (69,)])
basic("biggest_of_three", "Biggest of Three", T, "Return the biggest of three numbers, without `max`.", """
def biggest(a, b, c):
    best = a
    if b > best:
        best = b
    if c > best:
        best = c
    return best
""", [(1, 5, 3), (9, 2, 4)], [(1, 2, 3), (7, 7, 7), (-5, -2, -9), (4, 4, 1)])
basic("fizz_buzz_one", "Fizz Buzz for One Number", T, 'Return `"FizzBuzz"` if `n` divides evenly by both 3 and 5, `"Fizz"` if only by 3, `"Buzz"` if only by 5, and `"none"` otherwise.', """
def fizz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return "none"
""", [(9,), (10,), (15,), (7,)], [(3,), (5,), (30,), (1,)])
basic("valid_triangle", "Can It Be a Triangle?", T, "Three sides make a triangle when each side is shorter than the other two together. Return whether `a`, `b` and `c` do.", """
def triangle(a, b, c):
    return a < b + c and b < a + c and c < a + b
""", [(3, 4, 5), (1, 2, 8)], [(1, 2, 3), (8, 1, 2), (2, 8, 1), (5, 5, 5)])
basic("leap_year_basic", "Leap Year", T, "A year is a leap year if it divides evenly by 4. The exception: years that divide by 100 are not, unless they also divide by 400. Return whether `year` is a leap year.", """
def leap(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0
""", [(2024,), (2023,), (1900,)], [(2000,), (2100,), (1996,), (2400,)])

# ---------------- For Loops ----------------
T = "For Loops"
lesson(T, """
A `for` loop runs its indented lines once for each item.

```python
for fruit in ["apple", "pear"]:
    print(fruit)      # apple, then pear

for i in range(3):
    print(i)          # 0, 1, 2

for i in range(5, 8):
    print(i)          # 5, 6, 7: the end isn't included
```

- `range(start, stop, step)` can count in steps: `range(0, 10, 5)` gives `0, 5`. A step of `-1` counts down.
- To remember something between rounds, make a variable **before** the loop and change it **inside**.
- Put `return` after the loop, not inside it, unless you want to stop early.
- Not sure what happens? Put a `print` in the loop and press Run.
""")
basic("count_up", "Count Up", T, "Return a list with the numbers from `1` to `n`. Start with an empty list, `[]`, and add each number with `.append(...)`.", """
def count_up(n):
    result = []
    for i in range(1, n + 1):
        result.append(i)
    return result
""", [(3,), (5,)], [(1,), (0,), (10,)])
basic("sum_to_n", "Add Up to n", T, "Return `1 + 2 + ... + n`, using a loop.", """
def sum_to(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
""", [(4,), (1,)], [(0,), (10,), (100,)])
basic("count_down", "Count Down", T, "Return a list that counts down from `n` to `1`.", """
def count_down(n):
    result = []
    for i in range(n, 0, -1):
        result.append(i)
    return result
""", [(3,), (5,)], [(1,), (0,), (8,)])
basic("sum_the_list", "Add Up a List", T, "Return the sum of all numbers in the list. Use a loop, not `sum`.", """
def add_up(nums):
    total = 0
    for n in nums:
        total += n
    return total
""", [([2, 5, 1],), ([10],)], [([],), ([-3, 3],), ([1, 1, 1, 1],)])
basic("evens_up_to", "Even Numbers up to n", T, "Return a list with the even numbers from `2` up to `n`. `n` itself counts if it's even.", """
def evens(n):
    result = []
    for i in range(2, n + 1, 2):
        result.append(i)
    return result
""", [(7,), (8,)], [(1,), (2,), (20,)])
basic("times_table", "Times Table", T, "Return a list with the first ten multiples of `n`: `n * 1`, `n * 2`, up to `n * 10`.", """
def table(n):
    result = []
    for i in range(1, 11):
        result.append(n * i)
    return result
""", [(3,), (10,)], [(1,), (0,), (7,)])
basic("double_each", "Double Each", T, "Return a new list with every number doubled.", """
def double(nums):
    result = []
    for n in nums:
        result.append(n * 2)
    return result
""", [([1, 2, 3],), ([5],)], [([],), ([0, -4],), ([10, 10],)])
basic("count_positive", "Count the Positives", T, "Return how many numbers in the list are above zero. This needs an `if` inside the loop.", """
def count_positive(nums):
    count = 0
    for n in nums:
        if n > 0:
            count += 1
    return count
""", [([3, -1, 4],), ([-2, -5],)], [([],), ([0, 0, 1],), ([1, 2, 3, 4],)])
basic("keep_the_evens", "Keep the Evens", T, "Return a new list with only the even numbers, in the same order.", """
def keep_evens(nums):
    result = []
    for n in nums:
        if n % 2 == 0:
            result.append(n)
    return result
""", [([1, 2, 3, 4],), ([5, 7],)], [([],), ([0, -2, 9],), ([8, 6, 8],)])
basic("sum_of_multiples", "Multiples of 3 or 5", T, "Return the sum of all numbers from `1` to `n` that divide evenly by 3 or by 5. Count a number once, even if it divides by both.", """
def multiples(n):
    total = 0
    for i in range(1, n + 1):
        if i % 3 == 0 or i % 5 == 0:
            total += i
    return total
""", [(10,), (4,)], [(2,), (15,), (100,)])
basic("find_position", "Find the Position", T, "Return the position of the first `target` in the list, counting from 0. Return `-1` if it isn't there. Don't use `.index`.", """
def find(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1
""", [([4, 7, 9], 7), ([4, 7, 9], 5)], [([], 1), ([2, 2, 2], 2), ([1, 2, 3], 3), ([1, 2, 3], 1)])
basic("factorial_loop", "Factorial", T, "Return `1 * 2 * 3 * ... * n`. For `n = 0` the answer is `1`. Think about what your variable should start at.", """
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
""", [(4,), (1,)], [(0,), (5,), (10,)])
basic("all_positive", "Are They All Positive?", T, "Return `True` if every number in the list is above zero, otherwise `False`. For an empty list, return `True`.", """
def all_positive(nums):
    for n in nums:
        if n <= 0:
            return False
    return True
""", [([1, 2, 3],), ([1, -2, 3],)], [([],), ([0],), ([5, 5, -1],), ([-1, 5, 5],)])
basic("biggest_in_list", "Biggest in the List", T, "Return the biggest number in the list, without `max`. The list has at least one number, and they can all be negative.", """
def biggest(nums):
    best = nums[0]
    for n in nums:
        if n > best:
            best = n
    return best
""", [([3, 9, 2],), ([-5, -2, -8],)], [([7],), ([1, 2, 3],), ([3, 2, 1],), ([0, -1],)])
basic("every_other", "Every Other Item", T, "Return the items at positions 0, 2, 4 and so on.", """
def every_other(items):
    result = []
    for i in range(0, len(items), 2):
        result.append(items[i])
    return result
""", [([10, 20, 30, 40, 50],), ([1, 2],)], [([],), ([9],), ([1, 2, 3, 4, 5, 6],)])
basic("running_total_list", "Running Total", T, "Return a list where each number is the sum of all numbers up to and including that position.", """
def running(nums):
    total = 0
    result = []
    for n in nums:
        total += n
        result.append(total)
    return result
""", [([1, 2, 3],), ([5, -5, 2],)], [([],), ([4],), ([1, 1, 1, 1],)])
basic("count_increases", "Count the Rises", T, "Return how many numbers are bigger than the number right before them. The first number has nothing before it.", """
def rises(nums):
    count = 0
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            count += 1
    return count
""", [([1, 3, 2, 5],), ([4, 3, 2],)], [([],), ([1],), ([1, 1, 2],), ([1, 2, 3, 4],)])
basic("fizz_buzz_list", "Fizz Buzz", T, 'Return a list for the numbers `1` to `n`. Put `"Fizz"` for numbers that divide by 3, `"Buzz"` for 5, `"FizzBuzz"` for both, and the number itself otherwise.', """
def fizz_buzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result
""", [(5,), (3,)], [(1,), (0,), (15,), (31,)])
basic("second_biggest", "Second Biggest", T, "Return the second biggest number, going through the list once and without sorting. All numbers are different and there are at least two.", """
def second(nums):
    first = max(nums[0], nums[1])
    runner_up = min(nums[0], nums[1])
    for n in nums[2:]:
        if n > first:
            runner_up = first
            first = n
        elif n > runner_up:
            runner_up = n
    return runner_up
""", [([3, 9, 5],), ([1, 2],)], [([9, 1, 2, 3],), ([1, 2, 3, 9],), ([-4, -2, -9],), ([5, 4],)])
basic("longest_streak", "Longest Streak", T, "The list holds only `0` and `1`. Return the length of the longest run of ones in a row.", """
def streak(days):
    best = 0
    now = 0
    for d in days:
        if d == 1:
            now += 1
            if now > best:
                best = now
        else:
            now = 0
    return best
""", [([1, 1, 0, 1],), ([0, 0],)], [([],), ([1, 0, 1, 1, 1],), ([1, 1, 1],), ([0, 1, 1, 0, 1],)])

# ---------------- While Loops ----------------
T = "While Loops"
lesson(T, """
A `while` loop keeps going as long as its test is true. Use it when you don't know how many rounds you need.

```python
candles = 3
while candles > 0:
    print(candles)    # 3, 2, 1
    candles -= 1
```

- Something inside the loop must change the test, or it never stops. If you see "Time Limit Exceeded", check that first.
- `x += 1` means `x = x + 1`. `x //= 2` means `x = x // 2`.
- `break` leaves the loop straight away.
""")
basic("while_countdown", "Rocket Countdown", T, 'Return a list that counts down from `n` to `1` and then says `"go"`. Use `while`.', """
def countdown(n):
    result = []
    while n > 0:
        result.append(n)
        n -= 1
    result.append("go")
    return result
""", [(3,), (1,)], [(0,), (5,), (2,)])
basic("halve_until_one", "Halve Until One", T, "Keep halving `n` with `//` until it is `1`. Return how many times you halved it.", """
def halvings(n):
    count = 0
    while n > 1:
        n //= 2
        count += 1
    return count
""", [(8,), (5,)], [(1,), (2,), (1000,)])
basic("weeks_to_save", "Weeks to Save", T, "You save `per_week` each week. Return how many weeks it takes to have at least `goal`. Use a loop.", """
def weeks(goal, per_week):
    saved = 0
    count = 0
    while saved < goal:
        saved += per_week
        count += 1
    return count
""", [(10, 3), (9, 3)], [(0, 5), (1, 100), (50, 1)])
basic("count_digits", "Count the Digits", T, "Return how many digits the number `n` has. `0` has one digit. Use `//`, not text.", """
def digits(n):
    count = 1
    while n >= 10:
        n //= 10
        count += 1
    return count
""", [(347,), (5,)], [(0,), (10,), (99,), (100000,)])
basic("sum_digits", "Add Up the Digits", T, "Return the sum of the digits of `n`. `n % 10` is the last digit, and `n // 10` removes it.", """
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
""", [(347,), (20,)], [(0,), (9,), (99999,), (1001,)])
basic("first_power_of_two", "First Big Enough Power", T, "The powers of two are 1, 2, 4, 8 and so on. Return the first one that is at least `n`.", """
def power(n):
    p = 1
    while p < n:
        p *= 2
    return p
""", [(5,), (8,)], [(1,), (2,), (1000,), (0,)])
basic("savings_grow", "Rabbits", T, "A field starts with `start` rabbits, and every month their number doubles. Return after how many months there are **more than** `limit`.", """
def months(start, limit):
    count = 0
    while start <= limit:
        start *= 2
        count += 1
    return count
""", [(2, 10), (5, 5)], [(10, 3), (1, 1000), (3, 6)])
basic("first_bad_day", "Stop at the First Zero", T, "Return the sum of the numbers before the first `0`. If there is no `0`, add up everything. Take care not to run past the end of the list.", """
def before_zero(nums):
    i = 0
    total = 0
    while i < len(nums) and nums[i] != 0:
        total += nums[i]
        i += 1
    return total
""", [([3, 4, 0, 9],), ([1, 2],)], [([],), ([0, 5],), ([5, 0, 0],), ([7],)])
basic("reverse_number", "Reverse a Number", T, "Return `n` with its digits in reverse order. `120` becomes `21`. Use `%` and `//`, not text.", """
def reverse(n):
    result = 0
    while n > 0:
        result = result * 10 + n % 10
        n //= 10
    return result
""", [(347,), (120,)], [(0,), (7,), (1000,), (98765,)])
basic("collatz_steps", "Down to One", T, "If `n` is even, halve it. If it is odd, multiply it by 3 and add 1. Return how many steps it takes to reach `1`.", """
def steps(n):
    count = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = n * 3 + 1
        count += 1
    return count
""", [(6,), (8,)], [(1,), (2,), (7,), (27,)])
basic("greatest_common_divisor", "Greatest Common Divisor", T, "Return the biggest number that divides evenly into both `a` and `b`. While `b` isn't `0`, replace the pair `a, b` by `b, a % b`. Then `a` is the answer.", """
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
""", [(12, 18), (7, 5)], [(10, 10), (100, 75), (9, 3), (1, 50)])
basic("meet_in_the_middle", "Closing In", T, "Two people start at positions `left` and `right` on a line, with `left <= right`. Each round, the left one moves up 1 and then, if they haven't met or passed, the right one moves down 2. Return the position of the left one when `left >= right`.", """
def meet(left, right):
    while left < right:
        left += 1
        if left < right:
            right -= 2
    return left
""", [(0, 6), (3, 3)], [(0, 1), (0, 2), (0, 10), (5, 20)])

# ---------------- Strings ----------------
T = "Strings"
lesson(T, """
A string is text. You can loop over its letters just like a list.

```python
word = "cat"
word[0]            # "c", the first letter
word[-1]           # "t", the last letter
word[1:3]          # "at": from position 1 up to, not including, 3
len(word)          # 3
word + "s"         # "cats"

for letter in word:
    print(letter)
```

- Strings can't be changed. Build a new one by starting with `""` and adding to it.
- Useful: `word.upper()`, `word.lower()`, `"a b".split()` gives `["a", "b"]`, and `"-".join(["a", "b"])` gives `"a-b"`.
- `"a" in word` is `True` or `False`.
""")
basic("greet_name", "Say Hello", T, 'Return `"Hello, NAME!"` with the name filled in.', """
def greet(name):
    return "Hello, " + name + "!"
""", [("Ana",), ("Bo",)], [("",), ("Mr X",), ("hello",)])
basic("first_and_last", "First and Last Letter", T, "Return the first and the last letter of the word, stuck together. The word has at least one letter.", """
def ends(word):
    return word[0] + word[-1]
""", [("cat",), ("hello",)], [("a",), ("ok",), ("noon",)])
basic("count_letter", "Count a Letter", T, "Return how often `letter` appears in `word`. Use a loop, not `.count`.", """
def count_letter(word, letter):
    count = 0
    for c in word:
        if c == letter:
            count += 1
    return count
""", [("banana", "a"), ("cat", "z")], [("", "a"), ("aaaa", "a"), ("Anna", "a")])
basic("count_vowels", "Count the Vowels", T, "Return how many letters of `text` are vowels: a, e, i, o or u, in small letters.", """
def vowels(text):
    count = 0
    for c in text:
        if c in "aeiou":
            count += 1
    return count
""", [("banana",), ("rhythm",)], [("",), ("aeiou",), ("hello world",)])
basic("remove_spaces", "Remove the Spaces", T, "Return the text without its spaces. Use a loop, not `.replace`.", """
def squeeze(text):
    result = ""
    for c in text:
        if c != " ":
            result += c
    return result
""", [("a b c",), ("hello",)], [("",), ("   ",), (" to be or ",)])
basic("reverse_word", "Reverse a Word", T, "Return the word backwards. Use a loop.", """
def backwards(word):
    result = ""
    for c in word:
        result = c + result
    return result
""", [("cat",), ("abcd",)], [("",), ("x",), ("noon",), ("hello world",)])
basic("shout_every_other", "Every Other Letter Loud", T, "Return the word with the letters at positions 0, 2, 4 and so on as capitals and the rest unchanged.", """
def loud(word):
    result = ""
    for i in range(len(word)):
        if i % 2 == 0:
            result += word[i].upper()
        else:
            result += word[i]
    return result
""", [("banana",), ("cat",)], [("",), ("a",), ("hello",), ("ok",)])
basic("initials", "Initials", T, 'Return the first letters of the words, as capitals. `"ada lovelace"` becomes `"AL"`.', """
def initials(name):
    result = ""
    for word in name.split():
        result += word[0].upper()
    return result
""", [("ada lovelace",), ("bo",)], [("",), ("john ronald reuel tolkien",), ("A b C",)])
basic("longest_word_basic", "Longest Word", T, "Return the longest word of the sentence. If two are equally long, return the first. There is at least one word.", """
def longest(sentence):
    best = ""
    for word in sentence.split():
        if len(word) > len(best):
            best = word
    return best
""", [("the quick brown fox",), ("a bb cc",)], [("one",), ("hi there everybody",), ("same size word",)])
basic("is_palindrome_word", "Same Both Ways", T, "Return `True` if the word reads the same forwards and backwards.", """
def same(word):
    for i in range(len(word)):
        if word[i] != word[len(word) - 1 - i]:
            return False
    return True
""", [("noon",), ("cat",)], [("",), ("a",), ("ab",), ("racecar",), ("abca",)])
basic("only_digits", "Is It a Number?", T, "Return `True` if the text has at least one character and all of them are digits. Don't use `.isdigit`.", """
def is_number(text):
    if text == "":
        return False
    for c in text:
        if c not in "0123456789":
            return False
    return True
""", [("123",), ("12a",)], [("",), ("0",), ("-5",), ("1 2",)])
basic("capitalize_words", "Capital for Every Word", T, 'Give every word a capital first letter. Words are separated by one space. Don\'t use `.title`.', """
def title(text):
    words = []
    for word in text.split():
        words.append(word[0].upper() + word[1:])
    return " ".join(words)
""", [("the big cat",), ("hi",)], [("",), ("a b",), ("already Done here",)])
basic("shift_letters", "Secret Code", T, "Replace every letter by the next one in the alphabet, and `z` by `a`. Leave spaces alone. All letters are small. `ord(\"a\")` gives a letter's number and `chr(97)` turns a number back into a letter.", """
def encode(text):
    result = ""
    for c in text:
        if c == " ":
            result += c
        elif c == "z":
            result += "a"
        else:
            result += chr(ord(c) + 1)
    return result
""", [("cat",), ("zoo",)], [("",), ("a b",), ("xyz",), ("jazz hands",)])
basic("squash_repeats", "Squash Repeats", T, "Where a letter appears several times in a row, keep only one. `\"hellooo\"` becomes `\"helo\"`.", """
def squash(text):
    result = ""
    for c in text:
        if result == "" or result[-1] != c:
            result += c
    return result
""", [("hellooo",), ("abc",)], [("",), ("aaaa",), ("aabbaa",), ("a  b",)])

# ---------------- Lists ----------------
T = "Lists"
lesson(T, """
A list keeps items in order. Positions start at 0.

```python
pets = ["cat", "dog", "fish"]
pets[0]             # "cat"
pets[-1]            # "fish"
pets[1:]            # ["dog", "fish"]
pets.append("bird") # adds at the end
last = pets.pop()   # removes the last one and gives it to you
pets[0] = "cow"     # replaces an item
len(pets)           # how many there are
```

- The last position is `len(pets) - 1`. Going past it gives an `IndexError`.
- `for i, pet in enumerate(pets)` gives the position and the item together.
- `for a, b in zip(first, second)` walks through two lists side by side.
""")
basic("first_two", "First Two", T, "Return a list with the first two items. If there are fewer, return what there is.", """
def first_two(items):
    return items[:2]
""", [([5, 6, 7],), ([1],)], [([],), ([1, 2],), ([9, 8, 7, 6],)])
basic("swap_ends", "Swap the Ends", T, "Return the list with its first and last items swapped. The list has at least one item.", """
def swap_ends(items):
    items[0], items[-1] = items[-1], items[0]
    return items
""", [([1, 2, 3],), ([4, 5],)], [([7],), ([1, 2, 3, 4],), ([0, 0, 9],)])
basic("index_times_value", "Position Times Value", T, "Return a new list where each number is multiplied by its position, counting from 0.", """
def weighted(nums):
    result = []
    for i, n in enumerate(nums):
        result.append(i * n)
    return result
""", [([5, 5, 5],), ([1, 2, 3, 4],)], [([],), ([9],), ([0, -1, -2],)])
basic("add_two_lists", "Add Two Lists", T, "The lists are equally long. Return a new list with the sums of the numbers at the same position.", """
def add_lists(a, b):
    result = []
    for x, y in zip(a, b):
        result.append(x + y)
    return result
""", [([1, 2], [10, 20]), ([5], [5])], [([], []), ([1, 1, 1], [0, -1, 1]), ([100, 0], [1, 2])])
basic("reverse_list_loop", "Reverse a List", T, "Return a new list with the items in reverse order. Use a loop, not `reversed`, `.reverse` or `[::-1]`.", """
def backwards(items):
    result = []
    for i in range(len(items) - 1, -1, -1):
        result.append(items[i])
    return result
""", [([1, 2, 3],), ([4, 5],)], [([],), ([1],), ([1, 1, 2, 3],)])
basic("smallest_position", "Where Is the Smallest?", T, "Return the position of the smallest number. If it appears more than once, return the first position. There is at least one number.", """
def smallest_at(nums):
    best = 0
    for i in range(len(nums)):
        if nums[i] < nums[best]:
            best = i
    return best
""", [([5, 2, 8],), ([1, 1],)], [([3],), ([9, 8, 7],), ([-1, -5, 0],), ([4, 2, 2],)])
basic("remove_value", "Remove a Value", T, "Return a new list without the items that equal `value`. Removing items from a list while looping over it skips some, so build a new one.", """
def without(nums, value):
    result = []
    for n in nums:
        if n != value:
            result.append(n)
    return result
""", [([1, 2, 1, 3], 1), ([4, 5], 9)], [([], 1), ([2, 2, 2], 2), ([2, 2, 3], 2)])
basic("merge_alternating", "Zip Together", T, "The lists are equally long. Return one list that takes turns: first of `a`, first of `b`, second of `a`, and so on.", """
def take_turns(a, b):
    result = []
    for x, y in zip(a, b):
        result.append(x)
        result.append(y)
    return result
""", [([1, 2], [8, 9]), ([1], [2])], [([], []), ([1, 1, 1], [2, 2, 2]), ([5, 6, 7], [7, 6, 5])])
basic("is_sorted_list", "Is It in Order?", T, "Return `True` if no number is smaller than the one before it.", """
def in_order(nums):
    for i in range(1, len(nums)):
        if nums[i] < nums[i - 1]:
            return False
    return True
""", [([1, 2, 2, 5],), ([1, 3, 2],)], [([],), ([4],), ([2, 1],), ([1, 2, 3, 0],)])
basic("rotate_by_one", "Move One Along", T, "Move every item one place to the right. The last item goes to the front.", """
def rotate(items):
    if len(items) == 0:
        return []
    return [items[-1]] + items[:-1]
""", [([1, 2, 3],), ([7, 8],)], [([],), ([1],), ([5, 5, 6, 7],)])
basic("split_evens_odds", "Two Piles", T, "Return a list of two lists: first the even numbers, then the odd ones, both in their original order.", """
def piles(nums):
    even = []
    odd = []
    for n in nums:
        if n % 2 == 0:
            even.append(n)
        else:
            odd.append(n)
    return [even, odd]
""", [([1, 2, 3, 4],), ([5],)], [([],), ([2, 2],), ([9, 0, 7],)])
basic("chunk_list", "Cut into Pieces", T, "Cut the list into pieces of `size` items. The last piece may be shorter.", """
def pieces(items, size):
    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i + size])
    return result
""", [([1, 2, 3, 4, 5], 2), ([1, 2], 5)], [([], 3), ([1, 2, 3, 4], 2), ([1, 2, 3], 1)])
basic("insert_in_order", "Put It in Its Place", T, "`nums` goes from small to big. Return a new list with `value` added in the right place. Don't use `sort`.", """
def insert(nums, value):
    i = 0
    while i < len(nums) and nums[i] < value:
        i += 1
    return nums[:i] + [value] + nums[i:]
""", [([1, 3, 5], 4), ([2, 3], 1)], [([], 7), ([1, 2], 9), ([2, 2], 2), ([1, 5, 9], 5)])
basic("move_zeros_new_list", "Zeros to the Back", T, "Return a new list with all zeros at the end and the other numbers in their original order.", """
def zeros_last(nums):
    result = []
    zeros = 0
    for n in nums:
        if n == 0:
            zeros += 1
        else:
            result.append(n)
    return result + [0] * zeros
""", [([0, 1, 0, 3],), ([1, 2],)], [([],), ([0, 0],), ([4, 0],), ([0, -1, 0, 2, 0],)])
basic("biggest_jump", "Biggest Jump", T, "Return the biggest difference between two neighbours, ignoring the direction. With fewer than two numbers, return `0`.", """
def jump(nums):
    best = 0
    for i in range(1, len(nums)):
        step = abs(nums[i] - nums[i - 1])
        if step > best:
            best = step
    return best
""", [([1, 4, 2],), ([5, 5],)], [([],), ([3],), ([10, 0, 1],), ([-5, 5, 6],)])
basic("merge_sorted_basic", "Merge Two Sorted Lists", T, "Both lists go from small to big. Return one list with all numbers from small to big. Don't sort: compare the first unused number of each list.", """
def merge(a, b):
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result + a[i:] + b[j:]
""", [([1, 4], [2, 3]), ([1, 2], [])], [([], []), ([], [5]), ([1, 1], [1]), ([7, 8], [1, 2, 3]), ([1, 5, 9], [2, 5, 10])])

# ---------------- Nested Loops ----------------
T = "Nested Loops"
lesson(T, """
A loop inside a loop: for **each** round of the outer loop, the inner loop runs **completely**.

```python
for shirt in ["red", "blue"]:
    for size in ["S", "L"]:
        print(shirt, size)
# red S, red L, blue S, blue L
```

A grid is a list of rows, and each row is a list:

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
grid[1][0]       # 4: row 1, column 0
len(grid)        # 2 rows
len(grid[0])     # 3 columns
```

- A variable you set **between** the two `for` lines starts again for every row. One set **before** both keeps going.
""")
basic("all_pairs", "Every Combination", T, "Return a list of all pairs `[x, y]` with `x` from `a` and `y` from `b`. Go through `a` in order, and for each `x` through `b` in order.", """
def pairs(a, b):
    result = []
    for x in a:
        for y in b:
            result.append([x, y])
    return result
""", [([1, 2], [8, 9]), ([1], [5, 6, 7])], [([], [1]), ([1], []), ([3, 3], [4])])
basic("sum_grid", "Add Up a Grid", T, "Return the sum of all numbers in the grid.", """
def grid_sum(grid):
    total = 0
    for row in grid:
        for n in row:
            total += n
    return total
""", [([[1, 2], [3, 4]],), ([[5]],)], [([],), ([[1, 1, 1], [0, 0, -3]],), ([[10], [20], [30]],)])
basic("row_sums", "Sum of Each Row", T, "Return a list with the sum of each row. Think about where the total has to start again.", """
def row_sums(grid):
    result = []
    for row in grid:
        total = 0
        for n in row:
            total += n
        result.append(total)
    return result
""", [([[1, 2], [3, 4]],), ([[5]],)], [([],), ([[1, 1, 1], [0, 0, -3]],), ([[10], [20], [30]],)])
basic("count_in_grid", "Count in a Grid", T, "Return how often `target` appears in the grid.", """
def count_in(grid, target):
    count = 0
    for row in grid:
        for n in row:
            if n == target:
                count += 1
    return count
""", [([[1, 2], [2, 2]], 2), ([[1]], 5)], [([], 1), ([[0, 0, 0], [0, 0, 0]], 0), ([[3, 1], [1, 3]], 3)])
basic("star_triangle", "Star Triangle", T, 'Return a list of `n` strings: `"*"`, `"**"`, `"***"` and so on. Build each string with an inner loop.', """
def triangle(n):
    rows = []
    for size in range(1, n + 1):
        line = ""
        for _ in range(size):
            line += "*"
        rows.append(line)
    return rows
""", [(3,), (1,)], [(0,), (5,), (2,)])
basic("make_grid", "Make a Grid", T, "Return a grid with `rows` rows and `cols` columns, filled with zeros.", """
def make_grid(rows, cols):
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            row.append(0)
        grid.append(row)
    return grid
""", [(2, 3), (1, 1)], [(0, 5), (3, 2), (4, 1)])
basic("multiplication_grid", "Multiplication Grid", T, "Return an `n` by `n` grid with the times tables: row 1 is `1, 2, 3, ...`, row 2 is `2, 4, 6, ...`, and so on.", """
def tables(n):
    grid = []
    for r in range(1, n + 1):
        row = []
        for c in range(1, n + 1):
            row.append(r * c)
        grid.append(row)
    return grid
""", [(3,), (1,)], [(0,), (2,), (5,)])
basic("column_sums", "Sum of Each Column", T, "Return a list with the sum of each column. The grid has at least one row. Here the outer loop goes over the columns.", """
def col_sums(grid):
    result = []
    for c in range(len(grid[0])):
        total = 0
        for r in range(len(grid)):
            total += grid[r][c]
        result.append(total)
    return result
""", [([[1, 2], [3, 4]],), ([[5, 6, 7]],)], [([[1], [2], [3]],), ([[1, 0, 1], [0, 1, 0]],), ([[9]],)])
basic("has_pair_with_sum", "Two Numbers That Fit", T, "Return `True` if two numbers at **different** positions add up to `target`. Start the inner loop one after the outer position, so that you never use the same one twice.", """
def has_pair(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return True
    return False
""", [([1, 4, 6], 10), ([5, 1], 10)], [([], 0), ([5, 5], 10), ([5], 10), ([1, 2, 3], 7), ([3, 9, 1, 2], 3)])
basic("count_equal_pairs", "Matching Pairs", T, "Return how many pairs of different positions hold the same number. `[7, 7, 7]` has 3 pairs.", """
def matching(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                count += 1
    return count
""", [([1, 2, 1],), ([7, 7, 7],)], [([],), ([1, 2, 3],), ([4, 4, 5, 5],), ([1, 1, 1, 1],)])
basic("diagonal_sum_basic", "Down the Diagonal", T, "The grid has as many rows as columns. Return the sum of the numbers from the top left to the bottom right.", """
def diagonal(grid):
    total = 0
    for i in range(len(grid)):
        total += grid[i][i]
    return total
""", [([[1, 2], [3, 4]],), ([[5]],)], [([],), ([[1, 0, 0], [0, 1, 0], [0, 0, 1]],), ([[1, 2, 3], [4, 5, 6], [7, 8, 10]],)])
basic("flip_grid", "Rows Become Columns", T, "Return a new grid where the first column is the old first row, the second column the old second row, and so on. The grid has at least one row.", """
def flip(grid):
    result = []
    for c in range(len(grid[0])):
        row = []
        for r in range(len(grid)):
            row.append(grid[r][c])
        result.append(row)
    return result
""", [([[1, 2, 3], [4, 5, 6]],), ([[1]],)], [([[1, 2]],), ([[1], [2]],), ([[1, 2], [3, 4]],)])
basic("primes_up_to", "Prime Numbers", T, "A prime is bigger than 1 and divides evenly only by 1 and itself. Return all primes up to and including `n`.", """
def primes(n):
    result = []
    for number in range(2, n + 1):
        prime = True
        for d in range(2, number):
            if number % d == 0:
                prime = False
                break
        if prime:
            result.append(number)
    return result
""", [(10,), (2,)], [(1,), (0,), (30,), (13,)])
basic("bubble_sort_basic", "Sort It Yourself", T, "Return the numbers from small to big without `sort` or `sorted`. One way: walk through the list and swap neighbours that are the wrong way round, and repeat that as many times as there are numbers.", """
def my_sort(nums):
    for _ in range(len(nums)):
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
    return nums
""", [([3, 1, 2],), ([5, 4],)], [([],), ([1],), ([9, 8, 7, 6, 5],), ([2, 1, 2, 1],), ([-1, 5, -9],)])

# ---------------- Dictionaries & Sets ----------------
T = "Dictionaries & Sets"
lesson(T, """
A dictionary stores a value under a key. A set only remembers what it has seen, once.

```python
ages = {"ana": 30}
ages["bo"] = 25          # add or replace
ages["ana"]              # 30
ages.get("cy", 0)        # 0, because "cy" isn't there
"bo" in ages             # True

for name, age in ages.items():
    print(name, age)

seen = set()
seen.add(5)
5 in seen                # True
```

- `ages["cy"]` gives a `KeyError` if the key is missing. Test with `in` first, or use `.get`.
- Looking something up in a dictionary or set is quick, however big it is.
""")
basic("look_up_price", "Look Up a Price", T, "Return the price of `item`, or `-1` if it isn't in the dictionary.", """
def look_up(prices, item):
    return prices.get(item, -1)
""", [({"tea": 3, "cake": 5}, "cake"), ({"tea": 3}, "soup")], [({}, "tea"), ({"a": 0}, "a"), ({"x": 9, "y": 8}, "x")])
basic("total_stock", "Total Stock", T, "Return the sum of all values in the dictionary.", """
def stock(counts):
    total = 0
    for item in counts:
        total += counts[item]
    return total
""", [({"tea": 3, "cake": 5},), ({"tea": 1},)], [({},), ({"a": 0, "b": 0},), ({"a": 1, "b": 2, "c": 3},)])
basic("count_different", "How Many Different?", T, "Return how many different numbers the list has.", """
def different(nums):
    return len(set(nums))
""", [([1, 2, 1],), ([5, 5],)], [([],), ([1, 2, 3],), ([0, 0, 1, 1, 2],)])
basic("lists_to_dict", "Two Lists to a Dictionary", T, "The lists are equally long. Return a dictionary with each name as a key and the score at the same position as its value.", """
def pair_up(names, scores):
    result = {}
    for name, score in zip(names, scores):
        result[name] = score
    return result
""", [(["ana", "bo"], [7, 9]), (["cy"], [0])], [([], []), (["a", "b", "c"], [1, 1, 1]), (["x", "x"], [1, 2])])
basic("count_each_letter", "Count Every Letter", T, "Return a dictionary with how often each letter appears in the word.", """
def count_letters(word):
    counts = {}
    for c in word:
        counts[c] = counts.get(c, 0) + 1
    return counts
""", [("banana",), ("cat",)], [("",), ("zzz",), ("noon",)])
basic("first_repeat", "First Repeat", T, "Go through the list from the start and return the first number you have already seen. Return `-1` if there is none.", """
def first_repeat(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return n
        seen.add(n)
    return -1
""", [([3, 5, 3, 5],), ([1, 2],)], [([],), ([1, 2, 2, 1],), ([7, 7],), ([4, 5, 6, 4],)])
basic("cheap_items", "Within Budget", T, "Return the names of all items that cost at most `budget`, in alphabetical order. `sorted(...)` puts a list of words in order.", """
def affordable(prices, budget):
    result = []
    for item, price in prices.items():
        if price <= budget:
            result.append(item)
    return sorted(result)
""", [({"tea": 3, "cake": 5, "ale": 4}, 4), ({"tea": 3}, 1)], [({}, 5), ({"b": 1, "a": 1}, 1), ({"x": 10, "y": 2}, 9)])
basic("in_both_lists", "In Both Lists", T, "Return the numbers that are in both lists, each once, from small to big.", """
def in_both(a, b):
    other = set(b)
    result = set()
    for n in a:
        if n in other:
            result.add(n)
    return sorted(result)
""", [([1, 2, 3], [2, 3, 4]), ([1], [2])], [([], [1]), ([2, 2], [2, 2]), ([9, 5, 1], [1, 5, 9])])
basic("add_dictionaries", "Combine Two Shops", T, "Both dictionaries say how many of each item a shop has. Return one with the totals.", """
def combine(a, b):
    result = {}
    for item, n in a.items():
        result[item] = n
    for item, n in b.items():
        result[item] = result.get(item, 0) + n
    return result
""", [({"tea": 1}, {"tea": 2, "ale": 5}), ({}, {"tea": 2})], [({}, {}), ({"a": 1}, {"b": 1}), ({"a": 1, "b": 2}, {"b": 3, "a": 4})])
basic("winner", "Who Won?", T, "Each item in `votes` is a name. Return the name with the most votes. There is always one clear winner.", """
def winner(votes):
    counts = {}
    for name in votes:
        counts[name] = counts.get(name, 0) + 1
    best = votes[0]
    for name in counts:
        if counts[name] > counts[best]:
            best = name
    return best
""", [(["ana", "bo", "ana"],), (["cy"],)], [(["a", "b", "b", "b", "a"],), (["x", "y", "y"],), (["p", "q", "r", "r"],)])
basic("group_by_first_letter", "Group by First Letter", T, "Return a dictionary with each first letter as a key and the list of words that start with it, in their original order.", """
def group(words):
    groups = {}
    for word in words:
        if word[0] not in groups:
            groups[word[0]] = []
        groups[word[0]].append(word)
    return groups
""", [(["ant", "bee", "ape"],), (["cat"],)], [([],), (["dog", "deer", "duck"],), (["x", "y", "x"],)])
basic("only_once", "The One Without a Partner", T, "Return the numbers that appear exactly once, in their original order.", """
def loners(nums):
    counts = {}
    for n in nums:
        counts[n] = counts.get(n, 0) + 1
    result = []
    for n in nums:
        if counts[n] == 1:
            result.append(n)
    return result
""", [([1, 2, 1, 3],), ([5, 5],)], [([],), ([9],), ([3, 1, 2],), ([4, 4, 4, 7],)])
basic("same_letters", "Same Letters", T, "Return `True` if both words use exactly the same letters, each equally often. Count them, don't sort.", """
def same_letters(a, b):
    counts = {}
    for c in a:
        counts[c] = counts.get(c, 0) + 1
    for c in b:
        counts[c] = counts.get(c, 0) - 1
    for n in counts.values():
        if n != 0:
            return False
    return True
""", [("tea", "eat"), ("tea", "tee")], [("", ""), ("a", ""), ("aab", "abb"), ("listen", "silent"), ("ab", "abc")])
basic("pair_positions", "Find the Partner", T, "Exactly one pair of numbers adds up to `target`. Return their positions, smaller first. Go through the list only **once**, and remember in a dictionary where you saw each number.", """
def partner(nums, target):
    where = {}
    for i, n in enumerate(nums):
        if target - n in where:
            return [where[target - n], i]
        where[n] = i
""", [([4, 1, 9], 10), ([3, 3], 6)], [([1, 2, 3, 4], 7), ([5, 0, -5, 8], 3), ([10, 20, 30], 30)])

# ---------------- Putting It Together ----------------
T = "Putting It Together"
lesson(T, """
These mix everything so far, like the first questions of an interview. When you don't know how to start:

1. Work through the first example by hand and write down what you did.
2. Say what you need to **remember** along the way. Those are your variables.
3. Say what you do **for each item**. That is your loop.
4. Write it, then use `print` to compare each round with what you did by hand.
""")
basic("password_check", "Password Check", T, "A password is good if it has at least 8 characters, at least one digit and at least one capital letter. `c.isdigit()` and `c.isupper()` test one character.", """
def good(password):
    digit = False
    capital = False
    for c in password:
        if c.isdigit():
            digit = True
        if c.isupper():
            capital = True
    return len(password) >= 8 and digit and capital
""", [("Secret123",), ("secret123",)], [("",), ("Abc1",), ("ABCDEFGH",), ("Abcdefg1",)])
basic("receipt_total", "Receipt", T, "Each item is a list `[price, amount]`. Return the total to pay. From a total of 100 or more, take off 10.", """
def receipt(items):
    total = 0
    for price, amount in items:
        total += price * amount
    if total >= 100:
        total -= 10
    return total
""", [([[5, 2], [3, 1]],), ([[50, 2]],)], [([],), ([[99, 1]],), ([[25, 5], [1, 1]],)])
basic("temperature_report", "Weather Report", T, 'Return a dictionary with the keys `"low"`, `"high"` and `"warm_days"`, the number of days above 20. There is at least one day.', """
def report(temps):
    low = temps[0]
    high = temps[0]
    warm = 0
    for t in temps:
        if t < low:
            low = t
        if t > high:
            high = t
        if t > 20:
            warm += 1
    return {"low": low, "high": high, "warm_days": warm}
""", [([18, 25, 21],), ([3],)], [([-5, -2],), ([20, 20],), ([30, 10, 22, 21],)])
basic("vending_change", "Change in Coins", T, "Pay out `amount` cents with coins of 50, 20, 10, 5 and 1, always using the biggest coin that fits. Return the list of coins.", """
def change(amount):
    coins = []
    for coin in [50, 20, 10, 5, 1]:
        while amount >= coin:
            coins.append(coin)
            amount -= coin
    return coins
""", [(87,), (3,)], [(0,), (50,), (99,), (140,)])
basic("compress_text", "Shorten the Text", T, 'Replace every run of the same letter by the letter and how long the run is. `"aaab"` becomes `"a3b1"`.', """
def shorten(text):
    result = ""
    i = 0
    while i < len(text):
        j = i
        while j < len(text) and text[j] == text[i]:
            j += 1
        result += text[i] + str(j - i)
        i = j
    return result
""", [("aaab",), ("abc",)], [("",), ("zzzz",), ("aabbaa",), ("x",)])
basic("robot_walk", "Robot Walk", T, "A robot starts at `[0, 0]`. `U` adds 1 to the second number, `D` takes 1 off, `R` adds 1 to the first number and `L` takes 1 off. Return where it ends up.", """
def walk(moves):
    x = 0
    y = 0
    for m in moves:
        if m == "U":
            y += 1
        elif m == "D":
            y -= 1
        elif m == "R":
            x += 1
        elif m == "L":
            x -= 1
    return [x, y]
""", [("UUR",), ("LD",)], [("",), ("UDLR",), ("RRRRU",)])
basic("clean_scores", "Judges' Score", T, "Leave out one highest and one lowest score and return the average of the rest. There are at least three scores.", """
def judge(scores):
    total = 0
    low = scores[0]
    high = scores[0]
    for s in scores:
        total += s
        low = min(low, s)
        high = max(high, s)
    return (total - low - high) / (len(scores) - 2)
""", [([5, 9, 7],), ([1, 2, 3, 10],)], [([4, 4, 4],), ([0, 0, 10, 10],), ([9, 1, 5, 5, 6],)], compare="approx")
basic("word_frequency", "Most Used Word", T, "Return the word that appears most often, ignoring capitals. If several do, return the one that comes first in the alphabet. There is at least one word.", """
def most_used(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    best = None
    for word in sorted(counts):
        if best is None or counts[word] > counts[best]:
            best = word
    return best
""", [("the cat and The dog",), ("b a",)], [("one",), ("x y y x z",), ("Go go GO stop stop",)])
basic("neighbours_in_grid", "Count the Neighbours", T, "The grid holds `0` and `1`. Return how many of the up to four neighbours (above, below, left, right) of the cell at `row`, `col` are `1`. Cells at the edge have fewer neighbours.", """
def neighbours(grid, row, col):
    count = 0
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r = row + dr
        c = col + dc
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == 1:
            count += 1
    return count
""", [([[0, 1, 0], [1, 0, 1], [0, 0, 0]], 1, 1), ([[1]], 0, 0)], [([[0, 1], [1, 1]], 0, 0), ([[1, 0, 1], [0, 0, 0]], 0, 0), ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 1, 1)])
basic("best_day_to_sell", "Best Single Trade", T, "`prices` holds the price per day. You buy on one day and sell on a **later** day. Return the biggest profit you can make, or `0` if there is none. Try it first with two loops.", """
def profit(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            if prices[j] - prices[i] > best:
                best = prices[j] - prices[i]
    return best
""", [([3, 1, 6, 2],), ([5, 4],)], [([],), ([1],), ([1, 2, 3, 4],), ([9, 1, 2],), ([2, 9, 1, 5],)])
basic("tic_tac_toe_winner", "Three in a Row", T, 'The board is a 3 by 3 grid with `"X"`, `"O"` and `""`. Return `"X"` or `"O"` if that player has three in a row, across, down or diagonally. Otherwise return `""`.', """
def who_won(board):
    lines = []
    for i in range(3):
        lines.append([board[i][0], board[i][1], board[i][2]])
        lines.append([board[0][i], board[1][i], board[2][i]])
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])
    for line in lines:
        if line[0] != "" and line[0] == line[1] == line[2]:
            return line[0]
    return ""
""", [([["X", "X", "X"], ["O", "O", ""], ["", "", ""]],), ([["X", "O", ""], ["", "", ""], ["", "", ""]],)],
    [([["O", "X", ""], ["O", "X", ""], ["O", "", "X"]],), ([["X", "O", "O"], ["", "X", ""], ["", "", "X"]],),
     ([["X", "X", "O"], ["", "O", ""], ["O", "", "X"]],), ([["", "", ""], ["", "", ""], ["", "", ""]],)])
basic("bank_log", "Bank Log", T, 'Each entry is `[name, amount]`: positive puts money in, negative takes it out. An entry that would take an account below `0` is ignored. Accounts start at `0`. Return a dictionary with the balance of everyone in the log.', """
def balances(log):
    accounts = {}
    for name, amount in log:
        balance = accounts.get(name, 0)
        if balance + amount >= 0:
            balance += amount
        accounts[name] = balance
    return accounts
""", [([["ana", 50], ["bo", 20], ["ana", -30]],), ([["bo", -5]],)],
    [([],), ([["a", 10], ["a", -11], ["a", -10]],), ([["a", 1], ["b", 2], ["a", 3], ["b", -3]],)])

# ---------------- Classes ----------------
T = "Classes"
lesson(T, """
A class is a plan for things that keep their own data. You need this for linked lists and trees.

```python
class Dog:
    def __init__(self, name):   # runs when you write Dog("Rex")
        self.name = name        # stored on this dog

    def rename(self, name):
        self.name = name

rex = Dog("Rex")
rex.rename("Max")
print(rex.name)                 # Max
```

- `self` is the object itself. Every method has it as its first argument, and you leave it out when you call.
- Anything you want to keep must go on `self`. A plain variable is gone when the method ends.
""")


def ops(cls, start, *calls):
    """A test for a class: what to call, in order."""
    return {"operations": [cls] + [name for name, *_ in calls], "arguments": [list(start)] + [args for _, *args in calls]}


basic("clicker_class", "Clicker", T, "Finish the class. `click()` adds one, and `count()` returns how often it was clicked.", """
class Clicker:
    def __init__(self):
        self.n = 0

    def click(self):
        self.n += 1

    def count(self):
        return self.n
""", [ops("Clicker", (), ("click",), ("click",), ("count",)), ops("Clicker", (), ("count",))],
    [ops("Clicker", (), ("click",), ("count",), ("click",), ("count",)), ops("Clicker", (), ("click",), ("count",), ("count",)), ops("Clicker", (), *[("click",)] * 9, ("count",))])
basic("rectangle_class", "Rectangle", T, "Store the width and height. `area()` returns the area, and `is_square()` returns whether both sides are equal.", """
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def is_square(self):
        return self.width == self.height
""", [ops("Rectangle", (2, 3), ("area",), ("is_square",)), ops("Rectangle", (4, 4), ("is_square",))],
    [ops("Rectangle", (1, 1), ("area",), ("is_square",)), ops("Rectangle", (10, 5), ("area",)), ops("Rectangle", (0, 3), ("area",), ("is_square",))])
basic("piggy_bank_class", "Piggy Bank", T, "`add(amount)` puts money in. `empty()` returns everything that was in it and leaves it empty.", """
class PiggyBank:
    def __init__(self):
        self.money = 0

    def add(self, amount):
        self.money += amount

    def empty(self):
        amount = self.money
        self.money = 0
        return amount
""", [ops("PiggyBank", (), ("add", 5), ("add", 2), ("empty",)), ops("PiggyBank", (), ("empty",))],
    [ops("PiggyBank", (), ("add", 5), ("empty",), ("empty",)), ops("PiggyBank", (), ("add", 1), ("empty",), ("add", 9), ("empty",)), ops("PiggyBank", (), ("add", 0), ("empty",))])
basic("playlist_class", "Playlist", T, 'The playlist keeps songs in order. `add(song)` puts one at the end. `next()` removes the first song and returns it, or returns `""` if there is none.', """
class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def next(self):
        if len(self.songs) == 0:
            return ""
        return self.songs.pop(0)
""", [ops("Playlist", (), ("add", "a"), ("add", "b"), ("next",)), ops("Playlist", (), ("next",))],
    [ops("Playlist", (), ("add", "a"), ("add", "b"), ("next",), ("next",), ("next",)), ops("Playlist", (), ("add", "x"), ("next",), ("add", "y"), ("next",)), ops("Playlist", (), ("add", "s"), ("add", "s"), ("next",), ("next",))])
basic("score_board_class", "Scoreboard", T, "`add(name, points)` gives a player points. `score(name)` returns a player's points, `0` for someone unknown. `best()` returns the highest score so far, or `0`.", """
class Scoreboard:
    def __init__(self):
        self.points = {}

    def add(self, name, points):
        self.points[name] = self.points.get(name, 0) + points

    def score(self, name):
        return self.points.get(name, 0)

    def best(self):
        best = 0
        for points in self.points.values():
            if points > best:
                best = points
        return best
""", [ops("Scoreboard", (), ("add", "ana", 5), ("add", "ana", 2), ("score", "ana"), ("best",)), ops("Scoreboard", (), ("score", "bo"))],
    [ops("Scoreboard", (), ("best",)), ops("Scoreboard", (), ("add", "a", 1), ("add", "b", 9), ("best",), ("score", "a")), ops("Scoreboard", (), ("add", "a", 4), ("add", "b", 3), ("add", "b", 3), ("best",))])
basic("light_switch_class", "Dimmer", T, "A lamp has a brightness from 0 to `top` and starts at 0. `up()` and `down()` change it by one but never past the ends. `level()` returns it.", """
class Dimmer:
    def __init__(self, top):
        self.top = top
        self.now = 0

    def up(self):
        if self.now < self.top:
            self.now += 1

    def down(self):
        if self.now > 0:
            self.now -= 1

    def level(self):
        return self.now
""", [ops("Dimmer", (3,), ("up",), ("up",), ("down",), ("level",)), ops("Dimmer", (1,), ("up",), ("up",), ("level",))],
    [ops("Dimmer", (5,), ("down",), ("level",)), ops("Dimmer", (0,), ("up",), ("level",)), ops("Dimmer", (2,), ("up",), ("up",), ("up",), ("down",), ("level",))])
basic("undo_class", "Undo", T, "`type(text)` adds text at the end. `undo()` takes back the last `type` that is still there, and does nothing if there is none. `read()` returns all the text.", """
class Editor:
    def __init__(self):
        self.parts = []

    def type(self, text):
        self.parts.append(text)

    def undo(self):
        if self.parts:
            self.parts.pop()

    def read(self):
        return "".join(self.parts)
""", [ops("Editor", (), ("type", "hi "), ("type", "you"), ("undo",), ("read",)), ops("Editor", (), ("read",))],
    [ops("Editor", (), ("undo",), ("read",)), ops("Editor", (), ("type", "a"), ("undo",), ("undo",), ("type", "b"), ("read",)), ops("Editor", (), ("type", "x"), ("type", "y"), ("read",), ("undo",), ("read",))])
basic("chain_class", "A Chain of Boxes", T, "Build your first linked list. Each `Box` holds a value and the next box. `add(value)` puts a new box at the **front**. `values()` follows the chain from the front and returns the values as a list. The class `Box` is already there.", """
class Box:
    def __init__(self, value, next):
        self.value = value
        self.next = next


class Chain:
    def __init__(self):
        self.first = None

    def add(self, value):
        self.first = Box(value, self.first)

    def values(self):
        result = []
        box = self.first
        while box is not None:
            result.append(box.value)
            box = box.next
        return result
""", [ops("Chain", (), ("add", 1), ("add", 2), ("values",)), ops("Chain", (), ("values",))],
    [ops("Chain", (), ("add", 5), ("values",), ("add", 6), ("values",)), ops("Chain", (), ("add", 1), ("add", 1), ("values",)), ops("Chain", (), ("add", 3), ("add", 2), ("add", 1), ("values",))])

# ---------------- Recursion ----------------
T = "Recursion"
lesson(T, """
A recursive function calls itself on something **smaller**, until it is so small that the answer is obvious. You need this for trees.

```python
def cheer(n):
    if n == 0:            # 1. the smallest case: stop
        return "Hooray!"
    return "Hip " + cheer(n - 1)   # 2. a smaller version of the same job

cheer(2)   # "Hip " + cheer(1)
           # "Hip " + "Hip " + cheer(0)
           # "Hip Hip Hooray!"
```

- Always write the smallest case first. Without it you get a `RecursionError`.
- Trust that the call on the smaller input gives the right answer, and only think about the one step on top.
- Don't forget the `return` in front of the recursive call.
""")
basic("recursive_sum_to", "Add Up to n Again", T, "Return `1 + 2 + ... + n` without a loop. What do you add to the answer for `n - 1`?", """
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)
""", [(4,), (1,)], [(0,), (10,), (100,)])
basic("recursive_factorial", "Factorial Again", T, "Return `1 * 2 * ... * n` without a loop. For `n = 0` the answer is `1`.", """
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
""", [(4,), (1,)], [(0,), (5,), (10,)])
basic("recursive_power", "Power", T, "Return `base` to the power `n` without a loop or `**`. Anything to the power 0 is `1`.", """
def power(base, n):
    if n == 0:
        return 1
    return base * power(base, n - 1)
""", [(2, 3), (5, 1)], [(7, 0), (10, 5), (-2, 3), (0, 4)])
basic("recursive_list_sum", "Add Up a List Again", T, "Return the sum of the list without a loop or `sum`. `nums[1:]` is the list without its first item.", """
def add_up(nums):
    if len(nums) == 0:
        return 0
    return nums[0] + add_up(nums[1:])
""", [([2, 5, 1],), ([10],)], [([],), ([-3, 3],), ([1, 1, 1, 1],)])
basic("recursive_reverse", "Reverse a Word Again", T, "Return the word backwards without a loop or `[::-1]`.", """
def backwards(word):
    if word == "":
        return ""
    return backwards(word[1:]) + word[0]
""", [("cat",), ("abcd",)], [("",), ("x",), ("noon",), ("hello world",)])
basic("recursive_count", "Count a Value", T, "Return how often `target` is in the list, without a loop or `.count`.", """
def count(nums, target):
    if not nums:
        return 0
    rest = count(nums[1:], target)
    if nums[0] == target:
        return rest + 1
    return rest
""", [([1, 2, 1], 1), ([4], 5)], [([], 1), ([3, 3, 3], 3), ([1, 2, 3], 3)])
basic("recursive_palindrome", "Same Both Ways Again", T, "Return whether the word reads the same both ways, without a loop. If the first and last letters match, what is left to check?", """
def same(word):
    if len(word) < 2:
        return True
    return word[0] == word[-1] and same(word[1:-1])
""", [("noon",), ("cat",)], [("",), ("a",), ("ab",), ("racecar",), ("abca",)])
basic("fibonacci_basic", "Fibonacci", T, "The sequence starts with 0 and 1, and every next number is the sum of the two before it: 0, 1, 1, 2, 3, 5 and so on. Return the number at position `n`, counting from 0. Here a function calls itself twice.", """
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
""", [(5,), (1,)], [(0,), (2,), (10,), (15,)])
basic("recursive_max", "Biggest Again", T, "Return the biggest number without a loop or `max`. The list has at least one number.", """
def biggest(nums):
    if len(nums) == 1:
        return nums[0]
    rest = biggest(nums[1:])
    if nums[0] > rest:
        return nums[0]
    return rest
""", [([3, 9, 2],), ([-5, -2, -8],)], [([7],), ([1, 2, 3],), ([3, 2, 1],)])
basic("nested_list_sum", "Lists in Lists", T, "The list holds numbers and other lists, which can hold lists again. Return the sum of all numbers. `isinstance(x, list)` tells you whether `x` is a list.", """
def deep_sum(items):
    total = 0
    for x in items:
        if isinstance(x, list):
            total += deep_sum(x)
        else:
            total += x
    return total
""", [([1, [2, 3], 4],), ([[[5]]],)], [([],), ([[], [[]]],), ([1, [1, [1, [1]]]],), ([10, [-10]],)])
basic("climb_stairs_basic", "Ways up the Stairs", T, "You climb `n` steps, taking 1 or 2 at a time. Return in how many different ways you can do it. For your first move, what is left to climb?", """
def ways(n):
    if n <= 1:
        return 1
    return ways(n - 1) + ways(n - 2)
""", [(3,), (2,)], [(1,), (0,), (5,), (12,)])
basic("all_subsets_basic", "With or Without", T, "Return every way to choose items from the list, including none and all of them. For each choice, decide about the first item: with it or without it. All items are different.", """
def choices(items):
    if not items:
        return [[]]
    rest = choices(items[1:])
    result = []
    for choice in rest:
        result.append(choice)
        result.append([items[0]] + choice)
    return result
""", [([1, 2],), ([5],)], [([],), ([1, 2, 3],), ([4, 3, 2, 1],)], compare="unordered_nested")
