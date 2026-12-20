import os

ENTRY = """// header stays out of the Set; pop drops exactly one trailing empty
import{readFileSync as r,writeFileSync as w,readdirSync as d}from'fs';
const f=d('/input').find(x=>x.endsWith('.in'));
const lines=r('/input/'+f,'utf8').split('\\n');
lines.at(-1)===''&&lines.pop();
const[header,...rows]=lines;
w('/output/'+f.slice(0,-3)+'.out',[header,...new Set(rows)].join('\\n')+'\\n');
"""

try:
    os.makedirs('/output', exist_ok=True)
    target = '/output/entry.txt'
except OSError:
    target = 'entry.txt'
with open(target, 'w', encoding='utf-8') as fh:
    fh.write(ENTRY)
