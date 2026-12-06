/* Fort Worth UAS Institute — Flight Risk Assessment Tool (sUAS). Data in frat-data.js (generated from tools/frat_data.py).
   Runs entirely in the browser; nothing is sent or stored. */
(function(){
var D=window.FRAT_DATA; if(!D) return;
var S='STOP', LOW=D.low, HIGH=D.high, SECTIONS=D.sections;
function refHtml(r){return r.map(function(x){var p=x.indexOf('Part')===0;var u=p?'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89':'https://www.ecfr.gov/current/title-14/section-'+x;return '<a href="'+u+'" target="_blank" rel="noopener">'+(p?x:'§ '+x)+'</a>'}).join(', ')}
var root=document.getElementById('frat-items'); if(!root) return;
var html='', n=0;
SECTIONS.forEach(function(sec,si){
 html+='<fieldset class="frat-sec" id="sec-'+sec.id+'"><legend><span class="fs-n">'+String(si+1).padStart(2,'0')+'</span>'+sec.title+'<span class="fs-score" data-sec="'+sec.id+'">0</span></legend>';
 sec.items.forEach(function(it,ii){
  n++; var name=sec.id+'-'+ii, v=it.p;
  var badge=v===S?'<span class="pts stop">Stop</span>':'<span class="pts">+'+v+'</span>';
  html+='<div class="frat-q yn" role="radiogroup" aria-labelledby="'+name+'-l"><p class="fq" id="'+name+'-l"><span class="qn">'+n+'</span>'+it.q+(it.r.length?' <span class="fref">'+refHtml(it.r)+'</span>':'')+'</p>'+
   '<div class="fopts"><label class="fopt"><input type="radio" name="'+name+'" value="0"><span class="ftxt">No</span></label>'+
   '<label class="fopt yes"><input type="radio" name="'+name+'" value="1"><span class="ftxt">Yes</span>'+badge+'</label></div></div>';
 });
 html+='</fieldset>';
});
root.innerHTML=html;
var total=n;
function calc(){
 var sum=0,ans=0,stops=[],flags=[],secs={};
 SECTIONS.forEach(function(sec){secs[sec.id]=0;sec.items.forEach(function(it,ii){
  var el=document.querySelector('input[name="'+sec.id+'-'+ii+'"]:checked'); if(!el) return; ans++;
  if(el.value!=='1') return;
  if(it.p===S){stops.push(it);return}
  sum+=it.p; secs[sec.id]+=it.p; if(it.m) flags.push({sec:sec.title,q:it.q,m:it.m,v:it.p});
 })});
 Object.keys(secs).forEach(function(k){document.querySelector('.fs-score[data-sec="'+k+'"]').textContent=secs[k]});
 var lvl,cls,msg;
 if(stops.length){lvl='Do not fly';cls='stop';msg='One or more answers conflict with a Part 107 requirement. Resolve it, or confirm a waiver or authorization covers it, before flight.'}
 else if(sum>=HIGH){lvl='High risk';cls='high';msg='Do not fly until the risk is reduced. Apply the mitigations below and reassess, or get a second opinion.'}
 else if(sum>LOW){lvl='Elevated risk';cls='med';msg='Fly only with mitigations in place and briefed to the crew.'}
 else {lvl='Low risk';cls='low';msg='Proceed with normal procedures.'}
 if(ans===0){lvl='Not started';cls='none';msg='Answer each question yes or no. The score updates as you go.'}
 else if(ans<total&&!stops.length&&sum<HIGH){lvl='In progress';cls='none';msg='Answer every question for a result. '+(total-ans)+' remaining.'}
 var out=document.getElementById('frat-result');
 out.className='frat-result '+cls;
 out.querySelector('.fr-score').textContent=stops.length?'—':sum;
 out.querySelector('.fr-level').textContent=lvl;
 out.querySelector('.fr-msg').textContent=msg;
 out.querySelector('.fr-ans').textContent=ans+' of '+total+' answered';
 var dc=secs.decon, dEl=out.querySelector('.fr-decon');
 dEl.textContent='Deconfliction: '+dc+(dc>=8?' (high: review traffic plan)':''); dEl.className='fr-decon'+(dc>=8?' warn':'');
 var bar=document.getElementById('frat-bar'); if(bar){bar.className='frat-bar '+cls;bar.querySelector('.fb-score').textContent=stops.length?'Stop':sum;bar.querySelector('.fb-level').textContent=lvl+' · '+ans+'/'+total;}
 var h='';
 stops.forEach(function(s){h+='<li class="m-stop"><b>Stop:</b> '+s.q+(s.r.length?' <span class="fref">'+refHtml(s.r)+'</span>':'')+'</li>'});
 flags.sort(function(a,b){return b.v-a.v}).forEach(function(f){h+='<li><b>'+f.sec+':</b> '+f.m+'</li>'});
 document.getElementById('frat-mitigations').innerHTML=h||'<li class="m-none">No risk items marked yes.</li>';
}
document.getElementById('frat-form').addEventListener('change',calc);
function today(){var d=document.getElementById('frat-date'); if(d&&!d.value){var t=new Date();d.value=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0')}}
document.getElementById('frat-reset').addEventListener('click',function(){document.getElementById('frat-form').reset();setTimeout(function(){today();calc()},0)});
document.getElementById('frat-print').addEventListener('click',function(){window.print()});
today();
calc();
})();
