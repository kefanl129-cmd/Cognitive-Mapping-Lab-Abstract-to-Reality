const $=id=>document.getElementById(id),clamp=x=>Math.max(0,Math.min(1,x));
const stages=[
  ['战区形成','日军企图沿津浦线南北对进，徐州成为全局枢纽。'],
  ['临沂阻击','庞炳勋部与张自忠部在临沂方向阻击第五师团，东侧协同受阻。'],
  ['滕县保卫','王铭章率第122师等部坚守滕县，迟滞第十师团南下。'],
  ['孤军深入','濑谷支队推进台儿庄，敌方南北线与东侧支援仍未形成充分合力。'],
  ['台儿庄拉锯','孙连仲第二集团军正面固守，城内外反复争夺，进攻动能持续耗散。'],
  ['反包围反击','汤恩伯军团侧后机动与正面守军反击形成反闭包，日军撤退。']
];
let phase=0,run=true,tick=0,p={couple:.82,attrition:.36,mobility:.42};
function size(canvas){const r=canvas.getBoundingClientRect(),d=devicePixelRatio||1;canvas.width=r.width*d;canvas.height=r.height*d;const c=canvas.getContext('2d');c.setTransform(d,0,0,d,0,0);return[c,r.width,r.height]}
function arrow(c,a,b,color,width=3,dash=[]){c.save();c.strokeStyle=color;c.fillStyle=color;c.lineWidth=width;c.setLineDash(dash);c.beginPath();c.moveTo(...a);c.lineTo(...b);c.stroke();c.setLineDash([]);const q=Math.atan2(b[1]-a[1],b[0]-a[0]);c.beginPath();c.moveTo(...b);c.lineTo(b[0]-10*Math.cos(q-.45),b[1]-10*Math.sin(q-.45));c.lineTo(b[0]-10*Math.cos(q+.45),b[1]-10*Math.sin(q+.45));c.closePath();c.fill();c.restore()}
function node(c,x,y,label,color,r=10){c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=color;c.shadowColor=color;c.shadowBlur=12;c.fill();c.shadowBlur=0;c.fillStyle='#e9f0f6';c.font='12px Microsoft YaHei';c.fillText(label,x+14,y+4)}
function draw(){const[c,w,h]=size($('map')),sx=w/760,sy=h/620,pt=(x,y)=>[x*sx,y*sy],cn='#56d7c5',jp='#f06b64',gold='#e6b85c',muted='#557086';c.fillStyle='#08131f';c.fillRect(0,0,w,h);c.strokeStyle='#193149';c.lineWidth=1;for(let i=1;i<8;i++){c.beginPath();c.moveTo(i*w/8,0);c.lineTo(i*w/8,h);c.stroke()}for(let i=1;i<7;i++){c.beginPath();c.moveTo(0,i*h/7);c.lineTo(w,i*h/7);c.stroke()}
  const city={济南:pt(410,45),临沂:pt(610,170),滕县:pt(390,235),枣庄:pt(430,300),台儿庄:pt(485,390),徐州:pt(390,485),蚌埠:pt(370,590),淮河:pt(270,555)};
  c.strokeStyle=gold;c.lineWidth=5;c.beginPath();['济南','滕县','枣庄','台儿庄','徐州','蚌埠'].forEach((n,i)=>i?c.lineTo(...city[n]):c.moveTo(...city[n]));c.stroke();c.fillStyle=gold;c.font='11px Microsoft YaHei';c.fillText('津浦铁路 / 南北耦合信道',city.滕县[0]-165,city.滕县[1]-10);
  c.strokeStyle='#4386a5';c.lineWidth=4;c.beginPath();c.moveTo(...pt(700,110));c.lineTo(...city.临沂);c.lineTo(...city.台儿庄);c.stroke();
  Object.entries(city).forEach(([n,v])=>node(c,v[0],v[1],n,n==='台儿庄'?gold:muted,n==='台儿庄'?14:8));
  arrow(c,city.济南,city.滕县,jp,5);if(phase>=2)arrow(c,city.滕县,city.台儿庄,jp,5);if(phase>=1)arrow(c,pt(705,105),city.临沂,jp,5);if(phase>=3)arrow(c,city.临沂,pt(535,300),jp,3,[8,7]);
  if(phase>=1){arrow(c,pt(655,265),city.临沂,cn,4);arrow(c,pt(540,205),city.临沂,cn,4)}
  if(phase>=2){c.strokeStyle=cn;c.lineWidth=6;c.beginPath();c.arc(...city.滕县,28+5*Math.sin(tick*.1),0,7);c.stroke();c.fillStyle=cn;c.fillText('第122师等部迟滞',city.滕县[0]+36,city.滕县[1]+25)}
  if(phase>=4){c.strokeStyle=cn;c.lineWidth=7;c.beginPath();c.arc(...city.台儿庄,40,Math.PI*.15,Math.PI*1.85);c.stroke();c.fillStyle=cn;c.fillText('第二集团军正面固守',city.台儿庄[0]-165,city.台儿庄[1]+50)}
  if(phase>=5){arrow(c,pt(245,320),pt(440,365),cn,6);arrow(c,pt(600,475),pt(520,410),cn,5);c.strokeStyle='#ffe19b';c.lineWidth=4;c.setLineDash([7,5]);c.beginPath();c.ellipse(...city.台儿庄,92,65,0,0,7);c.stroke();c.setLineDash([]);c.fillStyle='#ffe19b';c.fillText('反闭包 Γ',city.台儿庄[0]+70,city.台儿庄[1]-68)}
  const cut=phase>=1?1-Math.min(.92,p.attrition+.12*phase):p.couple,kin=clamp(.96-phase*p.attrition*.17),closure=clamp((phase-2)*.18*p.mobility+(1-cut)*.35),pressure=clamp(.72+kin*.25-closure*.7);$('mCouple').textContent=cut.toFixed(2);$('mKinetic').textContent=kin.toFixed(2);$('mClosure').textContent=closure.toFixed(2);$('mPressure').textContent=pressure.toFixed(2);
  c.fillStyle='#9ab0c2';c.font='12px Microsoft YaHei';const lens=$('lens').value;c.fillText(lens==='system'?'A/B 模块：铁路耦合、隔离、耗散与重组':lens==='closure'?'闭包 Γ：切断协同 → 诱敌深入 → 正面钉住 → 侧后闭合':'1938 徐州会战北部战区结构示意（非精确军事地图）',12,20)
}
function renderUI(){$('phase').value=phase;$('phaseLabel').textContent=stages[phase][0];$('timeline').innerHTML=stages.map((s,i)=>`<div class="stage ${i===phase?'active':''}"><b>${i+1}. ${s[0]}</b><br><small>${s[1]}</small></div>`).join('');draw()}
$('play').onclick=()=>{run=!run;$('play').textContent=run?'暂停':'播放';$('runState').textContent=run?'● 动态演化中':'Ⅱ 已暂停'};$('next').onclick=()=>{phase=(phase+1)%6;renderUI()};$('reset').onclick=()=>{phase=0;renderUI()};$('phase').oninput=e=>{phase=+e.target.value;renderUI()};$('lens').onchange=draw;[['couple','couple'],['attrition','attrition'],['mobility','mobility']].forEach(([id,k])=>$(id).oninput=e=>{p[k]=+e.target.value;$(id+'Label').textContent=p[k].toFixed(2);draw()});window.onresize=draw;renderUI();setInterval(()=>{tick++;if(run&&tick%4===0){phase=(phase+1)%6;renderUI()}else draw()},450);