document.addEventListener('click',async ev=>{const b=ev.target.closest('button[data-copy]');if(!b)return;
const t=document.getElementById(b.dataset.copy).textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}
catch{const r=document.createRange();r.selectNodeContents(document.getElementById(b.dataset.copy));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected, press Ctrl+C'}
setTimeout(()=>b.textContent='Copy',1800)});
const q=document.querySelector('#q');q&&q.addEventListener('input',()=>{const v=q.value.trim().toLowerCase();document.querySelectorAll('.grid a').forEach(a=>a.hidden=!a.dataset.w.includes(v))});
document.head.append(Object.assign(document.createElement('style'),{textContent:'[hidden]{display:none!important}'}))
