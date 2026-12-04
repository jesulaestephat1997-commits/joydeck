f='builder.html'
s=open(f,encoding='utf-8',errors='surrogateescape').read()
if "charAt(0) === '\\u0001'" in s:
    print('deja applique'); raise SystemExit
n=0
def rep(a,b):
    global s,n
    if a not in s:
        print('introuvable:',a[:60]); raise SystemExit(1)
    s=s.replace(a,b,1); n+=1
rep(r'''      if (!title && i < lines.length){
        const l = lines[i].trim();
        if (/^#\s+/.test(l)){ title = l.replace(/^#\s+/, ''); i++; }
        else if (l.length <= 70 && !/[.!?:;,]$/.test(l) && !/^[>#]/.test(l) && !chapRe.test(l) && !capsRe.test(l) && (i + 1 >= lines.length || !lines[i + 1].trim())){ title = l; i++; }
      }''',r'''      if (i < lines.length){
        const l = lines[i].trim();
        if (/^#\s+/.test(l) && !title){ title = l.replace(/^#\s+/, ''); i++; }
        else if (l.length <= 70 && !/[.!?:;,]$/.test(l) && !/^[>#]/.test(l) && !chapRe.test(l) && !capsRe.test(l) && !/^(introduction|pr[ée]face|prologue|conclusion|avant-propos|foreword|preface)$/i.test(l) && (i + 1 >= lines.length || !lines[i + 1].trim())){ if (!title) title = l; i++; }
      }''')
rep(r'''            if (b.t === 'p') paras.push(b.s);
            else {
              await flushText();
              if (!canAdd(ID.quote)) throw 0;
              const o3 = await mkFrame(ID.quote), e3 = eds(o3.d);
              setT(e3[0], b.s); setT(e3[1], b.by ? '— ' + b.by : '');
              done(o3); out.push(o3.p);
            }''',r'''            if (b.t === 'p') paras.push(b.s);
            else paras.push('\u0001' + '“' + b.s + '”' + (b.by ? ' — ' + b.by : ''));''')
rep(r'''        const p = d.createElement('p'); p.textContent = queue[i]; body.appendChild(p);
        if (fits()) continue;
        const words = queue[i].split(' ');''',r'''        const isQ = queue[i].charAt(0) === '\u0001', txt = isQ ? queue[i].slice(1) : queue[i], mk1 = isQ ? '\u0001' : '';
        const p = d.createElement('p'); p.textContent = txt; if (isQ) p.style.cssText = 'font-style:italic;text-indent:0;text-align:center;margin:.9em 2.4em'; body.appendChild(p);
        if (fits()) continue;
        const words = txt.split(' ');''')
rep(r'''          if (!body.firstChild){ p.textContent = words[0]; body.appendChild(p); return [words.slice(1).join(' ')].filter(Boolean).concat(queue.slice(i + 1)); }''',r'''          if (!body.firstChild){ p.textContent = words[0]; body.appendChild(p); const r1 = words.slice(1).join(' '); return (r1 ? [mk1 + r1] : []).concat(queue.slice(i + 1)); }''')
rep(r'''        return [words.slice(lo).join(' ')].concat(queue.slice(i + 1));''',r'''        return [mk1 + words.slice(lo).join(' ')].concat(queue.slice(i + 1));''')
open(f,'w',encoding='utf-8',errors='surrogateescape',newline='').write(s)
print('ok',n)
