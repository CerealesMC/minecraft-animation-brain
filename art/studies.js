"use strict";
(() => {
const $=id=>document.getElementById(id), fromURL=()=>new URLSearchParams(location.search);
const {all,media,unify}=Shelf;
const items=Object.values(all);
const words=v=>[...new Set(v.toLowerCase().replaceAll('œ','oe').normalize('NFD').replace(/[\u0300-\u036f]/g,'').match(/[a-z0-9]+/g)||[])];
const norm=v=>words(v).join(' ');
let lang=fromURL().get('lang')==='fr'?'fr':'en',current=all[unify(fromURL().get('view')||'')]||all['fng-l1'];
let mode=current.detail?'compare':'board',cell=1,stop=0,page=0,pinned=null,manual='studios',which=2,practiceMode=0;
const count=12,tr=(en,fr)=>lang==='fr'?fr:en;
const started=Number(fromURL().get('n'));
if(Object.hasOwn({studios:1,subjects:1,pairs:1,practice:1},fromURL().get('guide'))){
  manual=fromURL().get('guide');
  if(Number.isInteger(started)&&started>=0&&started<Studies[manual].length)which=started;
}
function el(tag,text,cls){
 const e=document.createElement(tag);
 if(text!==undefined)e.textContent=text;
 if(cls)e.className=cls;
 return e;
}
function action(label,onClick,active,cls){
 const b=el('button',label,cls);b.type='button';b.onclick=onClick;
 if(active!==undefined)b.setAttribute('aria-pressed',String(active));
 return b;
}
function pick(id,list){
 const select=$(id),s=select.value;
 select.replaceChildren(...list.map(([value,text])=>new Option(text,value)));
 if(list.some(q=>String(q[0])===s))select.value=s;
}
function img(src,alt='',cls){
 const p=el('img',undefined,cls);
 p.alt=alt;p.src=media+src;p.decoding='async';
 return p;
}
function out(url,txt){
 if(!Shelf.source(url))return el('span',txt);
 const a=el('a',txt+' ↗');a.href=url;a.rel='noreferrer noopener';a.target='_blank';return a;
}
function writeURL(replace=true){
 const q=new URLSearchParams({lang,view:current.id,guide:manual,n:String(which)});
 const address='?'+q;
 try{history[replace?'replaceState':'pushState']({},'',address)}catch{}
}
function note(host,title,body,cls=''){
 const p=el('div',undefined,'note '+cls);p.append(el('b',title,'over'),el('p',body));host.append(p);
}
function future(a,b,label){
 const l=el('a',label+' ↗','go');l.href=Shelf.lab([a,b],lang);
 l.target='_blank';l.rel='noopener noreferrer';return l;
}
function small(src,i,parts=3,tall=false,alt=''){
 const tag=el('span',undefined,'crop'),image=img(src,alt);
 tag.style.display='block';
 if(tall){image.style.top=(-i*100)+'%'}
 else{image.style.width=parts*100+'%';image.style.left=(-i*100)+'%'}
 tag.append(image);
 return tag;
}
function split(before,after,left,right){
 const box=el('div',undefined,'split'),line=el('span',undefined,'handle');
 const past=img(before,left),now=img(after,right,'after');
 const range=el('input');
 range.type='range';range.min='0';range.max='100';range.value='31';
 range.setAttribute('aria-label',left+' / '+right);
 range.oninput=()=>{
  const v=+range.value;
  now.style.clipPath='inset(0 0 0 '+v+'%)';
  line.style.left='calc('+v+'% - 1px)';
  range.setAttribute('aria-valuetext',v+'% '+left+', '+(100-v)+'% '+right);
 };
 box.append(past,now,el('span',left,'key first'),el('span',right,'key second'),line,range);
 range.oninput();
 return box;
}
function navigate(record,historyEntry=true){
 current=record;mode=record.detail?'compare':'board';cell=1;stop=0;
 if(historyEntry)writeURL(false);
 render();
 $('title').focus({preventScroll:true});$('viewer').scrollIntoView({block:'start'});
}
const testTitles={figure:['Character lights','Lumières du corps'],bridge:['Bridge lights','Lumières du pont'],effects:['Effects','Effets'],lava:['Lava lights','Lumières de la lave'],interior:['Interior lights','Lumières du couloir'],amber:['Amber lights','Lumières ambrées']};
function modes(){
 const r=current.row;
 const tabs=current.detail?[['compare',tr('First pass / Edit','Prise / Montage')],['stills',tr('Three moments','Trois instants')]]:[['board',tr('Three moments','Trois instants')]];
 if(current.detail&&r.test)for(const name of Object.keys(r.test.without))tabs.push([name,'± '+tr(...testTitles[name])]);
 if(r.strip)tabs.push(['strip',tr('Breakdown','Décomposition')+' · '+r.beats.length]);
 if(r.overview)tabs.push(['overview',tr('Overview','Vue d’ensemble')]);
 $('mode').replaceChildren(...tabs.map(([id,title])=>action(title,()=>{
   mode=id;show();$('mode').querySelector('[aria-pressed=true]').focus({preventScroll:true});
 },mode===id)));
}
function show(){
 const c=current,r=c.row,d=c.dir[lang],main=$('display'),steps=$('steps');
 main.replaceChildren();steps.replaceChildren();steps.className='steps';modes();
 let caption='';
 if(mode==='compare'){
  main.append(split(r.first,r.views[1],tr('First pass','Prise'),tr('Final edit','Montage')));
  caption=c.frames[1]+' · '+tr('Drag to compare the same instant. Alignment can vary slightly.','Fais glisser pour comparer le même instant. Le cadrage peut varier légèrement.');
 }else if(mode==='stills'){
  main.append(img(r.views[cell],d.title+' · '+c.frames[cell],'single'));
  caption=c.frames[cell]+' · '+d.labels[cell]+' · '+tr('Film tick ','Repère ')+r.marks[cell]+' / 24';
 }else if(mode==='overview'){
  main.append(img(r.overview,c.film,'single'));
  caption=tr('Editorial overview. Open the image to inspect it.','Vue annotée. Ouvre l’image pour l’agrandir.');
  const a=el('a');a.href=media+r.overview;a.target='_blank';a.rel='noopener';a.append(main.firstChild);main.append(a);
 }else if(mode==='strip'){
  const n=r.beats.length;
  main.append(small(r.strip,stop,n,true,r.beats[stop][1]));
  caption=(r.beats[stop][0]/1000).toFixed(3)+' s · '+r.beats[stop][1];
  steps.className='steps cue';
  r.beats.forEach(([ms,note],k)=>{
   const b=action('',()=>{stop=k;show();steps.children[stop].focus({preventScroll:true})},k===stop);
   b.append(small(r.strip,k,n,true,note),el('time',(ms/1000).toFixed(2)+' s'));steps.append(b);
  });
 }else if(mode==='board'){
  main.append(small(r.board,cell,3,false,d.title+' · '+c.frames[cell]));
  caption=c.frames[cell]+' · '+tr('Sampled stills. A cut may fall between them.','Images espacées. Une coupe peut les séparer.');
 }else{
  main.append(split(r.test.without[mode],r.test.base,tr('Omitted','Sans'),tr('Included','Avec')));
  caption=(r.test.tick/24).toFixed(3)+' s · '+tr('Controlled lighting or effects test. These renders isolate a change. The finished film can differ.','Essai contrôlé. Ces deux rendus isolent une modification. Le montage final peut différer.');
 }
 $('caption').textContent=caption;
 if(mode==='strip')return;
 c.frames.forEach((t,k)=>{
   const hot=mode==='compare'?1:mode==='overview'?-1:c.detail&&Object.hasOwn(testTitles,mode)?r.marks.indexOf(r.test.tick):cell;
   const b=action('',()=>{
     cell=k;mode=c.detail?'stills':'board';show();steps.children[k].focus({preventScroll:true});
   },hot===k);
   const tile=c.detail?img(r.views[k]):small(r.board,k);
   b.append(tile,el('span',d.labels[k]),el('time',t));
   steps.append(b);
 });
}
function shortcuts(){
 const holder=$('related'),list=[];
 if(current.detail)list.push(all[unify(current.parent)]);
 const linked=items.filter(i=>i.id!==current.id&&i.detail&&i.parent===current.parent);
 linked.sort((a,b)=>Math.abs(a.row.marks[1]-current.row.marks[1])-Math.abs(b.row.marks[1]-current.row.marks[1]));
 list.push(...linked.slice(0,3));
 const pair=Studies.pairs.find(q=>q.refs.includes(current.parent));
 if(pair){
   const alt=pair.refs.find(id=>id!==current.parent);
   if(alt)list.push(all[unify(alt)]);
 }
 holder.replaceChildren(...list.map(j=>action((j.detail?j.id.toUpperCase():j.parent)+' · '+j.dir[lang].title,()=>navigate(j))));
 if(!list.length)holder.append(action(tr('More from ','Autres plans de ')+current.artist,()=>filterBy('publisher',current.artist)));
}
function trial(){
 const c=current,other=pinned&&pinned.id!==c.id?pinned.id:c.dir.partner;
 $('trial').textContent=(pinned&&pinned.id!==c.id?tr('Mix these boards','Croiser ces plans'):tr('Try in style lab','Tester dans l’atelier'))+' ↗';
 $('trial').href=Shelf.lab([c.id,other],lang);$('trial').target='_blank';$('trial').rel='noopener noreferrer';
 $('pin').textContent=pinned?tr('Clear timing','Libérer le rythme'):tr('Pin timing','Retenir le rythme');
 $('pin').setAttribute('aria-pressed',String(!!pinned));
 $('hint').textContent=pinned?.id===c.id?tr('Timing pinned. Choose a second board below for framing.','Rythme retenu. Choisis une autre planche pour le cadrage.'):
   tr('Framing · ','Cadrage · ')+c.id+tr('   /   Timing · ','   /   Rythme · ')+other;
 $('cmd').textContent='python scripts/scout.py mix '+c.id+' '+other+(lang==='fr'?' --lang fr':'');
}
function info(){
 const c=current,d=c.dir[lang],msg=$('analysis');
 $('credit').replaceChildren(el('span',c.artist+' · '),out(c.url,c.film));
 $('tag').textContent=(c.detail?c.id.toUpperCase():c.parent)+'  /  '+(c.detail?tr('Close study','Étude détaillée'):c.mode);
 $('title').textContent=d.title;
 document.title=d.title+' · Minecraft Animation Brain';
 msg.replaceChildren();
 note(msg,tr('What you can see','Ce qu’on voit')+(!c.detail&&lang==='en'?' · FR':''),d.observed);
 note(msg,tr('Try in your shot','Essai dans ta scène'),c.detail?d.frame+' '+d.rhythm:lang==='fr'?d.frame:c.row.test);
 if(c.detail||lang==='en')note(msg,tr('Playback check','En lecture'),d.check,'review');
 else note(msg,'En lecture',d.check,'review');
 if(c.credit)msg.append(el('p',c.credit,'tip'));
 if(!c.detail&&lang==='en')msg.querySelectorAll('.over')[1].textContent+=' · FR';
 trial();show();shortcuts();
}
$('pin').onclick=()=>{pinned=pinned?null:current;trial()};
$('steps').onkeydown=e=>{
 const list=Array.from($('steps').children);
 if(!list.length||!['ArrowLeft','ArrowRight'].includes(e.key))return;
 e.preventDefault();
 const i=list.indexOf(e.target);
 list[(i+(e.key==='ArrowLeft'?-1:1)+list.length)%list.length].click();
};
const names=new Set(Studies.films.map(r=>r.channel));
function filters(){
 pick('publisher',[['',tr('All publishers','Toutes les chaînes')],...[...names].sort().map(k=>[k,k])]);
 const groups=[['',tr('All boards','Tout')],['focus',tr('FNG close studies','Études FNG')],['test',tr('A/B tests','Essais A/B')],['strip',tr('Breakdowns','Décompositions')],['overview',tr('Overviews','Vues annotées')],['3D','3D'],['Jeu',tr('Game','Jeu')],['Mixte',tr('Mixed','Mixte')],['Atelier',tr('Workshop','Atelier')],['Autre',tr('Other','Autre')]];
 pick('group',groups);
 pick('topic',[['',tr('All subjects','Tous les sujets')],...Object.entries(Studies.topics).map(([k,v])=>[k,v[lang]]).sort((a,b)=>a[1].localeCompare(b[1],lang))]);
 const quick=['FNG / Atmos','Minecraft','KAZ','BeinBian','RedOpera','FroXaL','Motionairy','Dot Dot Studio','VisualGame','Borqueh Studios'];
 $('shortcuts').replaceChildren(...quick.map(n=>action(n==='Minecraft'?'Mojang':n,()=>filterBy('publisher',n))));
}
function reset(){
 for(const n of ['search','publisher','topic','group'])$(n).value='';
 page=0;
}
function filterBy(k,n){reset();$(k).value=n;gallery();$('library').scrollIntoView()}
function tile(i){
 const b=action('',()=>navigate(i),undefined,'tile');
 if(i.id===current.id)b.setAttribute('aria-current','true');
 const strip=el('span',undefined,'strip');
 (i.stills||[i.board]).forEach(path=>{const s=img(path);s.loading='lazy';strip.append(s)});
 const suffix=i.detail?i.id.toUpperCase():i.parent;
 b.append(strip,el('span',suffix+'   '+i.artist,'over'),el('strong',i.dir[lang].title),el('small',i.film));return b;
}
const vocab=['boat bateau barque rame','wrist poignet coude elbow arm bras avant','fng atmos','crowd foule group collectif',
 'dino dinosaure dinosaur dinosaures dinosaurs','lumiere light lighting eclairage','torch torche flamme','eyes gaze regard yeux',
 'camera lens focale','bridge pont','pickaxe pioche outil','main gant hand glove','jump saut saute','smoke fumee',
 'sword blade epee lame','cinematic cinematique','running run sprint course','lave lava','arrow fleche','ice glace snow neige',
 'explosion explosions blast','eau water','fire feu','expression blink clignement','helmet casque','geste motion movement mouvement','rune cristal crystal'];
const relatedTags={lighting:'lumiere',acting:'regard visage personnages',posing:'appuis contact',camera:'camera',effects:'effets',timing:'raccord'};
for(const item of items){
 const r=item.row,subject=item.detail?relatedTags[item.topic].split(' '):r.tags;
 item.topics=subject;
 item.primary=new Set(words([item.id,item.film,item.artist,item.credit,item.artist==='Minecraft'?'Mojang':'',item.dir.en.title,item.dir.fr.title].join(' ')));
 item.secondary=new Set(words([item.topic,...subject,r.words,...subject.map(k=>Studies.topics[k].words),item.dir.en.observed,item.dir.fr.observed].join(' ')));
 const raw=new Set([...item.secondary,...item.primary]);
 for(const g of vocab){const keys=g.split(' ');if(keys.some(w=>raw.has(w)))keys.forEach(w=>item.secondary.add(w))}
}
function gallery(){
 const group=$('group').value,author=$('publisher').value,subject=$('topic').value,q=$('search').value.trim();
 const terms=words(q),id=unify(q.toLowerCase());
 const results=[];
 for(const i of items){
   if(author&&author!==i.artist||subject&&!i.topics.includes(subject))continue;
   if(group&&!({focus:i.detail,test:i.detail&&i.row.test,strip:i.row.strip,overview:i.row.overview}[group]||!i.detail&&group===i.mode))continue;
   if(all[id]&&i.id!==id)continue;
   if(!all[id]&&!terms.every(w=>i.primary.has(w)||i.secondary.has(w)))continue;
   results.push([terms.filter(w=>i.primary.has(w)).length,i]);
 }
 results.sort((a,b)=>b[0]-a[0]);
 const length=results.length,pages=Math.ceil(length/count);
 page=Math.max(0,Math.min(pages-1,page));
 $('found').textContent=length+' / '+items.length;
 $('grid').replaceChildren(...results.slice(page*count,page*count+count).map(q=>tile(q[1])));
 if(!length)$('grid').append(el('p',tr('No matches. Remove a filter or try an ID.','Aucun résultat. Enlève un filtre ou essaie un identifiant.')));
 const pager=$('pages');pager.replaceChildren();if(pages<=1)return;
 const go=x=>{page=x;gallery();$('library').scrollIntoView()};
 const prev=action(tr('← Previous','← Précédente'),()=>go(page-1)),next=action(tr('Next →','Suivante →'),()=>go(page+1));
 prev.disabled=!page;next.disabled=page===pages-1;
 pager.append(prev,el('span',(page+1)+' / '+pages),next);
}
for(const id of ['search','publisher','topic','group'])$(id).oninput=()=>{page=0;gallery()};
$('reset').onclick=()=>{reset();gallery();$('search').focus()};

const categories={studios:['Styles','Styles'],subjects:['Model & staging','Modèles et scène'],pairs:['Two films','Deux films'],practice:['Controls','Variantes']};
function guide(){
 const g=Studies[manual][which],container=$('article'),body=el('div'),pictures=el('div',undefined,'views');
 const names=Studies[manual].map((r,k)=>[k,manual==='practice'?(lang==='fr'?r.name:r.en[0])+' · '+(lang==='fr'?r.focus:r.en[1]):r.name||r.title]);
 $('groups').replaceChildren(...Object.keys(categories).map(k=>action(tr(...categories[k])+' · '+Studies[k].length,()=>{
  manual=k;which=k==='studios'?2:0;practiceMode=0;guide();writeURL();
 },k===manual)));
 $('lineTitle').textContent=tr(...categories[manual]);
 pick('selector',names);$('selector').value=which;
 container.replaceChildren(body,pictures);
 if(manual==='practice'){
   const d=lang==='fr'?[g.name,g.focus,g.model,g.light]:g.en;
   body.append(el('h3',d[0]+' · '+d[1]));
   note(body,tr('Model','Modèle'),d[2]);note(body,tr('Light','Lumière'),d[3]);
   const links=el('div',undefined,'related');
   for(const key of g.refs)links.append(action(key+' · '+all[unify(key)].artist,()=>navigate(all[unify(key)])));
   body.append(links);pictures.className='';
   const switches=el('div',undefined,'pills');
   const labels={skin:['Skin','Skin'],face:['Rigged face','Visage animé'],accessories:['Accessories','Accessoires'],environment:['No fill','Sans appoint'],left:['Left','Gauche'],right:['Right','Droite']};
   const titles=[['Face','Visage'],['Accessories','Accessoires'],['Fill','Appoint'],['Light direction','Direction']];
   const options=[['skin','face'],['face','accessories'],['environment','left'],['left','right']];
   const [left,right]=options[practiceMode];
   titles.forEach((v,k)=>switches.append(action(tr(...v),()=>{practiceMode=k;guide()},k===practiceMode)));
   pictures.append(switches,split(g.views[left],g.views[right],tr(...labels[left]),tr(...labels[right])),
      el('p',tr('Original exercise · Le Raccourci, frame ','Essai original · Le Raccourci, image ')+g.n,'tip'));
   return;
 }
 body.lang='fr';
 if(manual==='pairs'){
    body.append(el('h3',g.label));
    note(body,'Point commun',g.idea);note(body,'Essai et vérification',g.check,'review');
    pictures.className+=' duo';
 }else{
    note(body,'Ce qui se voit',g.see);
    note(body,'Modèle',g.model);note(body,'Décor et lumière',g.place);note(body,'Mouvement',g.play);
    note(body,'À vérifier en lecture',g.check,'review');
 }
 const ids=g.refs.map(unify);
 for(const key of ids)pictures.append(tile(all[key]));
 if(ids.length>1){
    pictures.append(future(ids[0],ids[1],tr('Mix the first two','Croiser les deux premières')));
    pictures.append(el('p',tr('The sample spacing is a starting point. Check the actual gesture across each edit.','L’intervalle entre les images est un point de départ. Revois le geste autour de chaque coupe.'),'footnote'));
 }
}
$('selector').onchange=()=>{which=Number($('selector').value);guide();writeURL()};
function render(){
 document.documentElement.lang=lang;
 const alt=tr('fr','en');$('lang').lang=alt;$('lang').textContent=alt.toUpperCase();
 document.querySelectorAll('[data-en]').forEach(e=>e.textContent=e.dataset[lang]);
 $('home').href=$('lab').href='index.html?lang='+lang;
 filters();info();gallery();guide();
}
$('lang').onclick=()=>{lang=tr('fr','en');render();writeURL()};
window.addEventListener('popstate',()=>{
 const q=fromURL();
 lang=q.get('lang')==='fr'?'fr':'en';
 const record=all[unify(q.get('view')||'')]||all['fng-l1'];
 if(record.id!==current.id)navigate(record,false);
});
render();
})();
