// Exercise the generated page without network access or a browser dependency.
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const html = fs.readFileSync(__dirname + "/../web/reviews.html", "utf8");
const elements = new Map();
class Element {
  set innerHTML(value) {
    this.content = value;
    for (const match of value.matchAll(/\bid="([^"]+)"/g)) {
      elements.set(match[1], new Element());
    }
  }
  get innerHTML() { return this.content; }
  append(node) { elements.set(node.id, node); }
  setAttribute(key, value) { this[key] = value; }
  removeAttribute(key) { delete this[key]; }
}
new Element().innerHTML = html.split("<script>")[0];
const get = id => {
  assert.ok(elements.has(id), "missing element " + id);
  return elements.get(id);
};
const document = {getElementById:get, createElement:()=>new Element()};
const location = {hash:"#unknown"};
const window = {addEventListener(event, handler) { this[event] = handler; }};
const ctx = vm.createContext({document, location, window});
vm.runInContext(html.split("<script>")[1].split("</script>")[0], ctx);
const models = vm.runInContext("data.models",ctx);
const count = () => (get("feed").innerHTML.match(/<article>/g) || []).length;
assert.equal(get("name").textContent, models[0].name);
for (const m of models) {
  location.hash = "#" + m.id;
  window.hashchange();
  assert.equal(get("picker").value, m.id);
  assert.equal(count(), m.reviews.length);
  assert.ok(get("stats").innerHTML.includes(m.all.label));
  if (!m.all.n && !m.recent.n) assert.doesNotMatch(get("stats").innerHTML, /\d%/);
  for (const r of m.reviews) assert.ok(get("feed").innerHTML.includes(r.url));
  for (const verdict of ["positive","negative","mixed","unverified"]) {
    get("btn-"+verdict).onclick();
    assert.equal(count(), m.all[verdict]);
  }
  get("btn-all").onclick();
  get("source").value = "Reddit";
  get("source").onchange();
  get("period").value = "recent";
  get("period").onchange();
  assert.equal(count(), m.reviews.filter(r => r.platform==="Reddit" && r.recent).length);
  get("query").value = "impossible-search-text-98765";
  get("query").oninput();
  assert.equal(count(),0);
  get("clear").onclick();
  assert.equal(count(),m.reviews.length);
  if (m.reviews.length) {
    get("query").value = m.reviews[0].author.toUpperCase();
    get("query").oninput();
    assert.ok(count() > 0);
  }
}
assert.equal(vm.runInContext('esc("<>&")',ctx),"&lt;&gt;&amp;");
