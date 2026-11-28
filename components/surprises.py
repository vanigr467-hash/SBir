"""Secret cards, wish generator, gift box, future dreams (+ hidden heart) and the sisterhood quiz."""
import content as C
from utils import js
from .base import render
from .welcome import CSS as GIFT_CSS


# ------------------------------------------------------------------ secret cards
def render_cards():
    cards = "".join(
        f"<button class='flip' aria-label='Reveal secret message'><span class='in'>"
        f"<span class='face front'><span class='em'>💌</span><b>{t}</b><i>tap to open</i></span>"
        f"<span class='face back'><span>{m}</span></span></span></button>" for t, m in C.CARDS)
    body = f"""<h2 class="title">{C.CARDS_TITLE}</h2>
<p class="sub">Tap each card to reveal a little secret <span id="cnt" style="white-space:nowrap">(0/{len(C.CARDS)})</span></p>
<div class="grid">{cards}</div>"""
    css = """
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:20px;max-width:980px;margin:24px auto 0}
.flip{perspective:900px;border:0;background:none;padding:0;height:210px;cursor:pointer;font:inherit;color:inherit}
.in{position:relative;display:block;width:100%;height:100%;transition:transform .8s cubic-bezier(.3,1.2,.4,1);transform-style:preserve-3d}
.flip.on .in{transform:rotateY(180deg)}
.face{position:absolute;inset:0;border-radius:22px;backface-visibility:hidden;-webkit-backface-visibility:hidden;display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:8px;padding:18px;box-shadow:0 12px 30px rgba(170,110,190,.28)}
.front{background:linear-gradient(150deg,#fff,#ffe3ee);border:2px dashed #f4a9c4}
.front b{font-family:var(--hand);font-size:1.3rem;line-height:1.3;color:var(--ink)}
.front i{font-size:.85rem;color:var(--ink2);opacity:.8}.em{font-size:2rem}
.back{background:linear-gradient(150deg,#f6a8c6,#b79cf0);color:#fff;transform:rotateY(180deg);font-size:1.06rem;line-height:1.55;text-shadow:0 1px 6px rgba(120,50,110,.35)}
.flip:hover .front{box-shadow:0 18px 36px rgba(240,143,176,.5)}
"""
    script = """
var done=0,tot=$$('.flip').length;
$$('.flip').forEach(function(b){ b.onclick=function(){
  if(!b.classList.contains('on')){ b.classList.add('on'); done++; $('#cnt').textContent='('+done+'/'+tot+')'; burstAt(b,6);
    if(done===tot){ mark('cards'); confetti(120); $('#cnt').textContent='- all found! 💖'; } } else { b.classList.remove('on'); } }; });
"""
    render(body, script, css, height=600)


# ------------------------------------------------------------------ wish generator
def render_wishes():
    body = f"""<div class="wrap"><div class="wishcard glass" id="card"><div class="tag" id="tag">✨</div>
<p id="wish" class="hw">Press the button for a wish made just for you...</p></div>
<button class="btn" id="b">{C.WISH_BUTTON}</button></div>"""
    css = """
.wishcard{max-width:660px;margin:6px auto 12px;padding:30px 26px;min-height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.hw{font-family:var(--hand);font-size:clamp(1.25rem,4vw,1.75rem);line-height:1.55;margin:0;color:var(--ink)}
.tag{background:linear-gradient(135deg,#f08fb0,#b79cf0);color:#fff;border-radius:999px;padding:3px 16px;font-size:.9rem}
"""
    script = """
var W=__W__, bag=[], last=-1, n=0;
function next(){ if(!bag.length){ bag=W.map(function(_,i){return i}).sort(function(){return Math.random()-.5}); if(bag[0]===last) bag.push(bag.shift()); } last=bag.shift(); return W[last]; }
$('#b').onclick=function(){ var w=next(), c=$('#card'); c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop');
  $('#tag').textContent='✨ '+w[0]; $('#wish').textContent=w[1]; burstAt(c,8); if(++n===1) mark('wish'); if(n%5===0) confetti(80); };
""".replace("__W__", js(C.WISHES))
    render(body, script, css, height=320)


# ------------------------------------------------------------------ gift box
def render_gift():
    body = f"""<h2 class="title" style="font-size:clamp(1.5rem,4.4vw,2.3rem)">{C.GIFT_TITLE}</h2>
<div class="gift" id="gift" role="button" tabindex="0" aria-label="Open the gift" style="margin-top:50px"><div class="beam"></div><div class="lid"></div><div class="box"></div></div>
<div class="gmsg glass hidden" id="gm"></div><div class="hint">tap the box 🎀</div>"""
    css = GIFT_CSS + """
.gmsg{max-width:560px;margin:22px auto 4px;padding:20px 22px;font-family:var(--hand);font-size:clamp(1.15rem,3.6vw,1.5rem);line-height:1.5}
"""
    script = """
var S=__S__, k=0, gift=$('#gift'), busy=false;
async function pop(){ if(busy)return; busy=true; if(gift.classList.contains('open')){ gift.classList.remove('open'); await sleep(450); }
  gift.classList.add('open'); await sleep(450); var g=$('#gm'); g.textContent=S[k++%S.length]; g.classList.remove('hidden','pop'); void g.offsetWidth; g.classList.add('pop');
  burstAt(gift,10); confetti(90); mark('gift'); busy=false; }
gift.onclick=pop; gift.onkeydown=function(e){if(e.key==='Enter'||e.key===' ')pop();};
""".replace("__S__", js(C.GIFT_SURPRISES))
    render(body, script, css, height=470)


