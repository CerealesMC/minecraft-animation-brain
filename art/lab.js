'use strict';
(() => {
const $=id=>document.getElementById(id);
const index=Object.fromEntries(MC.shots.map(q=>[q.id,q]));
const sources=Object.fromEntries(MC.sources.map(q=>[q.id,q.title]));
for(const [id,row] of Object.entries(Shelf.all)){
  index[id]=row;sources[id]=row.artist+' · '+row.parent;MC.directions[id]=row.dir;
}
const dict={
  studies:['References','Références'],inspect:['Inspect source','Ouvrir la fiche'],sample:['Sample times may span cuts. Treat the spacing as a test.','Les repères peuvent traverser des coupes. Leur espacement est une piste à tester.'],
  full:['Save these 300 notes and start a new notebook.','Enregistre ces 300 notes et commence un nouveau carnet.'],
  skip:['Go to workspace','Aller au laboratoire'],boards:['Boards','Planches'],scout:['Research','Recherche'],book:['Notebook','Carnet'],
  intro:['01 / Style lab','01 / Atelier de style'],title:['How should the shot feel?','Comment filmer le geste ?'],
  subtitle:['Take the framing from one board and the timing from a second. Try the combination in your own scene.','Choisis le cadrage sur une planche et le rythme sur une autre. Essaie la combinaison dans ta scène.'],
  demo:['Load the flight example','Revoir l’exemple du vol'],search:['Search','Chercher'],swap:['Swap the two choices','Inverser les deux choix'],
  all:['See all 22 boards ↓','Voir les 22 planches ↓'],trial:['Trial / Shot plan','Essai / Plan de jeu'],
  start:['First frame','Départ'],fps:['FPS','Images/s'],scale:['Stretch ×','Durée ×'],human:['Playback test','À vérifier en lecture'],
  copy:['Copy prompt','Copier la consigne'],save:['Save trial','Enregistrer'],preview:['Read the prompt','Lire la consigne'],
  library:['02 / The boards','02 / Les planches'],compare:['Choose a different example','Changer d’exemple'],
  project:['Project','Projet'],topic:['Topic','Sujet'],
  explain:['Select a picture to inspect three frames. Assign it to framing or timing.','Ouvre une planche pour lire les trois images et l’utiliser comme exemple de cadrage ou de rythme.'],
  outside:['03 / New sources','03 / Nouvelles sources'],outsideTitle:['Search beyond these boards','Chercher d’autres références'],
  lead:['Choose a generic action. Check the original page, credits and timecodes before you record an observation.','Choisis une action générale. Vérifie la page d’origine, les crédits et les temps avant de noter une observation.'],
  query:['Public search terms','Mots-clés publics'],prepare:['Prepare links','Préparer les liens'],
  linkHint:['No request leaves this page until you open a link. The skill also supports direct searches and personal boards.','Aucune demande ne quitte cette page avant l’ouverture d’un lien. La skill permet aussi de lancer une recherche et d’ajouter des planches personnelles.'],
  copyScout:['Copy scout request','Copier la recherche'],personal:['04 / Your style','04 / Ton style'],result:['What did you decide?','Quelle décision as-tu prise ?'],
  memory:['Notes stay in this tab until you close or reload it. Save a copy to keep your decisions. Nothing here trains a model.','Tes notes restent dans cet onglet jusqu’à sa fermeture ou son rechargement. Enregistre une copie pour les garder. Aucun modèle n’est entraîné.'],
  choice:['Decision','Décision'],reason:['Which choice worked, and why?','Qu’est-ce qui marche et pourquoi ?'],add:['Record this test','Noter cet essai'],
  export:['Save notebook','Sauver le carnet'],load:['Open JSON','Ouvrir un JSON'],footer:['22 boards · Four projects · Still images only','22 planches · Quatre projets · Images fixes'],
  return:['Back to the top ↑','Retour en haut ↑'],close:['Close','Fermer'],asFrame:['Use framing','Prendre le cadre'],asRhythm:['Use timing','Prendre le rythme'],
  hint:['Try low flight, eye lead or a heavy strike','Essaie vol au ras de l’eau, regard ou frappe'],
  note:['I kept the bridge in frame until the wing touched the water.','J’ai gardé le pont dans le cadre jusqu’au contact de l’aile avec l’eau.'],
  found:['Framing and a suggested timing study.','Cadrage et proposition de rythme.'],
  none:['No board found. Try a physical action. Your choices are unchanged.','Aucune planche trouvée. Essaie un geste précis. Tes choix sont conservés.'],
  nofilter:['No boards for this pair of filters.','Aucune planche pour ces deux filtres.'],
  see:['Inspect','Détails'],frame:['Framing','Cadrage'],rhythm:['Timing','Rythme'],
  copied:['Copied','Copié'],other:['Select two different boards.','Choisis deux planches différentes.'],
  manual:['Select the text and copy it manually.','Sélectionne le texte et copie-le.'],
  invalid:['Select a positive frame, a valid stretch and a rate that keeps the beats separate.','Vérifie le départ, la durée et la cadence. Les trois repères doivent rester distincts.'],
  trialNote:['Trial','Essai'],keep:['Keep','À garder'],avoid:['Avoid','À éviter'],
  demoTiming:['Let the first ripple begin at contact. Test a stronger glow 13 frames later at 30 fps.','Garde le premier remous au contact. Essaie une lumière plus forte 13 images après, à 30 i/s.'],
  libraryLabel:['All projects','Tous les projets'],allTopics:['All topics','Tous les sujets'],use:['Reload this test','Revoir cet essai'],
  status:['Local notes','Notes locales'],saved:['Saved in this tab. Download a copy before closing.','Note dans cet onglet. Télécharge une copie avant de fermer.'],
  bad:['Choose a trial or notebook JSON from this lab.','Choisis un essai ou un carnet JSON de cet atelier.'],
  private:['Use generic terms without file paths, identifiers or links.','Utilise des mots-clés sans lien, chemin ni identifiant.'],
  origins:['Sources','Sources'],origin:['Observation','Observation'],task:['Try','Essai'],fpsUnit:['fps','i/s'],phase:['Beat','Temps fort'],
  syntax:['Try this at delivery size. Change a single variable and report what still needs a human review.','Teste à taille de diffusion. Change une seule variable et dis ce qui reste à vérifier.'],
  show:['This combination is a test. Use original assets.','Cette combinaison est un essai. Utilise tes propres éléments.'],
  rerun:['Start from the loaded boards or choose any other pair.','Repars de cette paire ou choisis deux autres planches.'],
  queryLabel:['Public links prepared. Opening one sends the terms to that service.','Liens prêts. Ouvrir un lien transmet les mots-clés au service choisi.']
};
const topicNames={camera:['Camera','Caméra'],lighting:['Light','Lumière'],sound:['Sound','Son'],effects:['Effects','Effets'],posing:['Posing','Poses'],timing:['Timing','Rythme'],acting:['Acting','Jeu']};
const enLabels=['Lead','Beat','Response'],frLabels=['Élan','Temps fort','Réponse'];
let lang=new URLSearchParams(location.search).get('lang')==='fr'?'fr':'en', pair=['wing-skim','crystal-landing'];
let current=null,chosen=null,cell=1,book=[],noticeTimer,webReady=false;
const T=k=>dict[k][lang==='fr'?1:0],L=r=>MC.directions[r.id][lang];
const title=id=>L(index[id]).title,topic=r=>topicNames[r.topic]?.[lang==='fr'?1:0]||r.topic;
const cue=r=>L(r).labels||r.labels;
const path=r=>'skills/minecraft-reference-scout/assets/'+r.board;
const exist=k=>typeof k==='string'&&Object.hasOwn(index,k);
const el=(tag,text,cls)=>{const p=document.createElement(tag); if(text!==undefined)p.textContent=text;if(cls)p.className=cls;return p};
function flash(msg){$('toast').textContent=msg;$('toast').className='on';clearTimeout(noticeTimer);noticeTimer=setTimeout(()=>$('toast').className='',3400)}
function action(txt,fn,kind){const a=el('button',txt,kind);a.type='button';a.onclick=fn;return a}
function pic(row){
 if(row.stills){
   const strip=el('span',undefined,'threeStills');
   row.stills.forEach((src,k)=>{
     const a=new Image();a.src=Shelf.media+src;a.alt=title(row.id)+' · '+row.frames[k];strip.append(a);
   });
   return strip;
 }
 const a=new Image();a.src=path(row);a.alt=title(row.id)+' · '+sources[row.source]+' · '+row.frames.join(' / ');a.width=3*row.cell[0];a.height=row.cell[1];return a}
function selectOptions(input,opts){const before=input.value;input.replaceChildren(...opts.map(([k,n])=>new Option(n,k)));if(opts.some(s=>s[0]===before))input.value=before}
function card(which){
 const row=index[pair[which]],key=which?'rhythm':'frame';
 const box=$(which?'pairB':'pairA'),info=el('div'),hd=el('div',undefined,'cardtop');
 info.append(el('div',T(key)+'  /  '+sources[row.source],'eyebrow'),el('h3',L(row).title));
 const inspect=()=>openDetail(row.id);
 const link=action(T('see'),inspect);link.setAttribute('aria-label',T('see')+' · '+L(row).title);
 hd.append(info,link);
 const figure=el('figure'),shot=action('',inspect,'frames'),caption=el('figcaption');
 shot.append(pic(row));
 row.frames.forEach((f,k)=>caption.append(el('span',String(f)+' · '+cue(row)[k])));
 figure.append(shot,caption);
 box.replaceChildren(hd,figure,el('p',L(row)[key]));
 if(row.dir){
   if(which&&!row.detail)box.append(el('p',T('sample'),'trialWarning'));
   const link=el('a',T('inspect')+' ↗ · '+row.film,'provenance');
   link.href=Shelf.link(row.id,lang);link.target='_blank';link.rel='noopener noreferrer';
   box.append(link);
 }
}
function marks(dir,start,fps,scale){
 if(!Number.isFinite(scale)||scale<.1||scale>8||!Number.isInteger(fps))return [0,0,0];
 const digits=String(scale).split('.'),pow=10n**BigInt((digits[1]||'').length);
 const den=pow*BigInt(dir.clock||30),num=BigInt(digits.join(''))*BigInt(fps);
 return dir.offsets.map(n=>start+Number((2n*BigInt(n)*num+den)/(2n*den)));
}
function beats(){
 const start=+$('start').value,fps=+$('fps').value,scale=+$('scale').value;
 const a=index[pair[0]],b=index[pair[1]],dir=MC.directions[b.id];
 const ff=marks(dir,start,fps,scale);
 const demo=a.id==='wing-skim'&&b.id==='crystal-landing',fr=lang==='fr';
 const labels=demo?(fr?['Approche','Contact','Pic de lumière']:['Approach','Contact','Light peak']):(fr?frLabels:enLabels);
 $('fpsTag').textContent=fps+' '+T('fpsUnit');
 $('trialTitle').textContent=L(a).title;
 $('check').textContent=L(a).check;
 $('compose').textContent=demo?T('demoTiming'):L(b).rhythm;
 current=null;
 const valid=Number.isInteger(start)&&start>=1&&start<=1000000&&scale>=.1&&scale<=8&&ff[0]<ff[1]&&ff[1]<ff[2];
 $('copy').disabled=$('save').disabled=$('addnote').disabled=!valid;
 if(!valid){$('beats').textContent=T('invalid');$('prompt').value='';return}
 const list=el('div',undefined,'beats');
 ff.forEach((f,j)=>{const beat=el('div');beat.append(el('b',f),el('i'),el('span',labels[j]),el('small',((f-1)/fps).toFixed(3)+' s'));list.append(beat)});
 const delay=ff[2]-ff[1];
 $('beats').replaceChildren(list,el('div','+'+delay+(fr?' images après le temps fort':' frames after the beat'),'metric'));
 if(demo)$('compose').textContent=fr?'L’aile touche l’eau. Le premier remous apparaît au contact. Essaie un pic lumineux '+delay+' images après.':'Let the wing touch the water. Start the ripple on contact and try a light peak '+delay+' frames later.';
 const lead='minecraft-reference-scout',command=(fr?'Utilise ':'Use ')+lead+' · '+(fr?'Essai original':'Original trial');
 const text=[command,T('show'),T('frame')+' · '+L(a).frame,T('rhythm')+' · '+$('compose').textContent,
    fps+' '+T('fpsUnit')+'   '+ff.map((f,j)=>f+' '+labels[j]).join(' → '),
    T('human')+' · '+L(a).check,T('syntax'),T('origins')+' · '+[a,b].map(q=>q.id+' ['+q.frames.join(', ')+']'+(q.dir?' '+q.artist+' '+q.url:'')).join(' / ')].join('\n');
 $('prompt').value=text;
 current={type:'shot-trial',version:1,pair:[...pair],fps,start,scale,frames:ff,check:L(a).check,prompt:text};
}
function refresh(msg){card(0);card(1);beats();$('hit').textContent=msg}
function gallery(){
 const group=$('gallery'),s=$('project').value,t=$('topic').value;
 const rows=MC.shots.filter(q=>(!s||s===q.source)&&(!t||t===q.topic));
 group.replaceChildren();
 if(!rows.length)group.append(el('p',T('nofilter')));
 rows.forEach(row=>{
   const a=action('',()=>openDetail(row.id),'galleryCard');
   const p=pic(row);p.loading='lazy';
   a.append(p,el('strong',L(row).title),el('span',sources[row.source]+'   /   '+topic(row)+'   ·   '+row.frames.join(' · ')));
   group.append(a)
 })
}
function selectCell(idx){
 cell=(idx+3)%3;$('still').className=['','two','three'][cell];
 const r=index[chosen];
 if(r.stills){
   $('still').className='solo';$('still').src=Shelf.media+r.stills[cell];
 }
 $('still').alt=L(r).title+' · '+r.frames[cell];
 Array.from($('nums').children).forEach((b,j)=>b.setAttribute('aria-pressed',String(j===cell)))
}
function openDetail(id){
 chosen=id;const r=index[id];$('dialogTitle').textContent=L(r).title;
 $('modalTag').textContent=sources[r.source]+'  /  '+r.id;
 $('still').src=path(r);
 $('nums').replaceChildren(...r.frames.map((n,j)=>action(n+' · '+cue(r)[j],()=>selectCell(j))));
 $('evidence').textContent=T('origin')+' · '+(L(r).observed||r.look);
 $('trialDetails').textContent=T('task')+' · '+L(r).frame+' '+L(r).check;
 selectCell(1);$('detail').showModal()
}
function choose(k){
 if(chosen===pair[1-k])pair.reverse();else pair[k]=chosen;
 $('detail').close();refresh(T('rerun'));$('pair').scrollIntoView({block:'start'});$('search').focus({preventScroll:true})
}
function tokens(s){
 return [...new Set(s.toLowerCase().replaceAll('œ','oe').normalize('NFD').replace(/[\u0300-\u036f]/g,'').match(/[a-z0-9]+/g)||[])].filter(q=>!MC.skip.includes(q))
}
function search(q){
 const terms=tokens(q),list=MC.shots.map(row=>{
   const dir=MC.directions[row.id];
   const focus=tokens([row.id,row.title,row.topic,dir.en.title,dir.fr.title,dir.keywords,...row.tags].join(' '));
   const body=tokens([sources[row.source],row.ask,row.look,row.check,dir.fr.observed,...dir.fr.labels,...row.labels].join(' '));
   const score=terms.reduce((s,t)=>{
     const group=MC.families.filter(f=>f.includes(t)).flat();
     return s+(focus.includes(t)?11:group.some(a=>focus.includes(a))?7:body.includes(t)?4:group.some(a=>body.includes(a))?2:0)
   },row.id===q.trim()?200:0);return {key:row.id,score}
 }).filter(x=>x.score>0).sort((a,b)=>b.score-a.score);
 if(!list.length){$('hit').textContent=T('none');return}
 const best=list[0].key;pair=[best,MC.directions[best].partner];
 refresh(T('found'))
}
const selects=['fps','scale','start'], verdicts=['trial','keep','avoid'];
const choice=n=>T(n==='trial'?'trialNote':n);
function notebook(){
 $('noteCount').textContent=T('status')+' · '+book.length;
 $('download').disabled=!book.length;
 const rows=book.map(n=>{
  const r=el('article',undefined,'rowNote');
  r.append(el('b',n.project+' · '+choice(n.verdict)),el('p',n.why),
    el('small',n.date+'  ·  '+n.pair.map(title).join(' + ')+' · '+n.fps+' '+T('fpsUnit')),
    action(T('use'),()=>{loadTrial(n);$('projectTitle').value=n.project},'subtle'));
  return r
 });
 $('notes').replaceChildren(...rows)
}
function exportFile(obj,name){
 const blob=new Blob([JSON.stringify(obj,null,2)+'\n'],{type:'application/json;charset=utf-8'});
 const a=document.createElement('a'),url=URL.createObjectURL(blob);
 a.href=url;a.download=name+'.json';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000)
}
async function copy(id){
 const e=$(id),str=id==='prompt'?e.value:e.textContent;
 if(!str)return;
 try{await navigator.clipboard.writeText(str);flash(T('copied'))}
 catch{
  if(id==='prompt'){e.parentElement.open=true;e.focus();e.select()}
  else{const sel=window.getSelection(),r=document.createRange();r.selectNodeContents(e);sel.removeAllRanges();sel.addRange(r)}
  flash(T('manual'))
 }
}
function config(n){
 if(!n||!Array.isArray(n.pair)||n.pair.length!==2||!n.pair.every(exist)||n.pair[0]===n.pair[1]||
 !Number.isInteger(n.start)||n.start<1||n.start>1000000||![24,25,30,48,50,60,120].includes(n.fps)||
 !Number.isFinite(n.scale)||n.scale<.1||n.scale>8)throw Error();
 const ff=marks(MC.directions[n.pair[1]],n.start,n.fps,n.scale);
 if(ff[0]>=ff[1]||ff[1]>=ff[2])throw Error();
 return {pair:[...n.pair],fps:n.fps,scale:n.scale,start:n.start}
}
function loadTrial(row){
 const obj=config(row);
 pair=obj.pair;for(const k of selects)$(k).value=obj[k];
 $('search').value='';refresh(T('rerun'));$('pair').scrollIntoView()
}
function cleanNote(n){
 const base=config(n);
 if(!verdicts.includes(n.verdict)||typeof n.project!=='string'||!n.project.trim()||n.project.length>60||
 typeof n.why!=='string'||!n.why.trim()||n.why.length>500||typeof n.date!=='string'||
 !/^\d{4}-\d{2}-\d{2}$/.test(n.date)||new Date(n.date).toISOString().slice(0,10)!==n.date)throw Error();
 return {...base,date:n.date,project:n.project.trim(),verdict:n.verdict,why:n.why.trim()}
}
function combine(rows){
 const all=new Map();
 for(const row of [...rows,...book])all.set(JSON.stringify(row),row);
 if(all.size>300)throw Error();
 book=[...all.values()];notebook()
}
function request(ready){
 const q=$('keywords').value.trim().replace(/\s+/g,' '),fr=lang==='fr';
 const good=q.length>=2&&!/[@\\/?&=:<>~]|\.\.|token|api[_ -]?key|gh[pors]_|[\w-]{35,}/i.test(q);
 $('outLinks').replaceChildren();$('copyscout').disabled=!good;
 $('sourcesHint').textContent=T(!good?'private':ready?'queryLabel':'linkHint');
 webReady=good&&ready;
 $('ask').textContent=good?(fr?
  'Utilise minecraft-reference-scout pour chercher « '+q+' » sur des pages publiques. Vérifie deux passages, crédite les auteurs et sépare ce que tu vois de ce que tu proposes. Donne un essai original à trois temps et un critère de réussite.':
  'Use minecraft-reference-scout to research “'+q+'” on public pages. Verify two passages and credit the creators. Separate observations from suggestions. Propose an original three-beat test and a playback check.'):'';
 if(!webReady)return;
 for(const [name,url] of [['YouTube','https://www.youtube.com/results?search_query='],['PeerTube','https://sepiasearch.org/search?search='],['Openverse','https://openverse.org/search/image?q=']]){
  const a=el('a',name+' ↗');a.href=url+encodeURIComponent(q);a.target='_blank';a.rel='noreferrer noopener';$('outLinks').append(a)
 }
}
function localize(){
 $('studies').href='studies.html?lang='+lang;
 const fr=lang==='fr';
 document.documentElement.lang=lang;
 document.title=(fr?'Atelier de style':'Style lab')+' · Minecraft Animation Brain';
 document.querySelectorAll('[data-t]').forEach(e=>e.textContent=T(e.dataset.t));
 $('lang').textContent=fr?'EN':'FR';$('lang').lang=fr?'en':'fr';
 $('lang').setAttribute('aria-label',fr?'English':'Français');
 $('search').placeholder=innerWidth<540?(fr?'Vol au ras de l’eau':'Try low flight'):T('hint');$('search').setAttribute('aria-label',T('search'));
 $('why').placeholder=T('note');$('pair').setAttribute('aria-label',T('compare'));$('prompt').setAttribute('aria-label',T('preview'));
 selectOptions($('project'),[['',T('libraryLabel')],...Object.entries(sources)]);
 const topics=[...new Set(MC.shots.map(v=>v.topic))].sort();
 selectOptions($('topic'),[['',T('allTopics')],...topics.map(k=>[k,topic({topic:k})])]);
 selectOptions($('verdict'),verdicts.map(k=>[k,choice(k)]));
 refresh(T('found'));gallery();notebook();request(webReady)
}
$('lang').onclick=()=>{lang=lang==='en'?'fr':'en';localize()};
$('reset').onclick=()=>loadTrial({pair:['wing-skim','crystal-landing'],fps:30,start:1,scale:1});
$('queryForm').onsubmit=e=>{e.preventDefault();search($('search').value)};
$('swap').onclick=()=>{pair.reverse();refresh(T('rerun'))};
for(const k of selects)$(k).oninput=beats;
for(const k of ['project','topic'])$(k).onchange=gallery;
$('close').onclick=()=>$('detail').close();
$('useA').onclick=()=>choose(0);$('useB').onclick=()=>choose(1);
$('detail').onkeydown=e=>{
 if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();selectCell(cell+(e.key==='ArrowRight'?1:-1))}
};
$('copy').onclick=()=>copy('prompt');$('save').onclick=()=>{if(current)exportFile(current,'shot-trial')};
$('keywords').oninput=()=>request(false);
$('keywords').onkeydown=e=>{if(e.key==='Enter')request(true)};
$('prepare').onclick=()=>request(true);$('copyscout').onclick=()=>copy('ask');
$('decision').onsubmit=e=>{
 e.preventDefault();if(!current)return;
 const local=new Date();local.setMinutes(local.getMinutes()-local.getTimezoneOffset());
 try{
  const add=cleanNote({...current,date:local.toISOString().slice(0,10),project:$('projectTitle').value,verdict:$('verdict').value,why:$('why').value});
  combine([add]);$('why').value='';flash(T('saved'))
 }catch{flash(book.length>=300?T('full'):T('reason'))}
};
$('download').onclick=()=>exportFile({type:'shot-notebook',version:1,entries:book},'shot-notebook');
$('restore').onclick=()=>$('open').click();
$('open').onchange=async()=>{
 const file=$('open').files[0];if(!file)return;
 try{
  if(file.size>2000000)throw Error();
  const obj=JSON.parse(await file.text());
  if(obj?.version!==1)throw Error();
  if(obj.type==='shot-notebook'&&Array.isArray(obj.entries)&&obj.entries.length<=300){
   combine(obj.entries.map(cleanNote));flash(T('saved'))
  }else if(obj.type==='shot-trial'){loadTrial(obj)}else throw Error()
 }catch{flash(T('bad'))}
 finally{$('open').value=''}
};
const initial = new URLSearchParams(location.search), chosenPair=[initial.get('frame'),initial.get('timing')];
if(chosenPair.every(exist)&&chosenPair[0]!==chosenPair[1])pair=chosenPair;
localize();
})();
