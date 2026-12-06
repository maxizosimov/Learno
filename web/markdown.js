// Markdown to safe HTML. Coach replies come from a model, so they must be sanitized.
// Images and forms are dropped so a reply can't make the page load or submit anything.
export function renderMarkdown(text) {
  return DOMPurify.sanitize(marked.parse(text), {
    USE_PROFILES: { html: true },
    FORBID_TAGS: ["img", "picture", "source", "audio", "video", "form", "input", "button", "style"],
    FORBID_ATTR: ["style", "id", "class"],
  });
}
