"""Envelope -> opens -> handwritten letter typed out character by character."""
import content as C
from utils import js
from .base import render

CSS = """
.envw{height:250px;display:flex;align-items:center;justify-content:center;margin-top:10px;perspective:900px}
.env{position:relative;width:290px;height:190px;cursor:pointer;animation:floaty 3.2s ease-in-out infinite;filter:drop-shadow(0 16px 22px rgba(170,100,140,.35))}
.env .back{position:absolute;inset:0;background:#ffc9da;border-radius:8px}
.env .paper{position:absolute;left:16px;right:16px;top:14px;height:150px;background:#fffdf8;border-radius:5px;transition:transform .9s .35s;z-index:1}
.env .paper:after{content:'Sirigaa ❤';position:absolute;left:0;right:0;top:36px;font-family:var(--hand);font-size:1.4rem;color:var(--gold)}
.env .front{position:absolute;inset:0;background:#ffdce8;border-radius:8px;z-index:2;clip-path:polygon(0 0,50% 58%,100% 0,100% 100%,0 100%)}
.env .flap{position:absolute;left:0;right:0;top:0;height:112px;background:#ffb3cb;z-index:3;clip-path:polygon(0 0,100% 0,50% 100%);
  transform-origin:top;transition:transform .8s,z-index 0s .4s;border-radius:8px 8px 0 0}
.env .seal{position:absolute;left:50%;top:84px;margin-left:-19px;z-index:4;width:38px;height:38px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#ff8fb0,#d93a6b);color:#fff;font-size:20px;line-height:38px;box-shadow:0 3px 8px rgba(0,0,0,.25);transition:opacity .3s}
.env.open{animation:none}
.env.open .flap{transform:rotateX(180deg);z-index:0}
.env.open .seal{opacity:0}
.env.open .paper{transform:translateY(-62px)}
.hint{color:var(--ink2);margin-top:4px}
.letter{max-width:720px;margin:12px auto 0;padding:14px 14px 18px;animation:pop .7s both}
.sheet{max-height:440px;overflow-y:auto;text-align:left;padding:16px 22px;border-radius:14px;background:#fffdf7;
  background-image:repeating-linear-gradient(transparent 0 33px,rgba(205,180,246,.45) 33px 34px);
  box-shadow:inset 0 0 40px rgba(240,180,200,.25);scroll-behavior:smooth}
#txt{font-family:var(--hand);font-size:clamp(1.05rem,3.4vw,1.28rem);line-height:34px;color:#5a3350;white-space:pre-wrap;word-wrap:break-word}
.ch{animation:ink .5s both}
@keyframes ink{from{opacity:0;filter:blur(3px);transform:translateY(3px)}to{opacity:1;filter:none;transform:none}}
.caret{display:inline-block;width:2px;height:1.1em;background:var(--rose);vertical-align:-3px;animation:twinkle .8s infinite}
.endheart{font-size:64px;margin:10px 0 0;color:#f0507f;animation:beat 1.5s infinite;text-shadow:0 0 18px #ff8fb8,0 0 40px #ff8fb8,0 0 70px #cdb4f6}
.sheet::-webkit-scrollbar{width:8px}.sheet::-webkit-scrollbar-thumb{background:#e6c5ff;border-radius:8px}
"""


def render_letter():
    body = f"""
<h2 class="title">{C.LETTER_CLOSED_TITLE}</h2>
<div class="envw"><div class="env" id="env" role="button" tabindex="0" aria-label="Open the letter">
  <div class="back"></div><div class="paper"></div><div class="front"></div><div class="flap"></div><div class="seal">❤</div></div></div>
<div class="hint" id="hint">Tap the envelope to open it</div>
<div class="letter glass hidden" id="letter">
  <div class="sheet" id="sheet"><span id="txt"></span><span class="caret" id="caret"></span></div>
  <div id="endHeart" class="hidden"><div class="endheart">❤</div></div>
  <div style="margin-top:8px">
    <button class="btn soft" id="skip">Show it all ✨</button>
    <button class="btn hidden" id="again">Read It Again ❤️</button>
  </div>
</div>"""
    script = """
var TEXT=__TEXT__, token=0, skipNow=false, auto=true, opened=false;
var sheet=$('#sheet'), txt=$('#txt'), caret=$('#caret');
var seg=(window.Intl&&Intl.Segmenter)?Array.from(new Intl.Segmenter(undefined,{granularity:'grapheme'}).segment(TEXT),function(s){return s.segment}):Array.from(TEXT);
['wheel','touchmove'].forEach(function(ev){sheet.addEventListener(ev,function(){auto=false;},{passive:true});});
function sprinkle(){ var r=sheet.getBoundingClientRect(); burstHearts(r.left+30+Math.random()*(r.width-60), r.bottom-20, 3); }
async function type(){
  var my=++token; skipNow=false; auto=true; txt.innerHTML=''; $('#again').classList.add('hidden'); $('#endHeart').classList.add('hidden');
  $('#skip').classList.remove('hidden'); caret.style.display='inline-block'; sheet.scrollTop=0;
  var lastH=0;
  for(var i=0;i<seg.length;i++){
    if(my!==token)return; var c=seg[i], s=document.createElement('span'); s.className='ch'; s.textContent=c; txt.appendChild(s);
    if(skipNow){ s.style.animation='none'; if(i%40===0) await sleep(0); continue; }
    if(auto) sheet.scrollTop=sheet.scrollHeight;
    var now=Date.now(); if(now-lastH>900){lastH=now; sprinkle();}
    await sleep(c==='\\n'?260:(',;'.indexOf(c)>=0?150:(c==='.'?70:(c==='!'?180:22))));
  }
  if(my!==token)return; sheet.scrollTop=sheet.scrollHeight;
  caret.style.display='none'; $('#skip').classList.add('hidden'); $('#endHeart').classList.remove('hidden');
  $('#again').classList.remove('hidden'); mark('letter'); fitFrame();
  var r=$('#endHeart').getBoundingClientRect(); burstHearts(r.left+r.width/2,r.top+30,14); confetti(90);
}
async function openEnv(){
  if(opened)return; opened=true; $('#env').classList.add('open'); $('#hint').classList.add('hidden');
  await sleep(1300); $('#env').parentNode.classList.add('hidden'); var l=$('#letter'); l.classList.remove('hidden'); fitFrame();
  l.scrollIntoView&&0; type();
}
$('#env').onclick=openEnv; $('#env').onkeydown=function(e){if(e.key==='Enter'||e.key===' ')openEnv();};
$('#skip').onclick=function(){skipNow=true;};
$('#again').onclick=function(){sheet.scrollTop=0; type();};
""".replace("__TEXT__", js(C.LETTER))
    render(body, script, CSS, height=720)
