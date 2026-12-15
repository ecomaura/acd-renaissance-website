(function(){
var d=document,h=d.querySelector('.hdr'),n=d.querySelector('.nav'),b=d.querySelector('.burger'),s=d.querySelector('.scrim'),p=d.querySelector('.pbar');
function tg(o){n.classList.toggle('open',o);s.classList.toggle('on',o);b.setAttribute('aria-expanded',o);b.classList.toggle('x',o);d.body.style.overflow=o?'hidden':''}
b.addEventListener('click',function(){tg(!n.classList.contains('open'))});s.addEventListener('click',function(){tg(false)});
d.addEventListener('keydown',function(e){if(e.key==='Escape')tg(false)});
n.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){tg(false)})});
addEventListener('scroll',function(){h.classList.toggle('sc',scrollY>20);var m=d.documentElement.scrollHeight-innerHeight;p.style.width=(m>0?scrollY/m*100:0)+'%'},{passive:true});
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'}):null;
d.querySelectorAll('.rv').forEach(function(el,i){el.style.setProperty('--d',(i%4)*.08+'s');io?io.observe(el):el.classList.add('in')});
var co=io&&new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;co.unobserve(e.target);var t=+e.target.dataset.n,x=e.target.dataset.s||'',st=performance.now();(function f(now){var k=Math.min((now-st)/1400,1);e.target.textContent=Math.round(t*(1-Math.pow(1-k,3)))+x;if(k<1)requestAnimationFrame(f)})(st)})},{threshold:.5});
d.querySelectorAll('[data-n]').forEach(function(el){co?co.observe(el):el.textContent=el.dataset.n+(el.dataset.s||'')});
var cs=d.querySelectorAll('.chip');cs.forEach(function(c){c.addEventListener('click',function(){cs.forEach(function(x){x.classList.remove('on')});c.classList.add('on');var f=c.dataset.f;d.querySelectorAll('.pc').forEach(function(k){k.classList.toggle('hide',f!=='all'&&k.dataset.c.split(' ').indexOf(f)<0)})})});
var q=d.getElementById('q');if(q)q.addEventListener('input',function(){var v=q.value.toLowerCase();d.querySelectorAll('.pc').forEach(function(k){k.classList.toggle('hide',k.textContent.toLowerCase().indexOf(v)<0)})});
var f=d.getElementById('wf');if(f)f.addEventListener('submit',function(e){e.preventDefault();var g=function(i){return f.elements[i].value.trim()};var m='Hello ACD Renaissance,%0A%0AName: '+encodeURIComponent(g('name'))+'%0ACompany: '+encodeURIComponent(g('company'))+'%0APhone: '+encodeURIComponent(g('phone'))+'%0AInterest: '+encodeURIComponent(g('topic'))+'%0A%0A'+encodeURIComponent(g('msg'));window.open('https://wa.me/'+f.dataset.wa+'?text='+m,'_blank','noopener')});
d.querySelectorAll('a[href]').forEach(function(a){var u=a.getAttribute('href');if(/^(#|mailto|tel|http|https:)/.test(u)||a.target==='_blank')return;a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey)return;e.preventDefault();d.body.classList.add('leaving');setTimeout(function(){location.href=u},220)})});
addEventListener('pageshow',function(e){if(e.persisted)d.body.classList.remove('leaving')});
})();
