"""The animated two-sisters illustration (pure SVG + CSS, works offline)."""
import content as C
from utils import hero_media
from .base import render

SVG_CSS = """
.sx{width:100%;height:auto;display:block;overflow:visible}
.sx-all{animation:sxBob 4.2s ease-in-out infinite}
.sx-eye{transform-box:fill-box;transform-origin:center;animation:sxBlink 5s infinite}
.sx-h{opacity:0;animation:sxUp 4.5s ease-in infinite}
.sx-tw{animation:twinkle 2.6s infinite}
@keyframes sxBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes sxBlink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}
@keyframes sxUp{0%{opacity:0;transform:translateY(0) scale(.6)}20%{opacity:.95}100%{opacity:0;transform:translateY(-70px) scale(1.15)}}
"""


def sisters_svg(hug: bool = False) -> str:
    dx = -34 if hug else 0
    bx = 250 + dx
    skin, hairA, hairB = "#ffdfcc", "#5b3a4e", "#7a4a3a"
    heart = "M0 6 C-10 -8 -24 6 0 24 C24 6 10 -8 0 6Z"
    hearts = "".join(
        f"<path class='sx-h' d='{heart}' fill='{c}' transform='translate({x},{y}) scale({s})' style='animation-delay:{d}s'/>"
        for x, y, s, c, d in [(190 + dx / 2, 40, .7, "#f06a9a", 0), (150 + dx / 2, 55, .5, "#b79cf0", 1.5),
                              (235 + dx / 2, 55, .55, "#ffb3cf", 3)])
    stars = "".join(f"<text class='sx-tw' x='{x}' y='{y}' font-size='{s}' fill='#fff' style='animation-delay:{d}s'>✦</text>"
                    for x, y, s, d in [(30, 60, 18, 0), (380, 90, 22, .8), (60, 200, 14, 1.4), (360, 230, 16, 2)])
    return f"""
<svg class="sx" viewBox="0 0 420 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two sisters hugging">
<defs>
 <linearGradient id="dA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb3cf"/><stop offset="1" stop-color="#f08fb0"/></linearGradient>
 <linearGradient id="dB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dcc9ff"/><stop offset="1" stop-color="#b79cf0"/></linearGradient>
 <radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>
<circle cx="210" cy="170" r="150" fill="url(#gl)"/>
{stars}
<ellipse cx="210" cy="304" rx="140" ry="9" fill="#b58aa8" opacity=".25"/>
<g class="sx-all">
 <g>
  <path d="M108,112 C100,58 130,44 150,44 C170,44 200,58 192,112 L198,196 C180,206 120,206 102,196 Z" fill="{hairA}"/>
  <rect x="142" y="128" width="16" height="16" fill="{skin}"/>
  <path d="M126,140 L174,140 L206,264 L94,264 Z" fill="url(#dA)"/>
  <path d="M126,140 L174,140 L170,152 Q150,162 130,152 Z" fill="#fff" opacity=".55"/>
  <rect x="124" y="262" width="17" height="30" rx="7" fill="{skin}"/><rect x="159" y="262" width="17" height="30" rx="7" fill="{skin}"/>
  <ellipse cx="132" cy="294" rx="14" ry="7" fill="#c98a8f"/><ellipse cx="168" cy="294" rx="14" ry="7" fill="#c98a8f"/>
  <circle cx="150" cy="100" r="36" fill="{skin}"/>
  <path d="M113,100 C115,60 185,60 187,100 C172,84 150,80 113,100Z" fill="{hairA}"/>
  <ellipse class="sx-eye" cx="137" cy="105" rx="3.6" ry="4.6" fill="#4a2c3f"/><ellipse class="sx-eye" cx="163" cy="105" rx="3.6" ry="4.6" fill="#4a2c3f"/>
  <circle cx="127" cy="117" r="6.5" fill="#ff9fba" opacity=".6"/><circle cx="173" cy="117" r="6.5" fill="#ff9fba" opacity=".6"/>
  <path d="M141,118 Q150,128 159,118" stroke="#c4566f" stroke-width="2.6" fill="none" stroke-linecap="round"/>
  <path d="M176,66 l12,-8 l-2,14z M176,66 l-8,-10 l-3,13z" fill="#ff8fb8"/><circle cx="176" cy="66" r="4" fill="#f06a9a"/>
 </g>
 <g transform="translate({dx},0)">
  <circle cx="214" cy="128" r="14" fill="{hairB}"/><circle cx="286" cy="128" r="14" fill="{hairB}"/>
  <circle cx="214" cy="114" r="4.5" fill="#f06a9a"/><circle cx="286" cy="114" r="4.5" fill="#f06a9a"/>
  <rect x="242" y="152" width="16" height="14" fill="{skin}"/>
  <path d="M228,160 L272,160 L300,270 L200,270 Z" fill="url(#dB)"/>
  <path d="M228,160 L272,160 L268,171 Q250,180 232,171 Z" fill="#fff" opacity=".55"/>
  <rect x="226" y="268" width="15" height="26" rx="6" fill="{skin}"/><rect x="259" y="268" width="15" height="26" rx="6" fill="{skin}"/>
  <ellipse cx="233" cy="296" rx="13" ry="6.5" fill="#9b7fe0"/><ellipse cx="267" cy="296" rx="13" ry="6.5" fill="#9b7fe0"/>
  <circle cx="250" cy="127" r="31" fill="{skin}"/>
  <path d="M218,124 C220,92 280,92 282,124 C268,110 240,108 218,124Z" fill="{hairB}"/>
  <ellipse class="sx-eye" cx="239" cy="131" rx="3.2" ry="4.2" fill="#4a2c3f"/><ellipse class="sx-eye" cx="261" cy="131" rx="3.2" ry="4.2" fill="#4a2c3f"/>
  <circle cx="231" cy="141" r="5.5" fill="#ff9fba" opacity=".6"/><circle cx="269" cy="141" r="5.5" fill="#ff9fba" opacity=".6"/>
  <path d="M243,142 Q250,150 257,142" stroke="#c4566f" stroke-width="2.4" fill="none" stroke-linecap="round"/>
 </g>
 <g fill="none" stroke="{skin}" stroke-width="13" stroke-linecap="round">
  <path d="M172,152 Q{(172 + bx + 22) / 2:.0f},124 {bx + 22},168"/>
  <path d="M{bx - 22},170 Q{bx - 52},214 176,198"/>
 </g>
 <g fill="{skin}"><circle cx="{bx + 22}" cy="168" r="7.5"/><circle cx="176" cy="198" r="7.5"/></g>
 {hearts}
</g></svg>"""


