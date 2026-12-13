// Dependency-free smoke test of the generated script. No browser layout assertions.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const vm = require('node:vm');
class Element {
  children = [];
  append(e) { this.children.push(e); }
  replaceChildren() { this.children = []; }
}
const n = {};
const document = {
  getElementById: id => n[id] ??= new Element(),
  createElement: () => new Element()
};
const html = fs.readFileSync(__dirname+'/../web/AgentProbe.html','utf8');
const script = html.split('<script>')[1].split('</script>')[0];
vm.runInNewContext(script, {document, location:{hash:'#continuity'}});
async function check() {
  assert.equal(n.tabs.children.length,9);
  assert.match(n.cards.innerHTML,/20 \/ 20/);
  assert.match(n.cards.innerHTML,/6 \/ 20/);
  assert.match(n.cards.innerHTML,/请求人工接管/);
  for (let i=0;i<9;i++) {
    n.tabs.children[i].onclick();
    for (const value of [0,1]) {
      n.variant.onchange({target:{value}});
      assert.equal(n.cards.innerHTML.split('<article>').length,3);
    }
  }
  assert.match(n.cards.innerHTML,/首次归因错误/);
  assert.match(n.cards.innerHTML,/0.265995/);
  const read = file => fs.readFileSync(__dirname+'/../examples/'+file,'utf8');
  async function load(...texts) {
    await n.files.onchange({target:{files:texts.map(s=>({text:async()=>s}))}});
  }
  await load(read('demo.jsonl'));
  assert.match(n.msg.innerHTML,/24 条/);
  await load(read('research-demo.jsonl'));
  assert.match(n.msg.innerHTML,/12 条/);
  assert.match(n.cards.innerHTML,/功能正确但重复实现/);
  n.pick0.onchange({target:{value:1}});
  const row = JSON.parse(read('research-demo.jsonl').split('\n')[0]);
  row.final.source = row.model = '<img src=x>';
  await load(JSON.stringify(row));
  assert.doesNotMatch(n.cards.innerHTML,/<img/);
  await load('invalid');
  assert.match(n.msg.textContent,/导入失败/);
  n.reset.onclick();
  assert.match(n.msg.innerHTML,/36 条/);
  console.log('Viewer passed: 9 pairs, both variants, import, escaping and reset');
}
check().catch(e=>{console.error(e.message.slice(0,300));process.exitCode=1});
