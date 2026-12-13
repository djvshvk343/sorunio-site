const menu=document.querySelector("header button");
function toggle(open){menu.setAttribute("aria-expanded",String(open))}
menu.onclick=()=>toggle(menu.getAttribute("aria-expanded")!=="true");
document.querySelector("main").onclick=document.querySelector("nav").onclick=()=>toggle(false);
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&menu.getAttribute("aria-expanded")==="true"){toggle(false);menu.focus()}});
if(window.IntersectionObserver){
 const observer=new IntersectionObserver(list=>list.forEach(e=>{if(e.isIntersecting){e.target.classList.remove("waiting");observer.unobserve(e.target)}}));
 document.querySelectorAll(".campaign").forEach(c=>{c.classList.add("waiting");observer.observe(c)});
}
const platforms=["instagram","x","youtube","tiktok"];
const source=new URLSearchParams(location.search).get("utm_source")?.toLowerCase();
function event(kind,el){
 const detail={kind,app:el?.dataset.id||document.body.dataset.app,source:platforms.includes(source)?source:"other",platform:el?.dataset.event==="social"||el?.dataset.event==="play_link"?el.hostname:"",device:innerWidth<761?"small":innerWidth<1100?"medium":"large"};
 window.dispatchEvent(new CustomEvent("studio-event",{detail}));
}
event("view");
document.querySelectorAll("[data-event]").forEach(a=>a.addEventListener("click",()=>event(a.dataset.event,a)));
document.querySelectorAll("video").forEach(v=>v.addEventListener("play",()=>event("play",v)));
document.querySelectorAll(".store img").forEach(i=>{const fallback=()=>i.replaceWith(document.createTextNode(i.alt+" ↗"));i.onerror=fallback;if(i.complete&&!i.naturalWidth)fallback()});
