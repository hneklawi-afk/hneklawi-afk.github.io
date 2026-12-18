const el=id=>document.getElementById(id);
const c=el('arena').getContext('2d'), mode={selectedIndex:Number(document.body.dataset.version)}, button=el('start');
const keys=new Set(), colors=['#ffdc45','#ff626a'], names=['Yellow','Red'];
const best=[0,0];
let ships, state='loading', last=0, elapsed=0;
const sprites=names.map(name=>{
  const img=new Image();
  img.src='space-battle/assets/spaceship_'+name.toLowerCase()+'.png';
  return img;
});
function reset(){
  ships=[100,740].map(x=>({x,y:250,hp:10,shots:[]}));
  setState('ready');
}
function setState(next){
  if(next==='won')ships.forEach((s,i)=>best[i]=Math.max(best[i],s.hp));
  state=next;
  keys.clear();
  button.textContent={ready:'Start match',playing:'Pause',paused:'Resume',won:'Play again'}[state];
  el('status').textContent=state==='won'?winner()+' Session best remaining HP • Yellow '+best[0]+' / Red '+best[1]+'. Press R to restart.':
    state==='paused'?'Paused. Press Esc to resume.':'Use a keyboard to play. Esc pauses the match.';
  last=performance.now(); elapsed=0;
  draw();
}
function winner(){return (ships[0].hp<=0?'Red':'Yellow')+' wins!'}
function toggle(){
  if(state==='won') reset();
  setState(state==='playing'?'paused':'playing');
}
function fire(i){
  const s=ships[i];
  if(s.shots.length<3)s.shots.push({x:s.x+(i?-20:40),y:s.y+27});
}
window.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||state==='loading')return;
  const k=e.key.toLowerCase();
  if(k==='escape'&&!e.repeat&&['playing','paused'].includes(state))toggle();
  if(k==='r'&&state==='won')toggle();
  if(state!=='playing')return;
  if(k.startsWith('arrow'))e.preventDefault();
  keys.add(k);
  if(!e.repeat&&['q','m'].includes(k))fire(k==='q'?0:1);
});
window.addEventListener('keyup',e=>keys.delete(e.key.toLowerCase()));
window.addEventListener('blur',()=>{if(state==='playing')setState('paused')});
const clamp=(v,min,max)=>Math.max(min,Math.min(v,max));
function tick(){
  ships.forEach((s,i)=>{
    const [l,r,u,d]=i?['arrowleft','arrowright','arrowup','arrowdown']:['a','d','w','s'];
    s.x=clamp(s.x+5*(keys.has(r)-keys.has(l)),i?455:0,i?860:405);
    s.y=clamp(s.y+5*(keys.has(d)-keys.has(u)),0,445);
  });
  ships.forEach((s,i)=>{
    const t=ships[1-i];
    s.shots=s.shots.filter(b=>{
      b.x+=i?-7:7;
      if(b.x<t.x+40&&b.x+10>t.x&&b.y<t.y+55&&b.y+5>t.y){
        t.hp=Math.max(0,t.hp-1);return false;
      }
      return b.x>=-10&&b.x<=900;
    });
  });
  if(ships.some(s=>!s.hp))setState('won');
}
function draw(){
  c.fillStyle=mode.selectedIndex===2?'#0c2a6c':'#040610';c.fillRect(0,0,900,500);
  c.fillStyle='#8893be';
  for(let n=1;n<155;n++)c.fillRect(n*137%900,n*n*17%499,n%3,1.5);
  c.fillStyle='#bebfe0';c.fillRect(445,0,10,500);
  ships.forEach((s,i)=>{
    c.save();c.translate(s.x+20,s.y+27.5);c.rotate(i?-Math.PI/2:Math.PI/2);
    c.drawImage(sprites[i],-27.5,-20,55,40);c.restore();
    c.fillStyle=colors[i];
    for(const b of s.shots)c.fillRect(b.x,b.y,10,5);
    for(let n=0;n<s.hp;n++)c.fillRect(i?862-n*24:20+n*24,21,18,11);
  });
  if(state!=='playing'){
    c.fillStyle='#12162c';c.fillRect(186,187,528,126);
    c.textAlign='center';c.fillStyle='white';c.font='bold 44px system-ui';
    c.fillText(state==='won'?winner():state==='paused'?'Paused':'Space Battle'+(mode.selectedIndex===3?' 2026':''),450,246);
    c.fillStyle='#c9c4ff';c.font='22px monospace';c.fillText(button.textContent+' ↗',450,284);
  }
}
function frame(now){
  if(state==='playing'){
    elapsed+=Math.max(0,Math.min(100,now-last));last=now;
    const step=1000/(mode.selectedIndex===1?120:60);
    while(elapsed>=step&&state==='playing'){elapsed-=step;tick()}
    draw();
  }
  requestAnimationFrame(frame);
}
Promise.all(sprites.map(img=>img.decode())).then(()=>{
  reset();button.disabled=false;button.onclick=toggle;
  el('arena').onclick=()=>{if(state!=='playing')toggle()};
  requestAnimationFrame(frame);
}).catch(()=>el('status').textContent='Ship images unavailable. Reload to try again.');
