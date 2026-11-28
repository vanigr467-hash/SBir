"""Full emotional finale: hugging sisters, fireworks, petals, the last hug."""
import content as C
from .base import render
from .sisters import SVG_CSS, sisters_svg


def render_finale():
    petals = "".join(f"<i style='left:{(i * 53) % 100}%;animation-delay:{-(i * 0.9) % 12}s;animation-duration:{9 + i % 6}s;font-size:{14 + i % 5 * 4}px'>🌸</i>"
                     for i in range(16))
    body = f"""<div class="fin" id="fin"><div class="pet" aria-hidden="true">{petals}</div>
<div class="inner">
  <div class="bigheart" id="bh">❤</div>
  <div class="sis" id="sis">{sisters_svg(True)}</div>
  <h1 class="glow ft">{C.FINALE_TITLE}</h1>
  <p class="fp">{C.FINALE_TEXT}</p>
  <button class="btn" id="hug">{C.FINALE_BUTTON}</button>
  <p class="fend glow hidden" id="end">{C.FINALE_END}</p>
</div></div>"""
    css = SVG_CSS + """
.fin{position:relative;overflow:hidden;border-radius:34px;padding:34px 16px 40px;color:#fff;
  background:radial-gradient(700px 400px at 50% 0%,#a0488f 0%,transparent 70%),linear-gradient(165deg,#5b2a68,#3a2b78 55%,#7c3a74);
  box-shadow:0 24px 70px rgba(100,40,120,.45)}
.pet i{position:absolute;top:-30px;font-style:normal;opacity:.8;animation:fall linear infinite}
@keyframes fall{0%{transform:translateY(-30px) rotate(0) translateX(0)}100%{transform:translateY(900px) rotate(360deg) translateX(60px)}}
.inner{position:relative;z-index:2;max-width:720px;margin:0 auto}
.bigheart{font-size:84px;line-height:1;color:#ff5f95;animation:beat 1.4s infinite;text-shadow:0 0 22px #ff8fb8,0 0 50px #ff8fb8,0 0 90px #c9a2f5}
.sis{max-width:400px;margin:0 auto;transition:transform .8s cubic-bezier(.2,1.5,.4,1)}
.sis.hugging{transform:scale(1.09)}
.sis.hugging .sx-all{animation:squeeze 1.1s ease-in-out 3}
@keyframes squeeze{0%,100%{transform:scale(1)}50%{transform:scale(1.045,.97)}}
.ft{font-size:clamp(1.8rem,6.5vw,3.3rem);line-height:1.25;margin:.4rem 0 .7rem}
.fp{font-size:clamp(1.05rem,3vw,1.3rem);line-height:1.7;margin:0 auto 1.3rem;color:#ffe9f4;max-width:620px}
.fend{font-size:clamp(1.3rem,4.6vw,2.1rem);line-height:1.5;margin:1.3rem 0 0;animation:fadeIn 1.6s both}
.fin .btn{font-size:1.15rem;padding:1rem 2rem}
"""
    script = """
var fin=$('#fin'), hugging=false;
inView(fin,function(){ fireworks(6); petals(60); confetti(180); bigHearts(24); });
$('#hug').onclick=async function(){
  var s=$('#sis'); s.classList.remove('hugging'); void s.offsetWidth; s.classList.add('hugging');
  bigHearts(170); fireworks(4); burstAt(s,20); await sleep(700); confetti(220); petals(50);
  var e=$('#end'); e.classList.remove('hidden'); fitFrame(); try{e.scrollIntoView({behavior:'smooth',block:'center'});}catch(x){}
  this.textContent='Another hug 🤗';
};
"""
    render(body, script, css, height=860)
