const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const KEY="courtnotes-"+REPORT+"-drills";
let done=store.get(KEY)||{};
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
const IMGSRC=s=>(typeof IMG!=="undefined"?IMG[s]:`img/${s}.webp`);

/* tabs */
const tabs=[...document.querySelectorAll(".tabs a")],panels=[...document.querySelectorAll(".panel")];
const names=tabs.map(a=>a.dataset.tab);
function show(){let h=(location.hash||"").replace("#","");if(!names.includes(h))h=names[0];
 panels.forEach(p=>p.hidden=p.id!==h);tabs.forEach(a=>a.classList.toggle("on",a.dataset.tab===h));
 const on=document.querySelector(".tabs a.on");if(on)on.scrollIntoView({block:"nearest",inline:"center"});
 window.scrollTo({top:0});}
window.addEventListener("hashchange",show);show();

/* issues per player */
function drillHTML(d,id){return `<label class="drill" for="${id}"><input type="checkbox" id="${id}" data-k="${id}"${done[id]?" checked":""}><div><div class="dt">${esc(d.n)} <span class="dose">${esc(d.dose)}</span></div><div class="dd">${esc(d.x)}</div></div></label>`}
for(const [pk,p] of Object.entries(PLAYERS)){
 const host=document.getElementById("iss-"+pk);if(!host)continue;
 (p.issues||[]).forEach((it,i)=>{
  const el=document.createElement("article");el.className="issue";
  const sevCls=i<2?"sev":"mid";
  el.innerHTML=`<div class="viewer"><div class="stage"><img alt=""><span class="stamp"></span><span class="stamp dark phase"></span></div><p class="cap"></p><div class="thumbs" style="grid-template-columns:repeat(${Math.min(it.f.length,6)},minmax(0,1fr))"></div></div>
  <div class="body"><div class="ihead"><div class="rank">${i+1}</div><div><h3>${it.t}</h3><div class="meta"><span class="pill ${sevCls}">${it.sev}</span>${it.tags.map(t=>`<span class="pill">${t}</span>`).join("")}</div></div></div>
  <p>${it.p}</p><div class="cue"><b>Fix</b><span>${it.cue}</span></div><div class="drills">${it.d.map((d,j)=>drillHTML(d,`${pk}-i${i}d${j}`)).join("")}</div></div>`;
  host.appendChild(el);
  const img=el.querySelector(".stage img"),st=el.querySelector(".stage .stamp"),ph=el.querySelector(".phase"),cap=el.querySelector(".cap"),th=el.querySelector(".thumbs");
  function set(f){img.src=IMGSRC(f.s);img.alt=f.c;img.dataset.t=f.t;img.dataset.c=f.c;st.textContent=f.t;ph.textContent=f.ph;cap.textContent=f.c}
  function pick(k){img.style.opacity=.3;setTimeout(()=>{set(it.f[k]);img.style.opacity=1},90);th.querySelectorAll(".thumb").forEach((b,m)=>b.setAttribute("aria-pressed",m===k))}
  it.f.forEach((f,k)=>{const b=document.createElement("button");b.className="thumb";b.setAttribute("aria-label",`${f.t}: ${f.ph}`);b.setAttribute("aria-pressed",k===0);b.innerHTML=`<img src="${IMGSRC(f.s)}" alt=""><span>${f.t}</span>`;b.onclick=()=>pick(k);th.appendChild(b)});
  set(it.f[0]);
 });
 const pd=document.getElementById("drills-"+pk);if(pd&&p.extraDrills)pd.innerHTML=p.extraDrills.map((d,j)=>drillHTML(d,`${pk}-x${j}`)).join("");
}
const all=()=>[...document.querySelectorAll(".drill input")];
function prog(){const a=all(),n=a.filter(x=>x.checked).length;document.querySelectorAll(".drillcount").forEach(e=>e.textContent=`${n} of ${a.length} done`);document.querySelectorAll(".ring").forEach(r=>r.style.setProperty("--p",a.length?Math.round(n/a.length*100):0))}
document.addEventListener("change",e=>{if(e.target.matches(".drill input")){done[e.target.dataset.k]=e.target.checked;store.set(KEY,done);prog()}});
document.querySelectorAll(".reset").forEach(b=>b.onclick=()=>{done={};store.set(KEY,done);all().forEach(x=>x.checked=false);prog()});
prog();

