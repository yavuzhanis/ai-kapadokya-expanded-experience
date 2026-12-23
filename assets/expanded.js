'use strict';
(()=>{
 const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
 for(const img of $$('[data-remote-image]')){const fail=()=>{img.hidden=true;};img.addEventListener('error',fail,{once:true});if(img.complete&&!img.naturalWidth)fail();}
 const bar=$('.review-bar'), hide=$('[data-clean]'),restore=$('[data-restore]');
 if(bar&&hide&&restore){const clean=v=>{bar.hidden=v;restore.hidden=!v;};hide.addEventListener('click',()=>{clean(true);restore.focus();});restore.addEventListener('click',()=>{clean(false);hide.focus();});}
 const list=$('[data-filter-list]'),year=$('[data-filter-year]'),search=$('[data-filter-search]'),count=$('[data-filter-count]'),clear=$('[data-filter-clear]');
 if(list&&year&&search&&count&&clear){const items=[...list.querySelectorAll('.filter-item')];const norm=s=>s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i');const render=()=>{let n=0;const q=norm(search.value.trim());for(const item of items){const ok=(year.value==='all'||item.dataset.year===year.value)&&norm(item.textContent).includes(q);item.hidden=!ok;if(ok)n++;}count.textContent=n?`${n} / ${items.length} kayıt gösteriliyor`:'Aramanızla eşleşen kayıt bulunamadı.';};if(['2024','2025','2026'].includes(location.hash.slice(1)))year.value=location.hash.slice(1);year.addEventListener('change',render);search.addEventListener('input',render);clear.addEventListener('click',()=>{year.value='all';search.value='';render();search.focus();});render();}
})();
