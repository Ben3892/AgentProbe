// Exercise the generated page without network access or a browser dependency.
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const html = fs.readFileSync(__dirname + "/../web/reviews.html", "utf8");
const elements = new Map();
class Element {
  value = "";
  checked = false;
  set innerHTML(value) {
    for (const match of (this.content || "").matchAll(/\bid="([^"]+)"/g)) {
      elements.delete(match[1]);
    }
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
const document = {getElementById:id=>elements.get(id) || null, createElement:()=>new Element()};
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
  assert.equal(get("weights").hidden, !m.weights);
  if (m.weights) assert.equal(get("weights").href, "https://huggingface.co/" + m.weights);
  else assert.equal(get("weights").href, undefined);
  assert.equal(get("guide").hidden, !m.guide);
  assert.equal(get("dimensions").hidden, !m.ability.count);
  assert.ok(get("coverage").innerHTML.includes("样本与偏差"));
  if (m.coverage.votes_gap_min > 0) assert.ok(get("coverage").innerHTML.includes("差 " + m.coverage.votes_gap_min + " 票"));
  else assert.ok(get("coverage").innerHTML.includes("已达 30 票初评门槛"));
  if (m.coverage.concentrated) assert.ok(get("coverage").innerHTML.includes("covWarn"));
  const stats = get("stats").innerHTML;
  if (m.ability.level) {
    assert.ok(get("profile").innerHTML.includes("<strong>"+m.ability.level+"</strong>"));
    get("support").onclick();
    assert.equal(count(),m.ability.support);
    assert.ok(!get("caseFilter").hidden);
    get("caseFilter").onclick();
    for (const [key, counts] of Object.entries(m.ability.facets)) {
      const expected = Object.values(counts).reduce((a,b)=>a+b,0);
      if(!expected) continue;
      get("axis-"+key).onclick();
      assert.equal(count(),expected);
      assert.equal(get("axis-"+key)["aria-pressed"],"true");
      get("btn-negative").onclick();
      assert.equal(count(),m.reviews.filter(r=>r.case?.facets[key]&&r.verdict==="negative").length);
      get("axis-"+key).onclick();
      assert.equal(count(), m.reviews.length);
    }
    assert.equal(get("stats").innerHTML,stats);
  } else assert.ok(get("profile").innerHTML.includes("证据不足"));
  if (m.guide) {
    assert.ok(get("matrix").innerHTML.includes("#"+m.id));
    assert.ok(get("guide").innerHTML.includes(m.guide.role));
    for (const example of [m.guide.success,m.guide.limit]) {
      assert.ok(get("guide").innerHTML.includes(example.url));
      assert.ok(get("matrix").innerHTML.includes(example.url));
      assert.ok(m.reviews.some(r=>r.author===example.author && r.url===example.url));
    }
  } else assert.equal(get("guide").innerHTML, "");
  assert.equal(count(), m.reviews.length);
  assert.ok(get("stats").innerHTML.includes(m.all.label));
  if (m.all.n < 30) assert.doesNotMatch(get("stats").innerHTML, /\d%/);
  for (const r of m.reviews) assert.ok(get("feed").innerHTML.includes(r.url));
  for (const verdict of ["positive","negative","mixed","unverified"]) {
    get("btn-"+verdict).onclick();
    assert.equal(count(), m.all[verdict]);
  }
  get("btn-all").onclick();
  get("source").value = "Hugging Face";
  get("source").onchange();
  assert.equal(count(), m.reviews.filter(r => r.platform==="Hugging Face").length);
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
get("modelSearch").value = "qwen4 35B";
get("modelSearch").oninput();
assert.match(get("nav").innerHTML, /Qwen4-35B-A3B/);
assert.doesNotMatch(get("picker").innerHTML, /Opus/);
get("modelSearch").value = "nothing-does-match";
get("modelSearch").oninput();
assert.equal(get("picker").disabled, true);
get("modelSearch").value = "";
get("weightOnly").checked = true;
get("weightOnly").onchange();
assert.equal((get("nav").innerHTML.match(/class="model"/g) || []).length, models.filter(m=>m.weights).length);
location.hash = "#gpt-6-3-astra";
window.hashchange();
assert.equal(get("weightOnly").checked, false);
assert.equal(get("picker").value, "gpt-6-3-astra");
location.hash = "#glm-5-4";
window.hashchange();
const compare = get("feed").innerHTML.match(/<details class="compare">[\s\S]*?<\/details>/)?.[0] || "";
assert.match(compare, /同帖对照 · 另 2 个版本/);
assert.match(compare, /Kimi K3.1 Pro/);
assert.match(compare, /DeepSeek V4.1 Flash 1017/);
assert.doesNotMatch(compare, /DeepSeek V4.1 Flash 1214/);
assert.equal(vm.runInContext('esc("<>&")',ctx),"&lt;&gt;&amp;");
