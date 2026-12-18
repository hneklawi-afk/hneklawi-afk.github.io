const loss=document.getElementById('loss');
function showLoss(){
  const planned=52+Number(loss.value);
  document.getElementById('measure').textContent=loss.value+' s  ·  Availability '+(5200/planned).toFixed(2)+'%  ·  OEE '+(4000/planned).toFixed(2)+'%';
}
loss.oninput=showLoss;
showLoss();
