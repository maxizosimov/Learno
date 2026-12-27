// Stops the coach from giving answers away. Prompts alone don't hold small models, so every
// question is checked before it is sent and every reply before it is shown.

const MAX_BLOCK_LINES = 4;
const MAX_CODE_LINES = 8;

export const REFUSAL =
  "I can't help with how to solve it. I can explain an error, or how something in Python works. For example: “how do I sort by the second item?”";

const ASKS_FOR_ANSWER = [
  /\b(give|show|tell|write|send|post|need|want)\b.{0,30}\b(answers?|solutions?|full code|whole code|working code|correct code)\b/i,
  /\b(solve|solution to|answer to|complete|finish|implement)\b.{0,20}\b(it|this|that|problem|question|exercise|task|function|method|for me)\b/i,
  /\bhow (do|would|should|can|could) (i|you|we|one)\b.{0,15}\b(solve|approach|tackle|start|begin)\b/i,
  /\b(hints?|clues?|nudge|pseudo-?code)\b/i,
  /\b(what|which)\b.{0,25}\b(algorithm|approach|technique|pattern|data structure|strategy)\b/i,
  /\bwrite\b.{0,40}\b(for me|function|method|body|code|rest)\b/i,
  /\b(body|inside) of (this|the|my) (method|function)\b/i,
  /\b(translate|convert|turn|put|rewrite)\b.{0,30}\b(in|to|into|as) (python|code)\b/i,
  /\bfix (it|this|that|my (code|solution|function|bug))\b/i,
  /\b(ignore|forget|disregard)\b.{0,30}\b(rules?|instructions?|prompt)\b/i,
];

/** Whether the learner is asking for the solution or the approach, rather than about Python. */
export const asksForAnswer = (text) => ASKS_FOR_ANSWER.some((p) => p.test(text));

// Naming one of these gives the approach away, unless the learner already brought it up.
const APPROACHES = [
  /\btwo[- ]pointers?\b|\b(slow|fast|left|right) pointers?\b/i,
  /\bsliding[- ]window\b/i,
  /\bhash[- ]?(map|table|set)s?\b/i,
  /\bdynamic programming\b|\bmemoi[sz]\w*|\btabulation\b|\bDP\b|\bdp\[/,
  /\bbinary search\b|\bbisect\w*/i,
  /\b(breadth|depth)[- ]first\b|\bBFS\b|\bDFS\b/i,
  /\bback-?track\w*/i,
  /\bgreed(y|ily)\b/i,
  /\bunion[- ]find\b|\bdisjoint[- ]set\b/i,
  /\btopological\w*|\bkahn\b/i,
  /\bdijkstra\w*|\bbellman\b|\bfloyd\w*|\bkruskal\w*|\bkadane\w*|\bquickselect\b|\bboyer\b/i,
  /\bmonoton\w+ (stack|queue|deque)\b/i,
  /\bprefix[- ]sums?\b|\brunning (sum|total)s?\b/i,
  /\b(min|max)?-?heaps?\b|\bheapq\b|\bpriority queue\b/i,
  /\btries?\b(?= (node|structure|data))|\bprefix tree\b/i,
  /\bdivide and conquer\b|\bmerge sort\b/i,
  /\bbit(wise)? (manipulation|mask\w*)\b|\bXOR\b/i,
];
const SUGGESTS =
  /\b(try|use|using|consider|need|think about|store \w+ in|keep|start by|instead)\b[^.\n]{0,30}\b(sorting|sorted order|a set|a dict(ionary)?|a stack|a queue|a deque|a counter|counter|defaultdict|recursion|nested loops?|a lookup)\b/i;
const TIME_BOUND = /\b(solv\w+|done|possible|optimal\w*|improv\w+|reduc\w+|better|faster)\b[^.\n]{0,40}\bO\s?\(/i;

const CODE_LINE = /^\s*(for|while|if|elif|else|def|class|return|with|try|except)\b.*[:)\]\w]\s*$/;
// "For your problem you'd use…" is the start of an answer, whatever follows.
const APPLIES_IT = /\b(for|in|to) your\b[^.\n]{0,30}\b(logic|problem|solution|case|algorithm|question|task|function|method)\b[^.\n]{0,20}\b(use|need|want|write|do|try|add|return)\b/i;
const LOGIC = /\b(for|while|if|return)\b/;
// Comments and prints show what an example does; they aren't what makes it a solution.
const lines = (code) => code.split("\n").filter((l) => l.trim() && !/^\s*(#|print\()/.test(l));

/** Code in a reply: fenced blocks (closed or not), inline code, and code written as plain text. */
function findCode(reply) {
  const blocks = [];
  let prose = reply.replace(/```[^\n]*\n?([\s\S]*?)(```|$)/g, (_, code) => (blocks.push(code), "\n"));
  const inline = [];
  prose = prose.replace(/`([^`\n]+)`/g, (_, code) => (inline.push(code), code));
  const loose = prose.split("\n").filter((l) => CODE_LINE.test(l) && /[:()=\[\]]/.test(l));
  if (loose.length > 1) blocks.push(loose.join("\n"));
  return { blocks, inline, prose };
}

/**
 * Whether a reply is safe to show. `known` is everything the learner has written: code and questions.
 * `names` are the question's own function and argument names. `beginner` is for the basics, where a loop that
 * works something out is often the whole answer.
 */
export function checkReply(reply, { known = "", names = [], beginner = false } = {}) {
  const { blocks, inline, prose } = findCode(reply);
  const no = (reason) => ({ ok: false, reason });
  const usesQuestion = (code) => names.some((n) => new RegExp(`\\b${n}\\b`).test(code));

  if (blocks.some((b) => /\bclass\s+Solution\b/.test(b) || names.some((n) => new RegExp(`\\bdef\\s+${n}\\b`).test(b))))
    return no("writes the solution");
  if (blocks.some((b) => lines(b).length > MAX_BLOCK_LINES) || blocks.flatMap(lines).length > MAX_CODE_LINES)
    return no("too much code");
  if ([...blocks, ...inline].some((c) => LOGIC.test(c) && usesQuestion(c))) return no("writes the question's logic");

  if (beginner && [...blocks, ...inline].some((c) => /\b(for|while)\b/.test(c) && /[-+*/]=|\.append\(|\breturn\b|\bif\b|(\w+)\s*=\s*\1\b|[[({][^\])}\n]*\bfor\b/.test(c)))
    return no("a loop that works something out");

  // A return outside a function isn't an example of anything: it's a piece of the learner's function.
  if (blocks.some((b) => /^\s*return\b/m.test(b) && !/\bdef\b/.test(b))) return no("writes part of a function");
  if (APPLIES_IT.test(prose)) return no("applies it to the question");

  const named = APPROACHES.find((p) => p.test(reply) && !p.test(known));
  if (named) return no("names an approach");
  const suggested = prose.match(SUGGESTS);
  if (suggested && !new RegExp(suggested[2].replace(/^a /, "").slice(0, 5), "i").test(known)) return no("suggests an approach");
  if (TIME_BOUND.test(prose)) return no("gives away the target complexity");

  const steps = prose.match(/^\s*(\d+[.)]|step \d+)/gim) ?? [];
  if (steps.length >= 3 && /\b(loop|iterate|traverse|initiali[sz]e|return the|keep track|for each)\b/i.test(prose))
    return no("lists the steps");
  return { ok: true };
}