def hero():
    img = hero_media()
    if img:
        art = (f"<div class='pol-hero'><img src='{img}' alt='Us'/><div class='cap-hero'>{C.HER_NAME} &amp; me 💞</div></div>")
    else:
        art = f"<div class='sis'>{sisters_svg(False)}</div>"
    body = f"""
<div class="wrap">
  <div class="sub" style="font-family:var(--hand);font-size:clamp(1.3rem,4vw,1.8rem)">Welcome, birthday girl ✨</div>
  {art}
  <p class="title" style="font-size:clamp(1.3rem,3.6vw,2rem);max-width:720px;margin:.4rem auto 1rem">{C.SISTERS_CAPTION}</p>
  <div id="cdbox" class="hidden"><div id="cd" class="glow"></div></div>
  <button class="btn" id="go">Start the Celebration 🎉</button>
</div>"""
    css = SVG_CSS + """
.sis{max-width:430px;margin:.4rem auto}
.pol-hero{display:inline-block;background:#fff;padding:14px 14px 10px;border-radius:10px;transform:rotate(-2deg);margin:.8rem auto;
  box-shadow:0 18px 44px rgba(150,100,170,.35);max-width:min(88%,520px)}
.pol-hero img{display:block;max-width:100%;max-height:430px;border-radius:6px;margin:auto}
.cap-hero{font-family:var(--hand);font-size:1.3rem;margin-top:8px;color:var(--ink)}
#cdbox{height:120px;display:flex;align-items:center;justify-content:center}
#cdbox.on{display:flex!important}
#cd{font-size:clamp(3rem,13vw,6rem);animation:pop .5s both;padding:0 10px}
#cd.txt{font-size:clamp(1.7rem,7vw,3.2rem)}
"""
    script = """
var go=$('#go'),box=$('#cdbox'),cd=$('#cd'),busy=false;
go.onclick=async function(){
  if(busy)return; busy=true; go.classList.add('hidden'); box.classList.remove('hidden'); box.classList.add('on');
  var s=SIR(); if(s) s.music.play();
  for(var n=3;n>=1;n--){cd.className='glow';cd.style.animation='none';void cd.offsetWidth;cd.style.animation='';cd.textContent=n;await sleep(900);}
  cd.className='glow txt';cd.style.animation='none';void cd.offsetWidth;cd.style.animation='';
  cd.textContent='Happy Birthday '+__NAME__+'! 🎉'; confetti(320); fireworks(4); bigHearts(50);
  await sleep(2600); go.textContent='Celebrate again 🎊'; go.classList.remove('hidden'); busy=false;
};
""".replace("__NAME__", repr(C.HER_NAME))
    render(body, script, css, height=640)
