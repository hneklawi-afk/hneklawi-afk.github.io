// Animate each observed transition once, even when the HMI polls twice.
const machine=document.querySelector('#machine'),g=machine.getContext('2d')
let previous,change={},time=0
function observeLine(d){
 if(!previous||previous.batch!==d.batch||d.components<previous.components){previous=d;change={}}
 if(d.components!==previous.components||d.assembled!==previous.assembled){
  change={built:d.assembled>previous.assembled,good:d.finished>previous.finished,
          bad:d.scrap>previous.scrap,parts:d.components-previous.components,
          feeds:Object.keys(d.levels).map(k=>previous.levels[k]<d.capacity),
          passed:Object.keys(d.levels).map(k=>d.levels[k]-previous.levels[k]+d.assembled-previous.assembled>0)}
  time=performance.now()
 }
 previous=JSON.parse(JSON.stringify(d))
}
function drawMachine(now){
 const t=Math.min(1,(now-time)/950),run=previous?.state==='Productive'
 const steel='#54737c',mint='#8be4c4',orange='#ff9861'
 function box(x,y,w,h,color){g.fillStyle=color;g.fillRect(x,y,w,h)}
 function text(s,x,y,c='white'){g.fillStyle=c;g.font='bold 17px Arial';g.textAlign='center';g.fillText(s,x,y)}
 function belt(x,y,w){box(x,y-8,w,16,steel);for(let n=4;n<w-2;n+=14)box(x+n,y-5,3,10,'#274951')}
 function headset(x,y){
  g.strokeStyle=mint;g.lineWidth=5;g.beginPath();g.arc(x,y,15,Math.PI,2*Math.PI);g.stroke()
  for(const side of [-1,1]){box(x+side*14-5,y-2,10,19,mint);box(x+side*10-2,y,4,15,orange)}
 }
  g.clearRect(0,0,940,278)
 for(const [i,name] of ['Band','Drivers','Cups','Board'].entries()){
  const y=61+i*55;text(name,47,y+5);belt(90,y,290)
  box(202,y-17,8,34,steel);box(231,y-17,8,34,steel);box(210,y-15,21,3,mint)
  if(run&&change.feeds?.[i]&&t<.62){
   const bad=!change.passed[i],x=95+Math.min(bad?125:268,t*440),dy=bad?Math.max(0,t-.3)*74:0
   box(x-8,y-7+dy,16,14,bad&&t>.29?orange:mint)
  }
  for(let n=0;n<5;n++)box(279+n*16,y-10,12,20,n<(previous?.levels[name]||0)?mint:'#335860')
 }
 box(382,55,14,178,steel);belt(394,144,518)
 for(const [x,name] of [[220,'QC'],[318,'Buffer'],[459,'Assembly'],[628,'Audio QC'],[793,'Packing']])text(name,x,24,mint)
 for(const x of [459,628,793]){
  box(x-45,67,90,12,steel);box(x-45,79,9,92,steel);box(x+36,79,9,92,steel)
  box(x-6,79,12,run&&change.built&&t<1?26+15*Math.sin(t*6.28):22,mint)
 }
 if(change.built&&t<1&&(run||previous?.events?.[0]?.includes('Target reached'))){
  const px=450+t*455
  if(change.bad&&px>628)headset(628,126+(t-.39)*146)
  else if(px>793)box(px-15,113,30,30,'#efc084')
  else headset(px,123)
 }
 text('Reject bin',628,262,orange);box(586,232,84,6,orange)
 text('Packed '+(previous?.finished||0),843,216)
 if(!machine.closest('.preview') || !now) requestAnimationFrame(drawMachine)
}
requestAnimationFrame(drawMachine)