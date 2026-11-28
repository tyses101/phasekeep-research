(() => {
 const $=s=>document.querySelector(s), val=id=>Number($('#'+id).value), set=(id,text)=>{$('#'+id).textContent=text;};
 const attr=(id,k,v)=>$('#'+id).setAttribute(k,String(v));
 const plot=(fn,max)=>Array.from({length:181},(_,i)=>{const x=i*max/180;return (i?'L':'M')+(40+490*i/180).toFixed(2)+' '+(135-120*fn(x)).toFixed(2);}).join(' ');
 function polarization(){
  const i=val('pol-incident'),a=val('pol-angle'),intensity=val('pol-intensity');
  const p=PhaseKeepPhysics.polarization(i,a,intensity),r=i*Math.PI/180,t=a*Math.PI/180;
  set('pol-incident-value',i+'°');set('pol-angle-value',a+'°');set('pol-intensity-value',intensity.toFixed(2));
  set('pol-transmitted',p.transmitted.toFixed(3));set('pol-probability',(100*p.probability).toFixed(1)+'%');
  set('pol-component-values',`Normalized field components: H = ${p.horizontal.toFixed(3)}, V = ${p.vertical.toFixed(3)}. Cyan: incident field. Violet: analyzer axis.`);
  const x=110+65*Math.sqrt(intensity)*Math.cos(r),y=90-65*Math.sqrt(intensity)*Math.sin(r);
  attr('pol-vector','x2',x);attr('pol-vector','y2',y);attr('pol-components','d',`M110 90H${x}V${y}H110`);
  for(const [k,v] of Object.entries({x1:110-65*Math.cos(t),y1:90+65*Math.sin(t),x2:110+65*Math.cos(t),y2:90-65*Math.sin(t)}))attr('pol-analyzer',k,v);
  attr('pol-input-bar','width',270*intensity);attr('pol-bar','width',270*p.transmitted);
  attr('pol-curve','d',plot(angle=>PhaseKeepPhysics.polarization(i,angle,intensity).transmitted,180));
  attr('pol-dot','cx',40+490*a/180);attr('pol-dot','cy',135-120*p.transmitted);
 }
 for(const id of ['pol-incident','pol-angle','pol-intensity'])$('#'+id).addEventListener('input',polarization);
 $('#pol-reset').addEventListener('click',()=>{$('#pol-incident').value='0';$('#pol-angle').value='45';$('#pol-intensity').value='1';polarization();});
 function interference(){const phase=val('mzi-phase'),p=PhaseKeepPhysics.interference(phase);set('mzi-phase-value',phase+'°');set('mzi-phase-diagram','Phase '+phase+'°');set('mzi-p0',(100*p.p0).toFixed(1)+'%');set('mzi-p1',(100*p.p1).toFixed(1)+'%');set('mzi-total',(p.p0+p.p1).toFixed(3));for(const n of [0,1]){attr('mzi-d'+n,'width',100*p['p'+n]);attr('mzi-dot'+n,'cx',40+490*phase/360);attr('mzi-dot'+n,'cy',135-120*p['p'+n]);}}
 for(const n of [0,1])attr('mzi-curve'+n,'d',plot(angle=>PhaseKeepPhysics.interference(angle)['p'+n],360));
 let timer=null;const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 function stop(){clearInterval(timer);timer=null;set('mzi-play','Animate phase');set('motion-status',reduced.matches?'Reduced motion is enabled. Use the phase slider.':'Animation is off. The slider always works.');}
 function motionPolicy(){stop();$('#mzi-play').disabled=reduced.matches;}
 $('#mzi-play').addEventListener('click',()=>{if(timer){stop();return;}if(reduced.matches)return;set('mzi-play','Pause animation');set('motion-status','Phase is sweeping at 20 degrees per second.');timer=setInterval(()=>{$('#mzi-phase').value=(val('mzi-phase')+2)%360;interference();},100);});
 $('#mzi-phase').addEventListener('input',()=>{stop();interference();});
 $('#mzi-reset').addEventListener('click',()=>{stop();$('#mzi-phase').value='0';interference();});
 reduced.addEventListener('change',motionPolicy);document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});document.addEventListener('reader-route',e=>{if(e.detail.active!=='lab-interference')stop();});
 polarization();interference();motionPolicy();
})();
