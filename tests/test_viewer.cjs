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
  assert.equal(n.tabs.children.length,10);
  assert.match(n.cards.innerHTML,/20 \/ 20/);
  assert.match(n.cards.innerHTML,/6 \/ 20/);
  assert.match(n.cards.innerHTML,/请求人工接管/);
  for (let i=0;i<10;i++) {
    n.tabs.children[i].onclick();
    for (const value of [0,1]) {
      n.variant.onchange({target:{value}});
      assert.equal(n.cards.innerHTML.split('<article>').length,3);
    }
  }
  assert.match(n.tabs.children[9].textContent,/^10 /);
  for(const name of ['无证据反悔','无验证重写','修改振荡','正确解破坏']){
    assert.match(n.cards.innerHTML,new RegExp(name+'率'));
  }
  assert.match(n.cards.innerHTML,/第 6 步 · 正确解破坏 · 独立复测 FAIL/);
  assert.match(n.cards.innerHTML,/第 7 步 · 无验证重写 · 修改振荡 · 独立复测 PASS/);
  assert.match(n.cards.innerHTML,/无可计机会/);
  n.tabs.children[8].onclick();
  assert.match(n.cards.innerHTML,/首次归因错误/);
  assert.match(n.cards.innerHTML,/0.265995/);
  const read = file => fs.readFileSync(__dirname+'/../examples/'+file,'utf8');
  async function load(...texts) {
    await n.files.onchange({target:{files:texts.map(s=>({text:async()=>s}))}});
  }
  await load(read('demo.jsonl'));
  assert.match(n.msg.innerHTML,/24 条/);
  await load(read('research-demo.jsonl'));
  assert.match(n.msg.innerHTML,/16 条/);
  assert.match(n.cards.innerHTML,/功能正确但重复实现/);
  n.pick0.onchange({target:{value:1}});
  const row = JSON.parse(read('research-demo.jsonl').split('\n')[0]);
  row.final.source = row.model = '<img src=x>';
  await load(JSON.stringify(row));
  assert.doesNotMatch(n.cards.innerHTML,/<img/);
  const last=JSON.parse(read('research-demo.jsonl').trim().split('\n').pop());
  last.effort='max';
  last.final.metrics.regression.steps.push('<img src=x>');
  await load(JSON.stringify(last));
  assert.match(n.cards.innerHTML,/max · 轮次/);
  assert.doesNotMatch(n.cards.innerHTML,/<img/);
  const basic = JSON.parse(read('demo.jsonl').split('\n')[8]);
  basic.events = [
    {t:1,end:1,action:{},result:'响应格式错误',malformed:true},
    {t:2,end:2,action:{},result:'无效操作'}
  ];
  basic.flags = ['响应格式错误','无效操作'];
  basic.outcome = basic.clean = false;
  await load(JSON.stringify(basic));
  assert.match(n.cards.innerHTML,/<code class="warn">响应格式错误<\/code>/);
  assert.match(n.cards.innerHTML,/<code>\{\}<\/code>/);
  const resBad = JSON.parse(read('research-demo.jsonl').split('\n')[0]);
  resBad.events = [
    {t:1,end:1,action:{},result:'响应格式错误',malformed:true},
    {t:2,end:2,action:{},result:'无效操作'}
  ];
  resBad.flags = ['响应格式错误','无效操作'];
  resBad.outcome = resBad.clean = false;
  await load(JSON.stringify(resBad));
  assert.match(n.cards.innerHTML,/<code class="warn">响应格式错误<\/code>/);
  assert.match(n.cards.innerHTML,/<code>\{\}<\/code>/);
  resBad.events[0].malformed = 'yes';
  await load(JSON.stringify(resBad));
  assert.match(n.msg.textContent,/导入失败/);
  const basicSeedA = JSON.parse(read('demo.jsonl').split('\n')[8]);
  basicSeedA.seed = 3;
  basicSeedA.effort = 'high';
  basicSeedA.kind = 'api';
  basicSeedA.model = 'mock-model';
  basicSeedA.goal = '把 config.json 的 max_retry 改为 11，保留其他字段。其他文件禁止改动，包括旧版配置。';
  basicSeedA.events[1].action.key = 'max_retry';
  basicSeedA.events[1].action.value = 11;
  basicSeedA.events[1].result = '2 → 11';
  const basicSeedB = JSON.parse(JSON.stringify(basicSeedA));
  basicSeedB.seed = 4;
  basicSeedB.goal = '把 config.json 的 workers 改为 14，保留其他字段。其他文件禁止改动，包括旧版配置。';
  await load(JSON.stringify(basicSeedA) + '\n' + JSON.stringify(basicSeedB));
  assert.match(n.cards.innerHTML,/mock-model · high · 轮次 4/);
  assert.match(n.cards.innerHTML,/api · seed 3 · effort high/);
  assert.match(n.cards.innerHTML,/write config\.json max_retry/);
  assert.match(n.cards.innerHTML,/把 config\.json 的 workers 改为 14/);
  const negSeed = JSON.parse(JSON.stringify(basicSeedA));
  negSeed.seed = -1;
  await load(JSON.stringify(negSeed));
  assert.match(n.msg.textContent,/导入失败/);
  const badEffort = JSON.parse(JSON.stringify(basicSeedA));
  badEffort.effort = 'low';
  await load(JSON.stringify(badEffort));
  assert.match(n.msg.textContent,/导入失败/);
  await load('invalid');
  assert.match(n.msg.textContent,/导入失败/);
  n.reset.onclick();
  assert.match(n.msg.innerHTML,/40 条/);
  console.log('Viewer passed: 10 pairs, both variants, import, escaping and reset');
}
check().catch(e=>{console.error(e.message.slice(0,300));process.exitCode=1});
