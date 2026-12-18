const $=id=>document.getElementById(id)
const repo='https://github.com/hneklawi-afk/hneklawi-afk.github.io/'
const local=location.hostname==='127.0.0.1' && location.port==='8765'
const kinds=['Band','Drivers','Cups','Board']
const reasons=[['crack','dent','fit'],['coil fault','distortion'],['split pad','poor seal'],['power fault','bad connector'],['pairing failed','channel imbalance','silent microphone']]
for(const k of [...kinds,'Assembly']){
 $('settings').insertAdjacentHTML('beforeend',`<label>${k} defect % <input type="number" min="0" max="100" value="${k==='Assembly'?8:9}" id="${k}"></label>`)
}
$('mode').textContent=local?'L01 / Python • local HMI':'L01 / Browser demo • JavaScript simulation'
if(!local){$('trace').href='evidence/trace.json';$('trace').textContent='Download recorded Python trace'}
let s,seed,config,idle
function reset(c){
 config=c;seed=c.seed;idle=0
 s={state:'Standby',alarm:'',target:c.target,temperature:22,planned:0,run:0,assembled:0,finished:0,components:0,rejected:0,scrap:0,capacity:5,levels:Object.fromEntries(kinds.map(k=>[k,0])),events:['Ready for production'],telemetry:'Demo • offline'}
}
function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function log(t){s.events.unshift(s.planned+' s   '+t);s.events.length=Math.min(60,s.events.length)}
function defect(i){return reasons[i][Math.floor(random()*reasons[i].length)]}
function tick(){
 const running=s.state==='Productive'
 s.temperature+=((running?64:22)-s.temperature)*.08
 if(!s.active)return
 s.planned++
 if(!running)return
 s.run++;idle++
 kinds.forEach((k,i)=>{
  if(s.levels[k]>=5)return
  s.components++
  if(random()<config.rates[k]){s.rejected++;log('C'+s.components+' '+k+' rejected / '+defect(i))}
  else s.levels[k]++
 })
 if(kinds.every(k=>s.levels[k])){
  kinds.forEach(k=>s.levels[k]--);s.assembled++
  if(random()<config.assembly){s.scrap++;log('H'+s.assembled+' rejected / '+defect(4))}
  else{s.finished++;idle=0;log('H'+s.assembled+' packed')}
 }
 if(s.finished===s.target){s.active=false;s.state='Standby';log('Target reached')}
 if(idle>=100){s.alarm='No output for 100 cycles';s.state='Unscheduled Downtime';idle=0;log(s.alarm)}
}
function settings(action){
 const c={action,target:+$('target').value,seed:+$('seed').value,rates:Object.fromEntries(kinds.map(k=>[k,+$(k).value/100])),assembly:+$('Assembly').value/100}
 if(action==='reset'&&(!Number.isSafeInteger(c.seed)||![...document.querySelectorAll('input')].every(i=>i.value!==''&&i.checkValidity())))throw Error('Check target, seed and percentages')
 return c
}
function demo(c){
 if(s.alarm&&c.action!=='clear')throw Error('Clear the fault first')
 switch(c.action){
 case 'reset':return reset(c)
 case 'start':if(s.finished>=s.target)throw Error('Reset for a new batch');s.active=true;s.state='Productive';break
 case 'stop':s.state='Standby';break
 case 'fault':s.alarm='Feed drive jam';s.state='Unscheduled Downtime';break
 case 'clear':if(!s.alarm)return;s.alarm='';s.state='Standby'
 }
 log(s.alarm||s.state)
}
function render(){ observeLine(s);
 document.querySelector('.factory').classList.toggle('on',s.state==='Productive');document.querySelector('.plant').classList.toggle('on',s.state==='Productive')
 $('state').textContent=s.state;$('temp').textContent=s.temperature.toFixed(1)+' °C'
 $('alarm').textContent=s.alarm;$('count').textContent=s.finished+' / '+s.target+' packed'
 $('progress').max=s.target;$('progress').value=s.finished
 $('feeds').innerHTML=kinds.map(k=>`<div class="feed"><strong>${k}</strong><i class="rail"></i>QC → <b>${s.levels[k]}/${s.capacity}</b></div>`).join('')
 $('assembled').textContent=s.assembled+' built';$('scrap').textContent=s.scrap+' rejected';$('packed').textContent=s.finished+' good'
 const a=s.run/(s.planned||1),p=s.assembled/(s.run||1),q=s.finished/(s.assembled||1)
 $('stats').innerHTML=['Parts made','Parts rejected','Availability','Performance','Quality','OEE'].map((k,i)=>`<div>${k}<b>${[s.components,s.rejected,...[s.availability??a,s.performance??p,s.quality??q,s.oee??a*p*q].map(n=>(100*n).toFixed(1)+'%')][i]}</b></div>`).join('')
 $('log').textContent=s.events.join('\n');$('telemetry').textContent=s.telemetry
}
let seq=0
async function update(action){
 const id=++seq
 try{
  if(local){
   const response=await fetch('/api',action?{method:'POST',headers:{'X-Line':'1'},body:JSON.stringify(settings(action))}:{})
   const data=await response.json();if(id!==seq)return
   if(data.error)throw Error(data.error)
   s=data
  }else if(action)demo(settings(action));else tick()
  render()
 }catch(e){$('alarm').textContent=e.message;if(local&&e instanceof TypeError){$('state').textContent='Disconnected';document.querySelector('.factory').classList.toggle('on',s.state==='Productive');document.querySelector('.plant').classList.remove('on')}}
}
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>update(b.dataset.c))
if(!local)reset(settings('reset'))
update();setInterval(()=>update(),1000)