# ------------------------------------------------------------------ dreams + secret heart
def render_dreams():
    items = "".join(f"<div class='dr'><span>{e}</span><b>{t}</b></div>" for e, t in C.DREAMS)
    body = f"""<h2 class="title">{C.DREAMS_TITLE}</h2>
<div class="dgrid" id="dg">{items}</div>
<p class="closing glow" id="cl">{C.DREAMS_CLOSING}</p>
<div class="tiny">psst... one little heart on this page is hiding something <button id="sh" aria-label="A secret heart">💗</button></div>
<div class="bubble glass hidden" id="bb"><h3 class="hw2">{C.SECRET_HEART_TITLE}</h3><p>{C.SECRET_HEART_MESSAGE}</p></div>"""
    css = """
.dgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px;max-width:980px;margin:24px auto}
.dr{display:flex;align-items:center;gap:14px;text-align:left;padding:18px;border-radius:22px;background:rgba(255,255,255,.7);
  box-shadow:0 10px 28px rgba(170,110,190,.2);opacity:0;transform:translateY(26px) scale(.96);transition:opacity .7s,transform .7s cubic-bezier(.2,1.4,.4,1)}
.dr.show{opacity:1;transform:none}
.dr span{font-size:2.2rem;flex:none;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#ffe3ee,#eadcff)}
.dr b{font-size:1.1rem;line-height:1.35;color:var(--ink)}
.closing{max-width:760px;margin:20px auto 8px;padding:24px 22px;border-radius:26px;font-size:clamp(1.25rem,3.8vw,1.8rem);line-height:1.55;
  background:linear-gradient(135deg,rgba(240,143,176,.92),rgba(155,127,224,.92));box-shadow:0 0 44px rgba(240,143,176,.6);opacity:0;transition:opacity 1.2s .6s}
.closing.show{opacity:1}
.tiny{font-size:.82rem;color:var(--ink2);opacity:.7;margin-top:10px}
#sh{border:0;background:none;cursor:pointer;font-size:20px;animation:twinkle 2.4s infinite;padding:4px}
.bubble{max-width:520px;margin:14px auto 0;padding:18px 20px;animation:pop .6s both}
.bubble p{margin:6px 0 0;font-size:1.1rem;line-height:1.6}.hw2{font-family:var(--hand);font-size:1.5rem}
"""
    script = """
inView($('#dg'),function(){ $$('.dr').forEach(function(d,i){ setTimeout(function(){d.classList.add('show')},i*160); });
  setTimeout(function(){$('#cl').classList.add('show');},8*160+300); mark('dreams'); });
$('#sh').onclick=function(){ $('#bb').classList.remove('hidden'); burstAt(this,14); confetti(60); mark('heart'); fitFrame(); };
"""
    render(body, script, css, height=760)


# ------------------------------------------------------------------ quiz
def render_quiz():
    body = f"""<h2 class="title">{C.QUIZ_TITLE}</h2>
<div class="qcard glass" id="q"></div>"""
    css = """
.qcard{max-width:680px;margin:20px auto 0;padding:26px 20px;text-align:center}
.qn{color:var(--ink2);font-size:.95rem;margin-bottom:6px}.qt{font-size:clamp(1.15rem,3.6vw,1.5rem);line-height:1.45;margin:6px 0 16px}
.opt{display:block;width:100%;margin:9px 0;padding:13px 16px;border-radius:16px;border:2px solid #f0c6d8;background:#fff;color:var(--ink);font:inherit;font-size:1.05rem;cursor:pointer;transition:.2s}
.opt:hover:not(:disabled){transform:translateX(4px);border-color:#f08fb0}
.opt.ok{background:#d9f7e8;border-color:#5cc99a}.opt.no{background:#ffe1e6;border-color:#f07c8f}
.fb{min-height:1.6em;margin-top:10px;font-family:var(--hand);font-size:1.2rem}.big{font-size:3rem}
"""
    script = """
var Q=__Q__, R=__R__, i=0, score=0, q=$('#q');
function show(){
  if(i>=Q.length){ var m=R[0][1]; R.forEach(function(r){ if(score>=r[0]) m=r[1]; });
    q.innerHTML='<div class="big">'+(score===Q.length?'👑':'💖')+'</div><div class="qt">You scored '+score+' / '+Q.length+'</div><div class="fb">'+m+'</div><button class="btn" id="re">Play again</button>';
    $('#re').onclick=function(){i=0;score=0;show();}; confetti(score===Q.length?260:100); mark('quiz'); return; }
  var d=Q[i]; q.innerHTML='<div class="qn">Question '+(i+1)+' of '+Q.length+'</div><div class="qt"></div><div id="o"></div><div class="fb" id="fb"></div>';
  $('.qt').textContent=d[0];
  d[1].forEach(function(t,k){ var b=document.createElement('button'); b.className='opt'; b.textContent=t;
    b.onclick=function(){ $$('.opt').forEach(function(x){x.disabled=true}); var good=k===d[2]; if(good)score++; b.classList.add(good?'ok':'no');
      if(!good) $$('.opt')[d[2]].classList.add('ok'); $('#fb').textContent=(good?'Yes! ':'Not quite. ')+d[3];
      if(good) burstAt(b,8); setTimeout(function(){i++;show();},1900); };
    $('#o').appendChild(b); });
  fitFrame();
}
show();
""".replace("__Q__", js(C.QUIZ)).replace("__R__", js(C.QUIZ_RESULTS))
    render(body, script, css, height=560)
