function renderDocument(value,revision){
 const root=byId('content'),nav=byId('chapters');root.replaceChildren();nav.replaceChildren();
 const lines=value.split(/\r?\n/);let i=0,n=0;
 const append=(tag,value,parent=root)=>{const el=document.createElement(tag);for(const part of String(value).split(/(\*\*[^*]+\*\*)/g)){if(part.startsWith('**')&&part.endsWith('**')){const b=document.createElement('strong');b.textContent=part.slice(2,-2);el.append(b)}else el.append(document.createTextNode(part))}parent.append(el);return el};
 const cells=s=>s.trim().replace(/^\||\|$/g,'').split('|').map(x=>x.trim());
 while(i<lines.length){const line=lines[i++];if(!line.trim())continue;
 if(/^~~~(architecture|flow)$/.test(line)){const kind=line.slice(3),items=[];while(i<lines.length&&lines[i]!=='~~~')items.push(lines[i++]);if(i<lines.length)i++;const wrap=append('div','');wrap.className='diagram '+kind;
 if(kind==='flow'){items.forEach((s,j)=>{if(j)append('div','↓',wrap).className='diagram-arrow';append('div',s,wrap).className='diagram-node'})}
 else{const head=append('div','',wrap);head.className='diagram-head';append('h3',items[0]||'',head);append('p',(items[1]||'').trim(),head);append('div','',wrap).className='diagram-connector';const branches=append('div','',wrap);branches.className='diagram-branches';let branch;for(const s of items.slice(2)){if(/^  \S/.test(s)||!branch){branch=append('div','',branches);branch.className='diagram-branch';append('h3',s.trim(),branch)}else append('p',s.trim(),branch)}}continue}
 if(/^第[一二三四五六七八九十]+部分：/.test(line)||/^## /.test(line)){const el=append('h2',line.replace(/^## /,''));el.id='part-'+(++n);const a=append('a',line.replace(/^## /,''),nav);a.href='#'+el.id;a.onclick=e=>{e.preventDefault();el.scrollIntoView({block:'start'})}}
 else if(/^### /.test(line))append('h3',line.slice(4));
 else if(/^# /.test(line))append('h1',line.slice(2));
 else if(/^\d{2}\. \S/.test(line)&&!/。$/.test(line))append('h3',line);
 else if(/^\d+\.\d+ /.test(line))append('h4',line);
 else if(line.trim().startsWith('|')&&/^\s*\|?[\s:|-]+\|?\s*$/.test(lines[i]||'')&&(lines[i]||'').includes('-')){const wrap=append('div','');wrap.className='table-wrap';const table=append('table','',wrap);const headings=cells(line),align=cells(lines[i++]);const tr=table.insertRow();headings.forEach((v,j)=>{const th=append('th',v,tr);if(/^:.*:$/.test(align[j]||''))th.style.textAlign='center'});while((lines[i]||'').trim().startsWith('|')){const tr=table.insertRow();cells(lines[i++]).forEach((v,j)=>{const td=append('td',v,tr);if(/^:.*:$/.test(align[j]||''))td.style.textAlign='center'})}}
 else if(line.includes('\t')){const wrap=append('div','');wrap.className='table-wrap';const table=append('table','',wrap);let row=line,first=true;do{const tr=table.insertRow();row.split('\t').forEach(v=>append(first?'th':'td',v,tr));first=false;row=lines[i];if(row?.includes('\t'))i++;else break}while(true)}
 else if(line==='⸻'||line==='---')root.append(document.createElement('hr'));
 else if(/^[*+-] /.test(line)){const ul=append('ul','');append('li',line.slice(2),ul);while(/^[*+-] /.test(lines[i]||''))append('li',lines[i++].slice(2),ul)}
 else append('p',line);
 }if(revision){const p=append('p',revision);p.className='red'}
}
