# Graphs

Things and the connections between them: cities and roads, people and friendships, courses and what they require. A tree is a graph too, just without circles.

## Storing one

For each thing, a list of its neighbours:

```python
roads = [("a", "b"), ("a", "c"), ("b", "d"), ("e", "f")]
near = {}
for x, y in roads:
    near.setdefault(x, []).append(y)
    near.setdefault(y, []).append(x)
print(near["a"])  # ['b', 'c']
```

If a connection only goes one way, leave out the last line. A grid is a graph as well: each cell is connected to the four around it, so you don't have to build anything.

## Going round: visited

Graphs have circles, so without a memory you'd walk forever. **Every** graph search needs a set of what you've already seen.

```python
def reachable(start):
    seen = {start}
    todo = [start]
    while todo:
        place = todo.pop()
        for other in near[place]:
            if other not in seen:
                seen.add(other)
                todo.append(other)
    return seen

print(sorted(reachable("a")))  # ['a', 'b', 'c', 'd']
```

This one goes deep first (DFS), because `pop()` takes the newest. Recursion does the same.

## Shortest way: level by level

Take the **oldest** instead, and the search spreads like ripples in water: first everything 1 step away, then 2 steps, and so on (BFS). So the first time you reach something, you've taken the shortest way.

```python
from collections import deque

def steps(start, goal):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        place = queue.popleft()
        if place == goal:
            return distance[place]
        for other in near[place]:
            if other not in distance:
                distance[other] = distance[place] + 1
                queue.append(other)
    return -1

print(steps("c", "d"))  # 3
print(steps("a", "f"))  # -1
```

## Which one when?

- **Can I get there? What belongs together?** DFS or BFS, both work.
- **The fewest steps**: BFS.
- **Connections with different costs**: Dijkstra. It's BFS with a heap, always going on from the cheapest place so far.
- **What has to come first?** Topological sort: start with everything that needs nothing, tick it off, and see what that frees up. If something is left over, there's a circle.
- **Connections keep being added; are these two together?** Union-find.

## How to recognise it

- "Connected", "reach", "spread", "depends on"
- A grid with land and water, walls or colours
- One state turns into another by small moves, and you want the fewest moves

The last one is easy to miss: the "places" can be words, numbers or lock positions.

## What it costs

`O(places + connections)`: each one is looked at once.

## Common mistakes

- Marking something as seen when you take it *out* of the queue instead of when you put it *in*. Then it's in there many times.
- Starting only once, though the graph has several separate parts. Loop over all places.
- Using `list.pop(0)` as a queue. It's slow, so use `deque`.

## Read more

- [VisuAlgo: DFS and BFS, animated](https://visualgo.net/en/dfsbfs)
- [USACO Guide: graph traversal](https://usaco.guide/silver/graph-traversal)
- [CP-Algorithms: breadth-first search](https://cp-algorithms.com/graph/breadth-first-search.html)
