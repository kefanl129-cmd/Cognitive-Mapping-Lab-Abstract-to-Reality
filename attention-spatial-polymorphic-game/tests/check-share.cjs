// Run from any directory with Node.js. Exercise the actual inline step() with drawing disabled.
const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const html = fs.readFileSync(path.join(__dirname,'../demo/index.html'),'utf8')
const script = html.split('<script>')[1].split('</script>')[0]
const elem = {style:{},appendChild(){},addEventListener(){},insertAdjacentHTML(){}}
const ctx = {assert, console, document:{getElementById:()=>elem,createElement:()=>elem,querySelector:()=>elem},window:{}, setInterval(){}}
vm.runInNewContext(script.replace(/window.onresize=drawAll;init\(\);[\s\S]*/, '') + `
drawAll = log = () => {}
let seed = 19
Math.random = () => (seed = (Math.imul(1664525,seed)+1013904223)>>>0)/4294967296
const baseline = {...cfg}
let active=0,empty=0,zeroWeight=0
for(let trial=0; trial<100; trial++){
  Object.assign(cfg,baseline)
  init()
  for(let t=0;t<100;t++){
    step()
    const total = S.reduce((v,q)=>v+q.share,0)
    for(const q of S){
      assert(Number.isFinite(q.share) && q.share>=0)
      if(!q.alive) assert.equal(q.share,0)
    }
    if(total>0){ assert(Math.abs(total-1)<1e-10); active++ }
    else { if(S.some(q=>q.alive)) zeroWeight++; else empty++; break }
  }
}
Object.assign(cfg,baseline,{p:0})
init()
S[0].cred=0
step()
assert(!S[0].alive && S[0].share===0)
assert(Math.abs(S.reduce((v,q)=>v+q.share,0)-1)<1e-10)
for (const q of S) q.cred=0
step()
assert(S.every(q=>!q.alive && q.share===0))
console.log({active,empty,zeroWeight})
`,ctx)
