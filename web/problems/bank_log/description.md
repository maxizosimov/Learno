Each entry is `[name, amount]`: positive puts money in, negative takes it out. An entry that would take an account below `0` is ignored. Accounts start at `0`. Return a dictionary with the balance of everyone in the log.

**Example 1**
```
Input: log = [["ana",50],["bo",20],["ana",-30]]
Output: {"ana":20,"bo":20}
```

**Example 2**
```
Input: log = [["bo",-5]]
Output: {"bo":0}
```

<details>
<summary>Reminder: putting it together</summary>

These mix everything so far, like the first questions of an interview. When you don't know how to start:

1. Work through the first example by hand and write down what you did.
2. Say what you need to **remember** along the way. Those are your variables.
3. Say what you do **for each item**. That is your loop.
4. Write it, then use `print` to compare each round with what you did by hand.

</details>
