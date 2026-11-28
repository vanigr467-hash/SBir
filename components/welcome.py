"""Opening screen: animated gift box, sisters, glowing stars and the 'Open Your Surprise' button."""
import content as C
from .base import render
from .sisters import SVG_CSS, sisters_svg

CSS = SVG_CSS + """
body{padding-top:24px}
.stars span{position:absolute;color:#fff;text-shadow:0 0 10px #f08fb0,0 0 18px #cdb4f6;animation:twinkle 3s infinite}
.stage{position:relative;display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:center;gap:10px 40px;margin:12px auto 6px;max-width:900px}
.sis{width:min(380px,92%)}
.gift{position:relative;width:190px;height:190px;margin:0 auto;cursor:pointer;animation:floaty 3s ease-in-out infinite}
.gift:hover .lid{transform:translateY(-4px) rotate(-2deg)}
.box{position:absolute;left:14px;right:14px;bottom:0;height:120px;border-radius:10px 10px 16px 16px;
  background:linear-gradient(160deg,#ffb3cf,#f08fb0);box-shadow:0 14px 28px rgba(220,100,150,.4),inset 0 -10px 0 rgba(0,0,0,.05)}
.box:before{content:'';position:absolute;left:50%;top:0;bottom:0;width:30px;margin-left:-15px;background:linear-gradient(90deg,#fff3c9,#ffe08a,#fff3c9)}
.lid{position:absolute;left:4px;right:4px;bottom:112px;height:44px;border-radius:12px;background:linear-gradient(160deg,#ffc7dc,#f5a0c0);
  box-shadow:0 6px 14px rgba(220,100,150,.35);transition:transform 1.1s cubic-bezier(.3,1.4,.5,1),opacity 1.1s;transform-origin:left bottom;z-index:3}
.lid:before{content:'';position:absolute;left:50%;top:0;bottom:0;width:30px;margin-left:-15px;background:linear-gradient(90deg,#fff3c9,#ffe08a,#fff3c9)}
.lid:after{content:'🎀';position:absolute;left:50%;top:-34px;transform:translateX(-50%);font-size:46px;filter:drop-shadow(0 3px 4px rgba(0,0,0,.18))}
.beam{position:absolute;left:50%;bottom:110px;width:150px;height:0;margin-left:-75px;background:linear-gradient(to top,rgba(255,240,180,.95),rgba(255,255,255,0));
  clip-path:polygon(20% 100%,80% 100%,100% 0,0 0);transition:height 1s;z-index:1;filter:blur(2px)}
.gift.open .lid{transform:translate(-50px,-120px) rotate(-38deg);opacity:0}
.gift.open .beam{height:230px}
.gift.open{animation:none}
.cta{margin-top:18px}
.hint{font-size:.95rem;color:var(--ink2);margin-top:6px;opacity:.85}
"""


def render_welcome():
    stars = "".join(
        f"<span style='left:{x}%;top:{y}%;font-size:{s}px;animation-delay:{d}s'>✦</span>"
        for x, y, s, d in [(6, 8, 20, 0), (18, 30, 14, .7), (30, 6, 12, 1.2), (72, 10, 22, .4), (88, 26, 16, 1.8),
                           (94, 62, 12, 2.2), (4, 64, 16, 1.5), (50, 2, 14, 2.6), (80, 78, 14, .9), (14, 85, 18, 2)])
    body = f"""
<div class="stars" aria-hidden="true">{stars}</div>
<h1 class="title pop" style="font-size:clamp(2.1rem,7vw,3.8rem)">{C.WELCOME_TITLE}</h1>
<p class="sub fade-in">{C.WELCOME_SUBTITLE}</p>
<div class="stage">
  <div class="sis">{sisters_svg(False)}</div>
  <div class="gift" id="gift" role="button" tabindex="0" aria-label="Gift box"><div class="beam"></div><div class="lid"></div><div class="box"></div></div>
</div>
<button class="btn cta" id="open">{C.WELCOME_BUTTON}</button>
<div class="hint" id="hint">(tap the gift or the button)</div>"""
    script = """
var opened=false, gift=$('#gift');
function enter(){
  try{
    var d=window.parent.document, b=d.querySelector('.st-key-enter_btn button');
    if(!b){ d.querySelectorAll('button').forEach(function(x){ if(!b && x.innerText.indexOf('Enter the surprise')>-1) b=x; }); }
    if(b){ b.click(); return; }
    d.body.classList.add('show-enter');
  }catch(e){}
  $('#hint').textContent='Tap "Enter the surprise" below 💖';
}
async function openGift(){
  if(opened)return; opened=true; $('#open').classList.add('hidden'); $('#hint').textContent='✨ 🎁 ✨';
  var s=SIR(); if(s) s.music.play();
  gift.classList.add('open'); await sleep(500); confetti(340); bigHearts(40); await sleep(900); fireworks(3);
  await sleep(1700); enter();
}
$('#open').onclick=openGift; gift.onclick=openGift;
gift.onkeydown=function(e){ if(e.key==='Enter'||e.key===' ') openGift(); };
"""
    render(body, script, CSS, height=720)
