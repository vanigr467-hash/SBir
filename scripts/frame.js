/* Shared helpers available inside every section iframe */
(function(){
  window.$ = function(s,r){return (r||document).querySelector(s)};
  window.$$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
  window.sleep = function(ms){return new Promise(function(r){setTimeout(r,ms)})};
  function sir(){ try{ return window.parent.__sir || null; }catch(e){ return null; } }
  window.SIR = sir;
  window.mark = function(n){ var s=sir(); if(s) s.mark(n); };

  /* small local confetti used only if the parent page can't be reached */
  function localConfetti(n){
    var c=document.createElement('canvas'); c.style.cssText='position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:99';
    document.body.appendChild(c); var w=c.width=innerWidth,h=c.height=Math.max(innerHeight,400),x=c.getContext('2d');
    var cols=['#f08fb0','#cdb4f6','#ffd8be','#fff','#e8b4a0','#ffd1dc'],p=[];
    for(var i=0;i<n;i++)p.push({x:Math.random()*w,y:-20-Math.random()*h*.5,vx:(Math.random()-.5)*3,vy:2+Math.random()*4,s:5+Math.random()*7,r:Math.random()*6,vr:(Math.random()-.5)*.3,c:cols[i%cols.length]});
    (function f(){x.clearRect(0,0,w,h);var a=0;p.forEach(function(q){q.x+=q.vx;q.y+=q.vy;q.r+=q.vr;if(q.y<h+20)a++;x.save();x.translate(q.x,q.y);x.rotate(q.r);x.fillStyle=q.c;x.fillRect(-q.s/2,-q.s/3,q.s,q.s*.6);x.restore()});
      if(a)requestAnimationFrame(f);else c.remove();})();
  }
  window.confetti = function(n){ var s=sir(); if(s&&s.confetti) s.confetti(n||200); else localConfetti(n||140); };
  window.fireworks = function(n){ var s=sir(); if(s&&s.fireworks) s.fireworks(n||6); else localConfetti(160); };
  window.bigHearts = function(n){ var s=sir(); if(s&&s.hearts) s.hearts(n||80); };
  window.petals = function(n){ var s=sir(); if(s&&s.petals) s.petals(n||60); };

  /* little emoji hearts that float up from a point inside the iframe */
  window.burstHearts = function(x,y,n,set){
    set = set || ['❤️','💖','💗','✨','💕','🌸'];
    for(var i=0;i<(n||8);i++){
      var s=document.createElement('span'); s.className='fh';
      s.textContent=set[Math.floor(Math.random()*set.length)];
      s.style.left=(x+(Math.random()-.5)*90)+'px'; s.style.top=(y+(Math.random()-.5)*30)+'px';
      s.style.setProperty('--r',((Math.random()-.5)*60)+'deg'); s.style.animationDelay=(Math.random()*.4)+'s';
      s.style.fontSize=(16+Math.random()*16)+'px'; document.body.appendChild(s);
      (function(e){setTimeout(function(){e.remove()},3200)})(s);
    }
  };
  window.burstAt = function(el,n,set){var r=el.getBoundingClientRect();burstHearts(r.left+r.width/2,r.top+r.height/2,n,set)};

  /* run cb once the section scrolls into view of the real page */
  window.inView = function(el,cb){
    var done=false;
    var t=setInterval(function(){
      if(done)return;
      try{
        var fr=window.frameElement.getBoundingClientRect(), er=el.getBoundingClientRect();
        var top=fr.top+er.top, vh=window.parent.innerHeight;
        if(top<vh*.82 && top+er.height>vh*.1){done=true;clearInterval(t);cb();}
      }catch(e){done=true;clearInterval(t);cb();}
    },350);
  };

  /* make the iframe exactly as tall as its content */
  function fit(){
    try{
      var f=window.frameElement; if(!f)return;
      var h=Math.ceil(Math.max(document.body.scrollHeight,document.body.offsetHeight));
      if(h>60 && Math.abs((parseInt(f.style.height)||0)-h)>1) f.style.height=h+'px';
    }catch(e){}
  }
  window.fitFrame=fit;
  window.addEventListener('load',function(){
    fit(); try{ new ResizeObserver(fit).observe(document.body); }catch(e){ setInterval(fit,600); }
    setTimeout(fit,300); setTimeout(fit,1200);
  });
  window.addEventListener('resize',fit);
})();
