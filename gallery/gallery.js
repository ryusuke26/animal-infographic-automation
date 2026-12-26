"use strict";
const $ = id => document.getElementById(id);
const items = JSON.parse($("data").textContent);
const featured = items.find(i=>i.id==="2026-12-19-capybara");
const icons = {
  book:'<path d="M6 4q0-1 1-1h10q1 0 1 1v17l-6-4-6 4Z"/>',
  find:'<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',
  dice:'<rect x="3" y="3" width="18" height="18" rx="4"/><path stroke-width="3" d="M8 8h.01M12 12h.01M16 16h.01"/>',
  arrow:'<path d="M3 12h17m-7-7 7 7-7 7"/>',
  open:'<path d="M6 18 18 6M6 6h12v12"/>',
  x:'<path d="m6 6 12 12M18 6 6 18"/>'
};
function icon(name){
  return '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+icons[name]+'</svg>';
}
const labels={
  group:["分類","Group"],areas:["地域","Region"],medium:["画風","Art style"],status:["保全状況","Status"],
  Mammals:"哺乳類",Birds:"鳥類",Reptiles:"爬虫類",Amphibians:"両生類",Fishes:"魚類",Insects:"昆虫",
  "Other invertebrates":"その他の無脊椎動物",Plants:"植物","Fungi and lichens":"菌類・地衣類",
  Asia:"アジア",Europe:"ヨーロッパ",Africa:"アフリカ",Oceania:"オセアニア",Ocean:"海洋",
  "North America":"北米","South America":"南米","Central America":"中米・カリブ",
  Print:"版画",Pastel:"クレヨン・パステル",Watercolor:"水彩・水墨",Drawing:"素描",Gouache:"ガッシュ",Collage:"コラージュ",
  LC:["低懸念","Least Concern"],NT:["準絶滅危惧","Near Threatened"],VU:["危急","Vulnerable"],
  EN:["危機","Endangered"],CR:["深刻な危機","Critically Endangered"],DD:["情報不足","Data Deficient"],
  EX:["絶滅","Extinct"],EW:["野生絶滅","Extinct in the Wild"]
};
let lang="ja", favorites=false, list=[], index=0, shown=0, saved=new Set();
try{saved=new Set(JSON.parse(localStorage.getItem("fieldGuideStars")||"[]"))}catch{}
const t=(ja,en)=>lang==="ja"?ja:en;
const label=k=>Array.isArray(labels[k])?t(...labels[k]):t(labels[k]||k,k);
const attr=(node,val)=>node.setAttribute("aria-pressed",String(val));
const filters=["group","areas","status","medium"];
const metaText=(key,val)=>key==="status"?val+" · "+label(val):label(val);
const fold=s=>s.normalize("NFKC").toLowerCase().replace(/[ぁ-ゖ]/g,c=>String.fromCharCode(c.charCodeAt(0)+96)).replace(/[\s’'・-]/g,"");
function selection(id,options,title){
  const s=$(id), old=s.value;
  s.replaceChildren(...options.map(([v,k])=>new Option(k,v)));
  s.setAttribute("aria-label",title);
  if(options.some(([v])=>v===old))s.value=old;
}
function localize(){
  document.documentElement.lang=lang;
  document.title=$("brand").textContent=t("世界の生きもの図鑑","Wildlife Atlas");
  for (const id of ["ja","en","vja","ven"])attr($(id),id.endsWith(lang));
  $("saved").innerHTML=icon("book")+"<span>"+t("お気に入り","Saved")+"</span>";
  $("saved").ariaLabel=t("お気に入り","Saved");
  $("search").placeholder=t("和名・英名・学名で検索","Search by common or scientific name");
  $("search").ariaLabel=$("search").placeholder;
  $("random").innerHTML=icon("dice")+t("ランダムに出会う","Surprise me");
  $("clear").textContent=t("条件をクリア ×","Clear filters ×");
  $("note").textContent=t("保全状況は制作時の資料に基づくよ。地域と画風は検索用の目安。","Status reflects the archived work. Region and medium are browsing tags.");
  $("topLink").textContent=t("上に戻る ↑","Back to top ↑");
  $("close").ariaLabel=t("閉じる","Close");
  $("close").innerHTML=icon("x");
  $("original").innerHTML=t("原寸で開く","Full size")+icon("open");
  $("prev").textContent=t("← 前へ","← Prev");
  $("next").textContent=t("次へ →","Next →");
  for(const k of filters){
    const options=[...new Set(items.flatMap(i=>i[k]).filter(Boolean))].sort().map(v=>[v,metaText(k,v)]);
    if(items.some(i=>!i[k].length))options.push(["?",t("記録なし・未分類","Unclassified")]);
    selection(k,[["",label(k)],...options],label(k));
  }
  selection("sort",[["new",t("新しい順","Newest")],["old",t("古い順","Oldest")],["name",t("名前順","Name")]],t("並び順","Sort by"));
  if(featured){
    $("species").textContent=featured[lang];
    $("latin").textContent=featured.latin;
    $("lead").textContent=featured[lang+"Hook"]||"";
    $("explore").innerHTML=t("作品を見る","View poster")+icon("arrow");
    document.querySelector(".illustration").style.backgroundImage='url("'+featured.jaImg+'")';
  }
}
function mark(btn,item){
  btn.innerHTML=icon("book");
  attr(btn,saved.has(item.id));
  btn.ariaLabel=item[lang]+(saved.has(item.id)?t("をお気に入りから外す"," · Unsave"):t("をお気に入りに追加"," · Save"));
  btn.onclick=()=>{
    if(saved.has(item.id))saved.delete(item.id);else saved.add(item.id);
    try{localStorage.setItem("fieldGuideStars",JSON.stringify([...saved]))}catch{}
    mark(btn,item);
    if(!$("viewer").open&&favorites)render();
    else if($("viewer").open){
      const gridMark=$("grid").children[index]?.querySelector(".mark");
      if(gridMark)mark(gridMark,item);
    }
  };
}
function more(){
  const end=Math.min(list.length,shown+30);
  for(let n=shown;n<end;n++){
    const item=list[n], card=document.createElement("article");
    card.innerHTML='<button class="card"><img loading="lazy" alt=""><small></small><strong></strong><i></i></button><button class="mark"></button>';
    const img=card.querySelector("img");
    img.src=item[lang+"Thumb"];
    card.querySelector("small").textContent=label(item.group);
    card.querySelector("strong").textContent=item[lang];
    card.querySelector("i").textContent=item.latin;
    card.firstChild.onclick=()=>show(n);
    mark(card.lastChild,item);
    $("grid").append(card);
  }
  shown=end;
  $("more").hidden=shown>=list.length;
  $("more").textContent=t("もっと見る","Show more")+"  "+shown+" / "+list.length;
}
function render(limit=0){
  const q=fold($("search").value);
  for(const k of filters)$(k).classList.toggle("active",!!$(k).value);
  const active=!!q||favorites||filters.some(k=>$(k).value);
  $("feature").hidden=active||!featured;
  $("resetRow").hidden=!active;
  attr($("saved"),favorites);
  $("heading").textContent=favorites?t("お気に入り","Saved"):t("作品一覧","Collection");
  list=items.filter(i=>(!favorites||saved.has(i.id))&&fold(i.aliases+" "+i.latin).includes(q)&&filters.every(k=>{
    const v=$(k).value;
    return !v||(v==="?"?!i[k].length:[i[k]].flat().includes(v));
  }));
  if($("sort").value==="old")list.reverse();
  if($("sort").value==="name")list.sort((a,b)=>a[lang].localeCompare(b[lang],lang));
  $("total").textContent=list.length+t(" 件"," works");
  $("empty").hidden=!!list.length;
  $("empty").textContent=favorites&&!saved.size?t("しおりを押すとここに保存できるよ。","Bookmark a poster to save it here."):t("条件に合う作品が見つからなかったよ。","No matches. Try another search.");
  $("random").disabled=!list.length;
  $("grid").replaceChildren();
  shown=0;
  do{more()}while(shown<Math.min(limit,list.length));
}
function show(n){
  index=(n+list.length)%list.length;
  const i=list[index];
  $("full").src=i[lang+"Img"];
  $("full").alt=i[lang+"Alt"]||i[lang]+" / "+i.latin;
  $("original").href=i[lang+"Img"];
  $("no").textContent=i.day.replaceAll("-","  /  ");
  $("detailName").textContent=i[lang];
  $("sci").textContent=i.latin;
  $("hook").textContent=i[lang+"Hook"]||"";
  $("meta").replaceChildren();
  for(const k of filters){
    if(!i[k].length)continue;
    const dt=document.createElement("dt"),dd=document.createElement("dd");
    dt.textContent=label(k);
    dd.textContent=[i[k]].flat().map(v=>metaText(k,v)).join(t("・",", "));
    $("meta").append(dt,dd);
  }
  mark($("save"),i);
  $("count").textContent=index+1+" / "+list.length;
  $("prev").disabled=$("next").disabled=list.length===1;
  if(!$("viewer").open)$("viewer").showModal();
  $("viewer").scrollTop=0;
}
$("searchBox").insertAdjacentHTML("afterbegin",icon("find"));
for(const id of ["ja","en","vja","ven"])$(id).onclick=()=>{
  lang=id.slice(-2);
  localize();
  if($("viewer").open)show(index);else render(shown);
};
$("explore").onclick=()=>show(list.indexOf(featured));
$("random").onclick=()=>show(Math.floor(Math.random()*list.length));
$("more").onclick=more;
$("search").oninput=()=>render();
for(const k of [...filters,"sort"])$(k).onchange=()=>render();
$("saved").onclick=()=>{favorites=!favorites;render()};
$("clear").onclick=()=>{for(const k of [...filters,"search"])$(k).value="";favorites=false;render()};
$("close").onclick=()=>$("viewer").close();
$("viewer").onclick=e=>{if(e.target===$("viewer"))$("viewer").close()};
$("viewer").onclose=()=>render(shown);
$("prev").onclick=()=>show(index-1);
$("next").onclick=()=>show(index+1);
$("viewer").onkeydown=e=>{
  if(e.key==="ArrowRight")show(index+1);
  if(e.key==="ArrowLeft")show(index-1);
};
localize();
render();
