{ /* preview only: one file, several views */
const views=[...document.querySelectorAll('[data-view]')],titles=Object.fromEntries(views.map(v=>[v.dataset.view,v.dataset.title]));
const show=first=>{const h=location.hash.slice(1)||'home';let v=views.find(v=>v.dataset.view===h),t=null;
 if(!v){t=document.getElementById(h);v=t?.closest('[data-view]')||views[0]}
 views.forEach(o=>o.hidden=o!==v);
 document.querySelectorAll('nav.main a').forEach(a=>a.getAttribute('href')==='#'+h&&h!=='projects'?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 if(t)t.scrollIntoView({behavior:'instant'});else if(!first)scrollTo({top:0,behavior:'instant'})};
addEventListener('hashchange',()=>show());show(true);
}
