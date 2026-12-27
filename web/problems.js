// Loads problems from web/problems/. The file format is described in the README.
const ROOT = new URL("problems/", import.meta.url);
// The path from first loops to the hardest topics. Each topic only needs what comes before it.
export const STAGES = [
  {
    name: "Python basics",
    about: "Small steps, one idea at a time.",
    topics: [
      "Numbers & Variables", "If Statements", "For Loops", "While Loops", "Strings", "Lists", "Nested Loops",
      "Dictionaries & Sets", "Putting It Together",
    ],
  },
  {
    name: "First interview patterns",
    about: "Loops, lists and dictionaries, used cleverly.",
    topics: ["Arrays & Hashing", "Math & Geometry", "Two Pointers", "Stack", "Sliding Window", "Binary Search"],
  },
  {
    name: "Linked data",
    about: "Classes and recursion first, because lists and trees are built on them.",
    topics: ["Classes", "Linked List", "Recursion", "Trees", "Heap"],
  },
  {
    name: "Searching and choosing",
    about: "Trying options, and knowing which ones to skip.",
    topics: ["Greedy", "Intervals", "Bit Manipulation", "Tries", "Backtracking", "Graphs"],
  },
  {
    name: "Dynamic programming",
    about: "Usually the hardest topic, so it comes last.",
    topics: ["1-D Dynamic Programming", "2-D Dynamic Programming"],
  },
];
export const CATEGORIES = STAGES.flatMap((s) => s.topics);

async function getText(path) {
  const res = await fetch(new URL(path, ROOT));
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.text();
}

/** [{ slug, title, difficulty, category, tags, order }], where `order` sorts a topic from easy to hard. */
export const listProblems = async () => JSON.parse(await getText("index.json"));

export async function getProblem(slug) {
  const [metaText, description, starterCode, testsText] = await Promise.all(
    ["meta.json", "description.md", "starter.py", "tests.json"].map((file) => getText(`${slug}/${file}`))
  );
  return { slug, ...JSON.parse(metaText), description, starterCode, metaText, testsText };
}
