{
const $=(s,r=document)=>r.querySelector(s),still=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* the highlighted words */
const word=$('.tag mark');
if(word&&!still){const w=['adult in charge','computer nerd','tennis regular'];let i=0;setInterval(()=>{if(!document.hidden)word.textContent=w[++i%w.length]},2600)}

/* phone menu */
const menu=$('#menu'),nav=$('nav.main');
menu.onclick=()=>{const on=nav.classList.toggle('on');menu.setAttribute('aria-expanded',on);menu.textContent=on?'Close':'Menu'};
nav.addEventListener('click',()=>{if(nav.classList.contains('on'))menu.click()});

/* the AG logo: follows a mouse with a slight lean, drifts with the scroll on touch screens.
   It is full strength over open space and turns faint over anything you read. */
const mark=$('#mark');
{
 const touch=!matchMedia('(hover:hover)').matches;
 let x,y,tx,ty,r=0,run=false;
 const size=()=>mark.offsetWidth,faint=on=>mark.classList.toggle('faint',on),hero=()=>$('.hero')?.offsetHeight?$('.hero'):null;
 const home=()=>{const w=innerWidth,s=size(),g=hero()&&$('.hero .go').getBoundingClientRect();
  return w>=900||!g?[w*.385,innerHeight*.59]:[w-s-parseFloat(getComputedStyle($('.wrap')).paddingLeft),g.top+scrollY-8]};
 const put=()=>{mark.style.transform=`translate(${x}px,${y}px) rotate(${r}deg)`};
 const step=()=>{const dx=(tx-x)*.075,dy=(ty-y)*.075;x+=dx;y+=dy;r+=(Math.max(-14,Math.min(14,dx*.7))-r)*.12;put();
  if(Math.abs(tx-x)+Math.abs(ty-y)>.4||Math.abs(r)>.1)requestAnimationFrame(step);else{r=0;x=Math.round(x);y=Math.round(y);put();run=false}};
 const go=(a,b)=>{if(still)return;tx=a;ty=b;if(!run){run=true;requestAnimationFrame(step)}};
 const rest=()=>{faint(!hero());go(...home())};
 [x,y]=home();faint(!hero());
 if(!still){tx=x;ty=y;y=-size()*1.2;x-=120;put();go(tx,ty)}else put();
 addEventListener('hashchange',()=>setTimeout(rest));
 if(touch)addEventListener('scroll',()=>{const w=innerWidth-size()*.6,[hx,hy]=home();
  if(scrollY<140&&hero()){faint(false);go(hx,hy-scrollY)}else{faint(true);go(-size()*.2+(Math.sin(scrollY/520+1.2)+1)/2*w,innerHeight*.5)}},{passive:true});
 else{
  addEventListener('pointermove',e=>{if(!e.clientX&&!e.clientY)return;const t=e.target;
   faint(!t.closest('.hero,details,.bandhead,.panel,h1')||!!t.closest('.intro,.open>div'));
   go(e.clientX-size()/2,e.clientY-size()/2)},{passive:true});
  addEventListener('scroll',()=>{if(!hero()||scrollY>innerHeight*.5&&!document.querySelector('details:hover'))faint(true)},{passive:true})}
}

/* videos load only when asked for */
document.addEventListener('click',e=>{const p=e.target.closest('[data-video]');if(!p)return;
 const f=document.createElement('iframe');f.src=p.dataset.video;f.title=p.dataset.title;f.allow='autoplay; fullscreen; picture-in-picture';f.allowFullscreen=true;
 const d=document.createElement('div');d.className='panel';d.append(f);p.replaceWith(d)});

/* contact form */
document.querySelectorAll('form').forEach(form=>form.addEventListener('submit',async e=>{
 e.preventDefault();const out=$('#sent',form.parentNode),url=form.dataset.endpoint;
 if(!url){out.textContent=form.dataset.off;return}
 out.textContent='Sending…';
 try{const r=await fetch(url,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'}});if(!r.ok)throw 0;form.reset();out.textContent='Sent. I will do my best to get back to you soon.'}
 catch{out.textContent='That did not go through. Please try again, or find me on LinkedIn or X.'}
}));
}
