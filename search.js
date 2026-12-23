const form=document.querySelector('#manual-search'), field=document.querySelector('#query'), results=document.querySelector('#results');
if(form&&field&&results){
 let entries;
 async function run(){
  const q=field.value.trim().toLowerCase(); results.replaceChildren(); if(!q)return;
  try{
   entries??=await fetch('search-index.json').then(r=>{if(!r.ok)throw Error('Unavailable');return r.json()});
   const words=q.split(/\s+/), hits=entries.filter(e=>words.every(w=>(e.title+' '+e.text).toLowerCase().includes(w))).slice(0,12);
   const status=document.createElement('p');status.textContent=hits.length?hits.length+' matching sections':'No matching sections.';results.append(status);
   for(const h of hits){const a=document.createElement('a');a.href=h.url;a.textContent=h.title;const p=document.createElement('p');const i=Math.max(0,h.text.toLowerCase().indexOf(words[0])-60);p.textContent=(i?'…':'')+h.text.slice(i,i+210)+(h.text.length>i+210?'…':'');results.append(a,p);}
  }catch{results.textContent='Search is unavailable. Use the manual links below.'}
 }
 form.addEventListener('submit',e=>{e.preventDefault();run()});
}
