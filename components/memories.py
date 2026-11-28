"""Polaroid photo gallery + slideshow."""
import html

import content as C
from utils import gallery_items, js
from .base import render

CSS = """
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:28px 22px;max-width:1000px;margin:26px auto 0;padding:6px}
.pol{background:#fff;border:0;padding:12px 12px 10px;border-radius:6px;cursor:pointer;font:inherit;color:inherit;box-shadow:0 10px 26px rgba(150,100,170,.28);
  transition:transform .35s cubic-bezier(.2,1.4,.4,1),box-shadow .35s;transform:rotate(var(--r))}
.pol:nth-child(3n+1){--r:-2.2deg}.pol:nth-child(3n+2){--r:1.6deg}.pol:nth-child(3n){--r:-.8deg}
.pol:hover{transform:rotate(0) scale(1.06) translateY(-6px);box-shadow:0 22px 44px rgba(240,143,176,.5);z-index:2}
.pol img{display:block;width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:3px;background:#f4e8ef}
.pol span{display:block;font-family:var(--hand);font-size:1.08rem;min-height:2.6em;padding-top:9px;line-height:1.35;color:var(--ink)}
.slide{max-width:760px;margin:20px auto 0;padding:16px 16px 12px;animation:pop .6s both}
.slide .frame{background:#fff;padding:12px 12px 8px;border-radius:8px;box-shadow:0 14px 34px rgba(150,100,170,.3);display:inline-block;max-width:100%}
.slide img{display:block;max-width:100%;max-height:440px;border-radius:4px;transition:opacity .4s;margin:auto}
.slide .sc{font-family:var(--hand);font-size:1.3rem;min-height:2em;padding-top:8px}
.ctl .btn{padding:.55rem 1.1rem}.ownerhint{font-size:.85rem;color:var(--ink2);margin-top:14px}
"""


def render_gallery(owner: bool = False):
    items = gallery_items()
    cards = "".join(
        f"<button class='pol' data-i='{i}' aria-label='Open photo {i + 1}'><img loading='lazy' src='{it['src']}' alt=''/>"
        f"<span>{html.escape(it['caption'])}</span></button>" for i, it in enumerate(items))
    hint = ("<div class='ownerhint'>Owner view: these are placeholders. Drop your photos into <b>assets/photos/</b> "
            "(or use ?owner=1 → Owner's corner).</div>") if owner and not items[0]["name"] else ""
    body = f"""<h2 class="title">{C.GALLERY_TITLE}</h2>
<div style="margin-top:12px"><button class="btn" id="ss">▶ Start slideshow</button></div>
<div class="slide glass hidden" id="sl"><div class="frame"><img id="si" alt=""/><div class="sc" id="sc"></div></div>
  <div class="ctl"><button class="btn soft" id="pv" aria-label="Previous">⏮</button><button class="btn" id="pp">⏸ Pause</button>
  <button class="btn soft" id="nx" aria-label="Next">⏭</button><button class="btn soft" id="cl">✕ Close</button></div></div>
<div class="grid">{cards}</div>{hint}"""
    script = """
var P=__P__, k=0, timer=null, playing=false, sl=$('#sl'), si=$('#si');
function setImg(i){ k=(i+P.length)%P.length; si.style.opacity=0; setTimeout(function(){ si.src=P[k].src; $('#sc').textContent=P[k].caption; si.style.opacity=1; fitFrame(); },280); }
function play(){ playing=true; $('#pp').textContent='⏸ Pause'; clearInterval(timer); timer=setInterval(function(){setImg(k+1)},3600); }
function pause(){ playing=false; $('#pp').textContent='▶ Play'; clearInterval(timer); }
function open_(i,auto){ sl.classList.remove('hidden'); setImg(i); auto?play():pause(); mark('gallery'); setTimeout(function(){ try{sl.scrollIntoView({behavior:'smooth',block:'center'});}catch(e){} fitFrame(); },350); }
$('#ss').onclick=function(){open_(0,true); confetti(40);};
$('#pp').onclick=function(){playing?pause():play();}; $('#pv').onclick=function(){setImg(k-1)}; $('#nx').onclick=function(){setImg(k+1)};
$('#cl').onclick=function(){pause(); sl.classList.add('hidden'); fitFrame();};
$$('.pol').forEach(function(b){ b.onclick=function(){ open_(parseInt(b.dataset.i),false); burstAt(b,6); }; });
""".replace("__P__", js([{"src": i["src"], "caption": i["caption"]} for i in items]))
    render(body, script, CSS, height=900)