/* courts */
document.querySelectorAll(".courtcard[data-court]").forEach(card=>{
 const POS=COURTS[card.dataset.court];if(!POS)return;let sc="smash",vw="now";
 const pA=card.querySelector(".pA"),pB=card.querySelector(".pB"),z1=card.querySelector(".z1"),z2=card.querySelector(".z2"),note=card.querySelector(".courtnote");
 function draw(){const p=POS[sc][vw];pA.style.transform=`translate(${p.A[0]}px,${p.A[1]}px)`;pB.style.transform=`translate(${p.B[0]}px,${p.B[1]}px)`;z1.style.opacity=p.z1||0;z2.style.opacity=p.z2||0;note.innerHTML=p.note;
  card.querySelectorAll("[data-sc]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.sc===sc));card.querySelectorAll("[data-vw]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.vw===vw))}
 card.querySelectorAll("[data-sc]").forEach(b=>b.onclick=()=>{sc=b.dataset.sc;draw()});card.querySelectorAll("[data-vw]").forEach(b=>b.onclick=()=>{vw=b.dataset.vw;draw()});
  card._setState=(s,v)=>{sc=s;vw=v;draw()};
 draw();
});

/* lightbox */
const lb=document.getElementById("lb");
document.addEventListener("click",e=>{const im=e.target.closest(".stage img, .stage, .sheet img, .sheet");if(!im||e.target.closest(".thumb"))return;const img=im.tagName==="IMG"?im:im.querySelector("img");if(!img)return;
 document.getElementById("lbimg").src=img.src;document.getElementById("lbimg").alt=img.alt;document.getElementById("lbt").textContent=img.dataset.t||"";document.getElementById("lbc").textContent=img.dataset.c||img.alt;lb.hidden=false;document.getElementById("lbclose").focus()});
const closeLb=()=>{lb.hidden=true};document.getElementById("lbclose").onclick=closeLb;lb.addEventListener("click",e=>{if(e.target===lb)closeLb()});document.addEventListener("keydown",e=>{if(e.key==="Escape")closeLb()});


/* v5.0 Theme Toggle, Rally Filter Pills & Confetti Burst */
(()=>{
  const navWrap=document.querySelector(".nav .wrap");
  if(navWrap && !document.querySelector(".theme-btn")){
    const tb=document.createElement("button");
    tb.className="theme-btn";
    tb.type="button";
    tb.title="Switch Light / Dark Court Mode";
    const sync=()=>{const d=document.documentElement.dataset.theme==="dark";tb.innerHTML=d?"☀️ Light":"🌙 Dark"};
    tb.onclick=()=>{
      const cur=document.documentElement.dataset.theme;
      document.documentElement.dataset.theme=cur==="dark"?"light":"dark";
      sync();
    };
    sync();
    navWrap.appendChild(tb);
  }

  document.querySelectorAll(".rfilter").forEach(bar=>{
    const btns=[...bar.querySelectorAll(".rf-btn")];
    const cnt=bar.querySelector(".rf-count");
    const host=bar.parentElement;
    const rows=[...host.querySelectorAll("tbody tr[data-cat]")];
    btns.forEach(b=>b.onclick=()=>{
      const f=b.dataset.filter;
      btns.forEach(x=>x.classList.toggle("on",x===b));
      let shown=0;
      rows.forEach(r=>{
        const cats=(r.dataset.cat||"").split(" ");
        const ok=(f==="all"||cats.includes(f));
        r.style.display=ok?"":"none";
        if(ok)shown++;
      });
      if(cnt)cnt.textContent=`Showing ${shown} of ${rows.length} rallies`;
    });
  });

  document.addEventListener("change",e=>{
    if(!e.target.matches(".drill input"))return;
    const a=[...document.querySelectorAll(".drill input")];
    if(a.length && a.every(x=>x.checked)){
      const banner=document.createElement("div");
      banner.className="fun-confetti";
      banner.style.cssText="position:fixed;bottom:20px;right:20px;z-index:60;background:var(--good);color:#fff;padding:12px 18px;border-radius:999px;font-weight:700;box-shadow:0 10px 25px rgba(0,0,0,.25);animation:fadeSlideUp .3s ease";
      banner.textContent="🏸🔥 All session self-tests completed! Ready for next game!";
      document.body.appendChild(banner);
      setTimeout(()=>banner.remove(),3600);
    }
  });
})();
