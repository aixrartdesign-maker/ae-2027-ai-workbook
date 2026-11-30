import sys,os,re,subprocess,shutil
from bs4 import BeautifulSoup
lang,src,out,title,sub,author,pub=sys.argv[1:8]
B='/home/claude/book'
W=f'/tmp/ep_{lang}'; shutil.rmtree(W,ignore_errors=True); os.makedirs(W+'/svg')
s=BeautifulSoup(open(src).read(),'lxml')
for t in s(['script','style','link','meta']): t.decompose()
for sec in s.select('section.cover, section.toc-page'): sec.decompose()
for e in s.select('.pg-head,.pg-foot,.pn'): e.decompose()
# inline svg -> files
for i,svg in enumerate(s.find_all('svg')):
    if not svg.get('xmlns'): svg['xmlns']='http://www.w3.org/2000/svg'
    for a in ('width','height','style','class'):
        if svg.get(a) is not None: del svg[a]
    vb=svg.get('viewBox','0 0 640 256').split()
    svg['width']=vb[2]; svg['height']=vb[3]
    fn=f'{W}/svg/d{i:03d}.svg'
    open(fn.replace('.svg','.svg'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n'+str(svg))
    img=s.new_tag('img',src=fn,alt='diagram'); img['class']='dia'
    svg.replace_with(img)
# images absolute
for img in s.find_all('img'):
    sr=img.get('src','')
    if sr.startswith('img/'): img['src']=B+'/'+sr
    if not img.get('alt'): img['alt']=''
# parts: make h1 within part plus number
for p in s.select('section.part'):
    no=p.select_one('.no'); h=p.find('h1')
    if no and h: h.insert(0,no.get_text()+' · '); no.decompose()
# chapter number into h1
for c in s.select('section.chapter'):
    no=c.select_one('.ch-no'); h=c.select_one('h1.ch')
    if no and h:
        t=no.get_text(strip=True)
        if t.upper().startswith('CHAPTER'): h.insert(0,t.replace('CHAPTER','').strip()+'. ')
        no.decompose()
html='<html><head><meta charset="utf-8"><title>'+title+'</title></head><body>'+''.join(str(x) for x in s.body.contents)+'</body></html>'
open(W+'/book.html','w').write(html)
css=W+'/epub.css'
open(css,'w').write('''
body{font-family:serif;line-height:1.7;word-break:keep-all;}
h1{font-size:1.5em;color:#3b2fa8;margin:1.2em 0 .6em;}
h2{font-size:1.2em;color:#3b2fa8;margin:1.4em 0 .5em;}
h3{font-size:1.05em;margin:1.2em 0 .4em;}
img{max-width:100%;height:auto;}
figure{margin:1em 0;text-align:center;} figcaption{font-size:.85em;color:#555;text-align:left;margin-top:.3em;}
figcaption b{color:#5b54d6;margin-right:.4em;}
.tip,.note,.stuck,.prompt,.mission,.layer3,.warn,.point,.card,.role,.howto,.step,.why,.ai{background:#f3f2ff;border-radius:6px;padding:.7em .9em;margin:.8em 0;}
.stuck{background:#fff3ec;} .prompt{background:#eef6ff;font-size:.92em;}
.tip>b:first-child,.note>b:first-child,.stuck>b:first-child,.warn>b:first-child{display:block;color:#5b54d6;margin-bottom:.2em;}
.step{display:block;} .step .n{display:inline-block;font-weight:700;color:#fff;background:#7b73f0;border-radius:50%;width:1.6em;text-align:center;margin-right:.5em;}
.step .b{display:inline;}
.lbl,.lh,.tag{font-weight:700;color:#5b54d6;font-size:.85em;display:block;}
table{border-collapse:collapse;width:100%;font-size:.88em;margin:.8em 0;} th{background:#ecebff;text-align:left;} td,th{padding:.35em .5em;vertical-align:top;} tr:nth-child(even) td{background:#f8f8fb;}
ul.check{list-style:none;padding-left:0;} ul.check li::before{content:"□ ";color:#5b54d6;}
.mono,code,.k{font-family:monospace;font-size:.9em;}
.src{font-size:.8em;color:#777;}
''')
cover=f'{W}/cover.jpg'
subprocess.run(['pdftoppm','-r','110','-f','1','-l','1','-jpeg','-singlefile',sys.argv[8],cover[:-4]],check=True)
cmd=['pandoc',W+'/book.html','-f','html','-t','epub3','-o',out,'--split-level=1','--toc','--toc-depth=2',
 '--css',css,'--epub-cover-image',cover,'--metadata','title='+title,'--metadata','subtitle='+sub,
 '--metadata','author='+author,'--metadata','lang='+lang,'--metadata','publisher='+pub,'--resource-path',B+':'+W]
r=subprocess.run(cmd,capture_output=True,text=True); print(r.stderr[-1500:]); print(os.path.getsize(out))
