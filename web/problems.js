// Loads problems from web/problems/. The file format is described in the README.
const ROOT = new URL("problems/", import.meta.url);
const DIFFICULTIES = ["Easy", "Medium", "Hard"];
// Topics in study order; the problem picker groups problems under these.
export const CATEGORIES = [
  "Arrays & Hashing",
  "Two Pointers",
  "Sliding Window",
  "Stack",
  "Binary Search",
  "Linked List",
  "Trees",
  "Tries",
  "Heap",
  "Backtracking",
  "Graphs",
  "1-D Dynamic Programming",
  "2-D Dynamic Programming",
  "Greedy",
  "Intervals",
  "Math & Geometry",
  "Bit Manipulation",
];
const topic = (p) => (CATEGORIES.includes(p.category) ? CATEGORIES.indexOf(p.category) : CATEGORIES.length);

async function getText(path) {
  const res = await fetch(new URL(path, ROOT));
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.text();
}

export async function listProblems() {
  const slugs = JSON.parse(await getText("index.json"));
  const problems = await Promise.all(
    slugs.map(async (slug) => ({ slug, ...JSON.parse(await getText(`${slug}/meta.json`)) }))
  );
  return problems.sort(
    (a, b) =>
      topic(a) - topic(b) ||
      DIFFICULTIES.indexOf(a.difficulty) - DIFFICULTIES.indexOf(b.difficulty) ||
      a.title.localeCompare(b.title)
  );
}

export async function getProblem(slug) {
  const [metaText, description, starterCode, testsText] = await Promise.all(
    ["meta.json", "description.md", "starter.py", "tests.json"].map((file) => getText(`${slug}/${file}`))
  );
  return { slug, ...JSON.parse(metaText), description, starterCode, metaText, testsText };
}
