/* Fort Worth UAS Institute — Flight Risk Assessment Tool (sUAS). Runs entirely in the browser; nothing is sent or stored. */
(function(){
var S='STOP';
var E=function(s){return 'https://www.ecfr.gov/current/title-14/section-'+s};
var SECTIONS=[
 {id:'pilot',title:'Pilot and crew',items:[
  {q:'Knowledge test or FAA recurrent training within the previous 24 calendar months',ref:['107.65'],o:[['Yes',0],['No',S]]},
  {q:'Physical or mental condition that could interfere with safe operation',ref:['107.17'],o:[['None',0],['Minor (mild fatigue, stress, cold)',2],['Yes',S]],m:'Address fatigue, illness, medication, and stress before flying (IMSAFE).'},
  {q:'Rest in the last 24 hours',o:[['8 hours or more',0],['6 to 8 hours',2],['Under 6 hours',4]],m:'Shorten the flight, add a crew member, or reschedule.'},
  {q:'Flights on this aircraft type in the last 30 days',o:[['5 or more',0],['1 to 4',1],['None',3]],m:'Fly a short proficiency flight in an open area before the job.'},
  {q:'Crew',o:[['Remote pilot plus trained visual observer',0],['Remote pilot alone, simple flight',1],['Remote pilot alone, complex flight or large area',3]],m:'Add a visual observer.'},
  {q:'Pressure to complete the flight (deadline, client on site, weather window)',o:[['None',0],['Some',2],['Significant',4]],m:'Agree on stop criteria with the client before launch.'}
 ]},
 {id:'aircraft',title:'Aircraft and equipment',items:[
  {q:'Preflight inspection',ref:['107.15'],o:[['Complete, no discrepancies',0],['Minor discrepancy, assessed as safe',2],['Aircraft not in a condition for safe operation',S]],m:'Resolve or document the discrepancy before flight.'},
  {q:'Batteries and power for the planned flight',ref:['107.49'],o:[['Healthy, with reserve',0],['Older packs or a tight reserve',2],['Damaged or swollen, or not enough power',S]],m:'Plan shorter legs and a higher landing reserve.'},
  {q:'Firmware or app updates since the last flight',o:[['None',0],['Updated and test-flown',1],['Updated, not yet test-flown',3]],m:'Test-fly after updates before revenue or complex flights.'},
  {q:'Payload or configuration change since the last flight',o:[['None',0],['Changed and tested',1],['Changed, not tested',3]],m:'Hover-test the new configuration before the mission.'},
  {q:'Remote ID',ref:['Part 89'],o:[['Broadcasting, or flying in a FAA-recognized identification area',0],['Not compliant',S]]}
 ]},
 {id:'env',title:'Weather and environment',items:[
  {q:'Flight visibility of at least 3 statute miles, and 500 feet below and 2,000 feet horizontally from clouds',ref:['107.51'],o:[['Can be met',0],['Cannot be met',S]]},
  {q:'Wind and gusts compared with the aircraft limit',o:[['Under half of the limit',0],['Half to 75 percent',2],['Over 75 percent, or gusty',4]],m:'Fly lower, stay upwind, and land early if gusts build.'},
  {q:'Precipitation',o:[['None',0],['Light or nearby',2],['Active, and the aircraft is not rated for it',4]],m:'Delay until precipitation clears.'},
  {q:'Temperature',o:[['Within aircraft and battery limits',0],['Near the limits',2]],m:'Warm batteries before flight and watch voltage under load.'},
  {q:'Lighting',ref:['107.29'],o:[['Daylight',0],['Civil twilight or night, with anti-collision lighting visible for 3 statute miles',2],['Civil twilight or night, without that lighting',S]],m:'Brief night illusions and add a visual observer.'},
  {q:'Compass or GPS interference (steel structures, towers, power lines)',o:[['Not expected',0],['Possible',2],['Likely',3]],m:'Calibrate away from metal, and practice ATTI or manual recovery.'}
 ]},
 {id:'ops',title:'Operation and site',items:[
  {q:'Visual line of sight',ref:['107.31'],o:[['Maintained throughout',0],['Near the limit (distance or obstacles)',3],['Cannot be maintained, and no waiver',S]],m:'Reposition the pilot or add a visual observer.'},
  {q:'People on the ground',ref:['107.39'],o:[['None in the area',0],['Nearby, flight path avoids them',2],['Over people under a Subpart D category',3],['Over people with no qualifying category',S]],m:'Set up a perimeter and keep the flight path clear of people.'},
  {q:'Roads and moving vehicles',ref:['107.25'],o:[['None nearby',0],['Roads nearby',1],['Flight over traffic',3]],m:'Avoid lingering over traffic; time crossings.'},
  {q:'Obstacles, wires, and structures',o:[['Clear area',0],['Some obstacles, identified',2],['Close-in work near structures, wires, or towers',4]],m:'Walk the site, mark wires, and set obstacle-avoidance behavior.'},
  {q:'Site familiarity',o:[['Flown here before',0],['New site, surveyed in person',1],['New site, not surveyed',3]],m:'Survey the site in person before launch.'},
  {q:'Emergency landing areas and lost-link plan',o:[['Identified and briefed',0],['Limited options',2],['None identified',4]],m:'Set return-to-home altitude above obstacles and pick alternate landing spots.'}
 ]},
 {id:'decon',title:'Airspace and deconfliction',items:[
  {q:'Airspace authorization',ref:['107.41'],o:[['Class G, none needed',0],['Controlled airspace, authorization in hand (LAANC or DroneZone)',1],['Controlled airspace, no authorization',S]]},
  {q:'NOTAMs and TFRs',ref:['107.47','107.49'],o:[['Checked, nothing affecting the flight',0],['Checked, activity nearby',2],['Not checked',5],['Active TFR covers the area, no authorization',S]],m:'Check NOTAMs and TFRs immediately before launch.'},
  {q:'Nearest airport, heliport, or seaplane base',o:[['More than 5 nautical miles',0],['2 to 5 nautical miles',2],['Under 2 nautical miles',4]],m:'Monitor the local frequency and note approach and departure paths.'},
  {q:'Low-altitude manned traffic (medical, news, police, or utility helicopters; ag aircraft; gliders)',o:[['Unlikely',0],['Possible',2],['Likely, or known activity',4]],m:'Contact the hospital, operator, or airport if practical, and plan to descend and hold.'},
  {q:'Other unmanned operations nearby (delivery routes, inspection, public safety)',o:[['None known',0],['Possible',2],['Known operations in the area',3]],m:'Coordinate with the other operator or adjust timing and altitude.'},
  {q:'Traffic awareness tools',o:[['ADS-B In receiver and radio monitoring',0],['One of the two',1],['Visual and aural scan only',2]],m:'Add an ADS-B In receiver or a handheld radio.'},
  {q:'Scan and yield plan briefed to the crew',ref:['107.37','107.49'],o:[['Briefed: scan sectors, call-outs, descend and hold',0],['Informal',2],['Not briefed',4]],m:'Brief who scans where and what everyone does when traffic is called.'},
  {q:'Planned altitude',o:[['Below 200 feet AGL',0],['200 to 400 feet AGL',1],['Above 400 feet AGL near a structure',2]],m:'Fly as low as the task allows.'}
 ]}
];
var LOW=12, HIGH=25;
function refHtml(r){return r.map(function(x){var u=x.indexOf('Part')===0?'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89':E(x);var t=x.indexOf('Part')===0?x:'§ '+x;return '<a href="'+u+'" target="_blank" rel="noopener">'+t+'</a>'}).join(', ')}
var root=document.getElementById('frat-items'); if(!root) return;
var html='';
SECTIONS.forEach(function(sec,si){
 html+='<fieldset class="frat-sec" id="sec-'+sec.id+'"><legend><span class="fs-n">'+String(si+1).padStart(2,'0')+'</span>'+sec.title+'<span class="fs-score" data-sec="'+sec.id+'">0</span></legend>';
 sec.items.forEach(function(it,ii){
  var name=sec.id+'-'+ii;
  html+='<div class="frat-q" role="radiogroup" aria-labelledby="'+name+'-l"><p class="fq" id="'+name+'-l">'+it.q+(it.ref?' <span class="fref">'+refHtml(it.ref)+'</span>':'')+'</p><div class="fopts">';
  it.o.forEach(function(op,oi){
   var v=op[1], badge=v===S?'<span class="pts stop">Stop</span>':'<span class="pts">'+v+'</span>';
   html+='<label class="fopt"><input type="radio" name="'+name+'" value="'+oi+'"><span class="ftxt">'+op[0]+'</span>'+badge+'</label>';
  });
  html+='</div></div>';
 });
 html+='</fieldset>';
});
root.innerHTML=html;
var total=SECTIONS.reduce(function(a,s){return a+s.items.length},0);
function calc(){
 var sum=0,ans=0,stops=[],flags=[],secs={};
 SECTIONS.forEach(function(sec){secs[sec.id]=0;sec.items.forEach(function(it,ii){
  var el=document.querySelector('input[name="'+sec.id+'-'+ii+'"]:checked'); if(!el) return; ans++;
  var op=it.o[+el.value], v=op[1];
  if(v===S){stops.push({q:it.q,a:op[0],ref:it.ref});return}
  sum+=v; secs[sec.id]+=v; if(v>=3&&it.m) flags.push({sec:sec.title,q:it.q,a:op[0],m:it.m,v:v});
 })});
 Object.keys(secs).forEach(function(k){document.querySelector('.fs-score[data-sec="'+k+'"]').textContent=secs[k]});
 var lvl,cls,msg;
 if(stops.length){lvl='Do not fly';cls='stop';msg='One or more answers conflict with a Part 107 requirement. Resolve it, or confirm a waiver or authorization covers it, before flight.'}
 else if(sum>=HIGH){lvl='High risk';cls='high';msg='Do not fly until the risk is reduced. Apply the mitigations below and reassess, or get a second opinion.'}
 else if(sum>LOW){lvl='Elevated risk';cls='med';msg='Fly only with mitigations in place and briefed to the crew.'}
 else {lvl='Low risk';cls='low';msg='Proceed with normal procedures.'}
 if(ans===0){lvl='Not started';cls='none';msg='Answer each item. The score updates as you go.'}
 var out=document.getElementById('frat-result');
 out.className='frat-result '+cls;
 out.querySelector('.fr-score').textContent=stops.length?'—':sum;
 out.querySelector('.fr-level').textContent=lvl;
 out.querySelector('.fr-msg').textContent=msg;
 out.querySelector('.fr-ans').textContent=ans+' of '+total+' answered';
 var dc=secs.decon;
 out.querySelector('.fr-decon').textContent='Deconfliction: '+dc+(dc>=8?' (high: review traffic plan)':'');
 out.querySelector('.fr-decon').className='fr-decon'+(dc>=8?' warn':'');
 var bar=document.getElementById('frat-bar'); if(bar){bar.className='frat-bar '+cls;bar.querySelector('.fb-score').textContent=stops.length?'Stop':sum;bar.querySelector('.fb-level').textContent=lvl+' · '+ans+'/'+total;}
 var list=document.getElementById('frat-mitigations'), h='';
 stops.forEach(function(s){h+='<li class="m-stop"><b>Stop:</b> '+s.q+' ('+s.a+')'+(s.ref?' <span class="fref">'+refHtml(s.ref)+'</span>':'')+'</li>'});
 flags.sort(function(a,b){return b.v-a.v}).forEach(function(f){h+='<li><b>'+f.sec+':</b> '+f.q+' ('+f.a+'). '+f.m+'</li>'});
 list.innerHTML=h||'<li class="m-none">No items scored 3 or more.</li>';
}
document.getElementById('frat-form').addEventListener('change',calc);
document.getElementById('frat-reset').addEventListener('click',function(){document.getElementById('frat-form').reset();setTimeout(calc,0)});
document.getElementById('frat-print').addEventListener('click',function(){window.print()});
var d=document.getElementById('frat-date'); if(d&&!d.value){var t=new Date();d.value=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0')}
calc();
})();
