(function(){
  var PHONE_RE=/(\+?2?01[0125][0-9]{8})/g;
  // 1) أي رقم مكتوب كنص يتحول تلقائياً لرابط tel:
  function linkify(root){
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
      var p=n.parentNode; if(!p||p.closest('a,script,style,noscript,summary,.gr')) return 2;
      PHONE_RE.lastIndex=0; return PHONE_RE.test(n.nodeValue)?1:2;}});
    var nodes=[],n; while(n=w.nextNode()) nodes.push(n);
    nodes.forEach(function(node){
      var frag=document.createDocumentFragment(),txt=node.nodeValue,last=0,m; PHONE_RE.lastIndex=0;
      while(m=PHONE_RE.exec(txt)){
        frag.appendChild(document.createTextNode(txt.slice(last,m.index)));
        var a=document.createElement('a'); a.href='tel:+2'+m[1].replace(/^\+?2?/,''); a.className='num'; a.textContent=m[1];
        frag.appendChild(a); last=m.index+m[1].length;
      }
      frag.appendChild(document.createTextNode(txt.slice(last)));
      node.parentNode.replaceChild(frag,node);
    });
  }
  // 2) تتبع ضغطات الاتصال لـ GTM / Google Ads
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="tel:"]'); if(!a) return;
    window.dataLayer=window.dataLayer||[];
    window.dataLayer.push({event:'phone_call_click',phone_number:a.getAttribute('href').slice(4),click_location:a.dataset.loc||'inline'});
  });
  // 3) شريط التقييمات العائم (منتصف اليمين) — يتغير كل 5 ثواني
  function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
  function stars(n){n=Math.round(n||0);return '★'.repeat(n)+'<span class="e">'+'★'.repeat(5-n)+'</span>'}
  function widget(){
    var R=(window.DREAM_REVIEWS||[]).filter(function(r){return r&&r.text}); if(!R.length) return;
    var rated=R.filter(function(r){return r.stars}), avg=rated.length?rated.reduce(function(s,r){return s+r.stars},0)/rated.length:0;
    var box=document.createElement('aside'); box.className='gr'; box.setAttribute('aria-label','تقييمات العملاء');
    box.innerHTML='<div class="gr-h"><span class="lbl">آراء العملاء</span>'+(avg?'<span class="avg">'+avg.toFixed(1)+'</span>':'')+'<span class="stars">'+stars(avg)+'</span><span class="cnt">('+R.length+')</span><button class="gr-x" aria-label="إخفاء التقييمات">×</button></div>'+
      '<div class="gr-body">'+R.map(function(r){
        var av=r.img?'<img src="'+r.img+'" alt="'+esc(r.name)+'" width="40" height="40" loading="lazy">':'<span class="ph">'+esc(r.name.trim().charAt(0))+'</span>';
        return '<div class="gr-it"><div class="gr-u">'+av+'<div><b>'+esc(r.name)+'</b>'+(r.stars?'<div class="stars">'+stars(r.stars)+'</div>':'')+'</div></div><p class="gr-t">'+esc(r.text)+'</p></div>';
      }).join('')+'</div><div class="gr-bar"><i></i></div>';
    var tab=document.createElement('button'); tab.className='gr-tab'; tab.innerHTML='آراء العملاء<span class="stars">★★★★★</span>';
    document.body.appendChild(box); document.body.appendChild(tab);
    var items=box.querySelectorAll('.gr-it'), bar=box.querySelector('.gr-bar i'), i=-1, t, paused=false;
    function show(k){
      if(i>=0){items[i].classList.remove('on');items[i].classList.add('out');var old=items[i];setTimeout(function(){old.classList.remove('out')},650);}
      i=k%items.length; items[i].classList.add('on');
      bar.classList.remove('run'); void bar.offsetWidth; if(!paused) bar.classList.add('run');
    }
    function start(){clearInterval(t);t=setInterval(function(){if(!paused)show(i+1)},5000);}
    box.addEventListener('mouseenter',function(){paused=true;bar.classList.remove('run')});
    box.addEventListener('mouseleave',function(){paused=false;show(i+1);start()});
    box.querySelector('.gr-x').onclick=function(){box.classList.add('min')};
    tab.onclick=function(){box.classList.remove('min')};
    show(0); start();
  }
  document.addEventListener('DOMContentLoaded',function(){linkify(document.body);widget();});
})();
