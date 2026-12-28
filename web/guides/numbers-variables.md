# Numbers & Variables

A program is a list of instructions that run from top to bottom. A **variable** is a name you give to a value so you can use it later.

## The core idea

```python
price = 40
tip = price * 0.25
total = price + tip
print(total)  # 50.0
```

Read `=` as "becomes", not "is equal to". Python works out the right side first, then stores the result under the name on the left. That's why this makes sense:

```python
count = 5
count = count + 1
print(count)  # 6
```

## Functions: values in, one value out

```python
def seats(rows, per_row):
    return rows * per_row

print(seats(3, 10))  # 30
```

`rows` and `per_row` are filled in when someone calls the function. `return` hands the answer back and ends the function. `print` only shows text on the screen. If you print instead of returning, the caller gets `None`, and your tests fail even though the right number is on the screen.

## Three kinds of division

```python
print(17 / 5)   # 3.4
print(17 // 5)  # 3
print(17 % 5)   # 2
```

Picture 17 sweets shared by 5 children: everyone gets `17 // 5`, and `17 % 5` are left over. The leftover, called the remainder, answers a surprising number of questions:

- Is `n` even? Then `n % 2` is `0`.
- What is the last digit? `n % 10`.
- What time is it 30 hours after 8 o'clock? `(8 + 30) % 24`.

## Common mistakes

- Forgetting `return`.
- Using `/` where you need a whole number. `/` always gives a decimal number, even `10 / 2`.
- Using a name before it has a value. Python reads from top to bottom.

## Read more

- [Python tutorial: numbers and first steps](https://docs.python.org/3/tutorial/introduction.html)
- [Python Tutor](https://pythontutor.com/): paste your code and watch every variable change, line by line
