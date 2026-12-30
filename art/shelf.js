"use strict";
// Display film times in seconds. Retiming always works from integer ticks.
const Shelf = (() => {
 const media = 'skills/minecraft-reference-scout/assets/';
 const all = Object.create(null);
 const unify = key => /^[a-z]\d+$/i.test(key) ? 'ref-' + key.toLowerCase() : key;
 const map = Object.fromEntries(Studies.films.map(r => [r.key,r]));
 function entry(r){
   const detail=!!r.ref, id=unify(r.key), parent=detail?map[r.ref]:r;
   const clock=detail?24:1000, marks=r.marks, spec=detail?r:Studies.topics[r.tags[0]];
   const dir={clock,offsets:marks.map(n=>n-marks[0]),partner:spec.partner};
   if(detail) Object.assign(dir,{en:r.en,fr:r.fr});
   else{
     dir.en={title:r.tag,observed:r.obs,frame:spec.frame,rhythm:spec.rhythm,check:spec.check,labels:['Early','Middle','Late']};
     dir.fr={title:r.tag,observed:r.obs,frame:r.test,rhythm:'Teste les deux intervalles à ton échelle. Repère les coupes avant de poser les clés.',
       check:'Revois la cause et la conséquence à taille de diffusion. Le geste reste-t-il lisible ?',labels:['Début','Repère','Fin']};
   }
   const ref={id,row:r,source:id,topic:spec.topic,skill:spec.skill,artist:parent.channel,credit:parent.credit,
     film:parent.name,url:r.url,board:detail?r.views[1]:r.board,cell:[256,144],dir,detail,
     frames:marks.map(n=>(n/clock).toFixed(3)+' s'),parent:parent.key,mode:parent.ty};
   if(detail)ref.stills=r.views;
   all[id]=ref;
 }
 Studies.focus.forEach(entry);
 Studies.films.forEach(entry);
 function lab(ids,lang='en'){
   const q=new URLSearchParams({lang,frame:ids[0],timing:ids[1]});
   return 'index.html?'+q;
 }
 function link(id,lang='en'){return 'studies.html?'+new URLSearchParams({lang,view:id})}
 function source(link){
   return /^https:\/\/(www\.youtube\.com\/watch\?v=[-a-zA-Z0-9_]{11}(&t=\d+s)?|x\.com\/[a-zA-Z0-9_]+\/status\/\d{15,21})$/.test(link);
 }
 return {media,all,unify,lab,link,source};
})();
