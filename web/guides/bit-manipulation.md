# Bit Manipulation

Computers store numbers as a row of switches, each on or off. Sometimes it's handy to work on the switches directly.

## The core idea

Each place is worth twice the one to its right:

```text
place   8  4  2  1
13   =  1  1  0  1     8 + 4 + 1
```

```python
print(bin(13))         # 0b1101
print(int("1101", 2))  # 13
```

## The tools

- `a & b` **and**: on where both are on.
- `a | b` **or**: on where at least one is on.
- `a ^ b` **xor**: on where they differ.
- `a << 1` moves everything one place left, which doubles it. `a >> 1` halves it.

```python
print(12 & 10)  # 8
print(12 | 10)  # 14
print(12 ^ 10)  # 6
```

```text
12       1 1 0 0
10       1 0 1 0
and      1 0 0 0
or       1 1 1 0
xor      0 1 1 0
```

## One switch at a time

`1 << i` is a number with only switch `i` on. Use it as a mask:

```python
rights = 0
rights |= 1 << 2           # switch 2 on
print(rights >> 2 & 1)     # 1
rights &= ~(1 << 2)        # and off again
print(rights)              # 0
```

One number can stand for a whole set this way: switch `i` on means item `i` is in it. With 3 items, the numbers 0 to 7 are all the possible sets.

## Two facts worth knowing

**Xor cancels itself out.** `a ^ a` is 0, `a ^ 0` is `a`, and the order doesn't matter:

```python
print(5 ^ 9 ^ 5)  # 9
```

**`n & (n - 1)` turns off the lowest switch that's on.** Subtracting 1 flips it and everything to its right:

```python
print(bin(0b10100 & (0b10100 - 1)))  # 0b10000
```

## How to recognise it

- "Without extra memory" together with pairs or duplicates
- "Without using + or -"
- Powers of two, or on/off states for up to about 20 things

## Common mistakes

- `&` binds more tightly than `==` in Python, but not in most other languages. Use brackets.
- Python numbers never run out of space. If a question assumes 32 bits, cut it off yourself with `& 0xFFFFFFFF`.
- Negative numbers: `-1 >> 1` stays `-1`, so a loop that waits for 0 never ends.

## Read more

- [USACO Guide: bitwise operators](https://usaco.guide/silver/intro-bitwise)
- [VisuAlgo: bitmasks](https://visualgo.net/en/bitmask)
