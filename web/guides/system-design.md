# System Design

"Design a photo-sharing app." There's no single right answer. What counts is how you get from a vague question to a design you can defend.

## The order that works

**1. Ask (5 minutes).** What must it do? For how many people? What matters more: always being up, or always being exactly right? Write down three or four things it does, and say what you're leaving out.

**2. Estimate.** Only roughly, to see what kind of problem it is:

```python
users = 10_000_000
views_per_day = users * 20
per_second = views_per_day / 86_400
print(round(per_second))  # 2315
```

So a few thousand reads per second, and probably far fewer writes. That already tells you that reading has to be cheap.

**3. The interface.** Which requests are there? `POST /photos`, `GET /feed`. What goes in, what comes out?

**4. The data.** What do you store, and how do you look it up? The most common question decides on the keys and indexes.

**5. The simple drawing.** Start with this, always:

```text
app ---> server ---> database
            |
            +------> file storage
```

**6. Find what breaks first**, and fix only that.

## The building blocks

- **Cache**: keeps frequent answers close by. The price: they can be out of date.
- **Load balancer**: spreads requests over several servers. For that, the servers must not remember anything themselves.
- **Read copies** of the database: more reading, but the copies lag a little behind.
- **Splitting the data** over several databases by a key. The price: questions that need all of them get hard.
- **Queue**: slow work, such as resizing photos, happens later. The user doesn't wait, and a short rush is no problem.
- **CDN**: copies of files near the user.

Each one solves **one** problem and brings a new one. Name both.

## What if something fails?

Go through the drawing and take each part away in turn. What does the user notice? What happens if a request arrives twice? A *key* that the sender includes with the request lets you recognise the second one and not charge anyone twice.

## How to talk about it

"I'd choose A over B, because reading matters more here. If we had more writes, I'd change my mind." One sentence like that is worth more than five product names.

## Common mistakes

- Drawing boxes before you know the requirements.
- Designing for a billion users when there are a thousand.
- Naming tools without saying what problem they solve.
- Forgetting how you'd notice that something is broken: numbers, logs, alarms.

## Read more

- [System Design Primer](https://github.com/donnemartin/system-design-primer)
