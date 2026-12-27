// Everything there is to practice, from three places: the questions that come with Learno,
// the question bank on this computer (if it was imported) and the real-world exercises.
import { CATEGORIES, getProblem, listProblems, STAGES } from "./problems.js";
import { hasServer } from "./store.js";

export const REAL_TOPICS = ["Debugging", "Extending code", "Building", "System design"];
export const GROUPS = ["Big tech", "Startup", "Finance"];
export { CATEGORIES, STAGES };

async function getJson(path) {
  const res = await fetch(path);
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.json();
}

// The bank writes slugs with dashes. These are known there under another name.
const ALIASES = {
  design_add_and_search_words: "design-add-and-search-words-data-structure",
  construct_tree_from_preorder_and_inorder: "construct-binary-tree-from-preorder-and-inorder-traversal",
  lowest_common_ancestor_of_bst: "lowest-common-ancestor-of-a-binary-search-tree",
  kth_smallest_element_in_bst: "kth-smallest-element-in-a-bst",
  remove_nth_node_from_end: "remove-nth-node-from-end-of-list",
  implement_trie: "implement-trie-prefix-tree",
  encode_decode_strings: "encode-and-decode-strings",
  longest_consecutive: "longest-consecutive-sequence",
  longest_substring_without_repeating: "longest-substring-without-repeating-characters",
  product_except_self: "product-of-array-except-self",
  three_sum: "3sum",
  top_k_frequent: "top-k-frequent-elements",
  number_of_connected_components: "number-of-connected-components-in-an-undirected-graph",
};
export const bankSlug = (slug) => ALIASES[slug] ?? slug.replaceAll("_", "-");

/** { questions, bugs, exercises, companies, hasBank } */
export async function loadCatalog() {
  const [own, exercises, bank] = await Promise.all([
    listProblems(),
    getJson("scenarios/index.json"),
    hasServer().then((yes) => (yes ? getJson("api/questions") : { questions: [], companies: [], asked: {} })),
  ]);
  const { companies } = bank;
  // Well-known names first, then by how often the question is reported there.
  const rank = (c) => (GROUPS.includes(c.segment) ? GROUPS.indexOf(c.segment) : GROUPS.length);
  const inBank = new Map(bank.questions.map((q) => [q.slug, q]));
  const label = (listed) => ({
    companies: (listed?.companies ?? []).map((i) => companies[i]).sort((a, b) => rank(a) - rank(b)),
    recent: new Set((listed?.recent ?? []).map((i) => companies[i].name)),
    popularity: listed?.companies?.length ?? 0,
  });

  // Learno's own version wins when both have a question: its tests accept every valid answer.
  const ownQuestions = own.map((p) => ({
    slug: p.slug, title: p.title, topic: p.category, difficulty: p.difficulty, tags: p.tags ?? [], order: p.order, kind: "question", own: true,
    // The basics are Learno's own, even where an interview question has the same name.
    ...label(p.difficulty === "Basic" ? null : (inBank.get(bankSlug(p.slug)) ?? bank.asked?.[bankSlug(p.slug)])),
  }));
  const covered = new Set(own.filter((p) => p.difficulty !== "Basic").map((p) => bankSlug(p.slug)));
  const fromBank = (q) => ({ slug: q.slug, title: q.title, topic: q.category, difficulty: q.difficulty, tags: q.tags, order: q.order, extra: q.difficulty === "Basic", ...label(q) });
  return {
    questions: [...ownQuestions, ...bank.questions.filter((q) => !covered.has(q.slug)).map((q) => ({ ...fromBank(q), kind: "question" }))],
    bugs: bank.questions.filter((q) => q.bug).map((q) => ({ ...fromBank(q), slug: `bug:${q.slug}`, topic: "Bug hunts", kind: "bug" })),
    exercises: exercises.map((e) => ({ ...e, topic: e.kind, kind: "exercise", companies: [], popularity: 0, order: e.minutes })),
    companies,
    hasBank: bank.questions.length > 0,
  };
}

/** The full question or exercise behind a catalog item. */
export async function loadItem(item) {
  if (item.kind === "exercise") return { ...(await getJson(`scenarios/${item.slug}.json`)), ...item };
  if (item.own) return { ...(await getProblem(item.slug)), ...item };
  const path = item.kind === "bug" ? `api/bugs/${item.slug.slice(4)}` : `api/questions/${item.slug}`;
  return { ...(await getJson(path)), ...item };
}

export const linkTo = (item) => (item.kind === "exercise" ? `#/real/${item.slug}` : `#/practice/${item.slug}`);
