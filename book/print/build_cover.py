import sys
SPINE=float(sys.argv[1]) if len(sys.argv)>1 else 10.0
B=3.0; TW=182; TH=257
W=B+TW+SPINE+TW+B; H=B+TH+B
xb=B; xs=B+TW; xf=B+TW+SPINE
G='linear-gradient(135deg,#9b5cff 0%,#ff3d7f 55%,#ffb03b 100%)'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page {{ size:{W}mm {H}mm; margin:0; }}
html,body {{ margin:0; padding:0; }}
body {{ width:{W}mm; height:{H}mm; position:relative; overflow:hidden; font-family:"Noto Sans CJK KR",sans-serif; color:#1f2124; word-break:keep-all; background:#fff; }}
.abs {{ position:absolute; }}
/* front */
.f-band {{ left:{xf}mm; width:{TW+B}mm; top:0; height:{B+120}mm; background:{G}; }}
.f-tag {{ left:{xf+18}mm; top:{B+18}mm; font-size:8.5pt; letter-spacing:.28em; font-weight:700; color:rgba(255,255,255,.92); }}
.f-xs {{ left:{xf+18}mm; top:{B+58}mm; width:{TW-36}mm; font-size:30pt; font-weight:900; line-height:1.15; letter-spacing:-0.02em; color:#fff; }}
.f-title {{ left:{xf+18}mm; top:{B+136}mm; width:{TW-36}mm; font-size:21pt; font-weight:800; line-height:1.38; letter-spacing:-0.02em; }}
.f-sub {{ left:{xf+18}mm; top:{B+174}mm; width:{TW-48}mm; font-size:10pt; color:#5d6169; line-height:1.65; }}
.f-author {{ left:{xf+18}mm; bottom:{B+22}mm; font-size:11pt; font-weight:700; }}
.f-pub {{ right:{B+18}mm; bottom:{B+22}mm; font-size:10pt; font-weight:800; color:#00005B; }}
/* spine */
.s-bg {{ left:{xs}mm; width:{SPINE}mm; top:0; height:{H}mm; background:#14143a; }}
.s-top {{ left:{xs}mm; width:{SPINE}mm; top:0; height:{B+38}mm; background:{G}; }}
.s-txt {{ left:{xs}mm; width:{SPINE}mm; top:{B+46}mm; height:{TH-46-40}mm; writing-mode:vertical-rl; display:flex; align-items:center; justify-content:flex-start; color:#fff; }}
.s-txt .t {{ font-size:{min(11,SPINE*1.05):.1f}pt; font-weight:800; letter-spacing:.02em; white-space:nowrap; }}
.s-txt .t2 {{ font-size:{min(8.5,SPINE*0.8):.1f}pt; font-weight:500; color:#cfcbff; margin-top:5mm; white-space:nowrap; }}
.s-au {{ left:{xs}mm; width:{SPINE}mm; bottom:{B+26}mm; writing-mode:vertical-rl; display:flex; align-items:center; font-size:{min(9.5,SPINE*0.9):.1f}pt; font-weight:700; color:#fff; letter-spacing:.1em; }}
.s-pub {{ left:{xs}mm; width:{SPINE}mm; bottom:{B+8}mm; writing-mode:vertical-rl; display:flex; align-items:center; font-size:{min(7.5,SPINE*0.72):.1f}pt; font-weight:700; color:#d6ff4d; }}
/* back */
.b-band {{ left:0; width:{B+TW}mm; bottom:0; height:{B+62}mm; background:{G}; }}
.b-q {{ left:{xb+18}mm; top:{B+30}mm; width:{TW-36}mm; font-size:15pt; font-weight:800; line-height:1.55; letter-spacing:-0.02em; color:#14143a; }}
.b-l {{ left:{xb+18}mm; top:{B+66}mm; width:{TW-36}mm; font-size:9.6pt; line-height:2; color:#3d4150; margin:0; padding-left:4mm; }}
.b-gh {{ left:{xb+18}mm; top:{B+118}mm; width:{TW-36-12}mm; padding:5mm 6mm; background:#f2f1ff; border-radius:2.5mm; font-size:9.6pt; font-weight:700; color:#00005B; white-space:nowrap; min-height:24mm; box-sizing:content-box; }}
.b-gh span {{ display:block; font-size:7.6pt; color:#6b63e6; letter-spacing:.14em; margin-bottom:1.5mm; }}
.b-gh em {{ display:block; font-style:normal; font-size:7.6pt; font-weight:500; color:#5a5f70; margin-top:2mm; }}
.b-gh img {{ position:absolute; right:5mm; top:50%; transform:translateY(-50%); width:24mm; height:24mm; }}
.b-pub {{ left:{xb+18}mm; top:{B+TH-62-30}mm; font-size:10pt; font-weight:800; color:#00005B; }}
.b-pub small {{ display:block; font-size:7.5pt; font-weight:500; color:#5d6169; margin-top:1mm; }}
.b-bar {{ right:{B+TW+SPINE+B+18 - (B+TW) + 0}mm; }}
.b-code {{ left:{xb+TW-18-46}mm; top:{B+TH-62-38}mm; width:46mm; height:30mm; background:#f1f1f4; display:flex; flex-direction:column; align-items:center; justify-content:center; font-size:7.5pt; color:#9a9cb0; box-shadow:0 0 0 0.01mm #fff; }}
.b-code b {{ font-size:8pt; color:#5d6169; }}
.b-price {{ left:{xb+TW-18-46}mm; top:{B+TH-62-38+31.5}mm; width:46mm; text-align:right; font-size:8pt; font-weight:700; color:#3d4150; }}
</style></head><body>
<div class="abs f-band"></div>
<div class="abs f-tag">AFTER EFFECTS × AI WORKBOOK · 2027 EDITION</div>
<div class="abs f-xs">After Effects<br>× Higgsfield<br>× Claude</div>
<div class="abs f-title">애프터이펙트 2027 완전 실습<br>기본기부터 AI 협업까지</div>
<div class="abs f-sub">기본기·모션그래픽·익스프레션·합성·3D부터 힉스필드와 Claude로 이어지는 AI 작업까지<br>After Effects 2027 · Higgsfield Plugin v1.0.64 기준</div>
<div class="abs f-author">안지아 지음</div>
<div class="abs f-pub">주식회사도쉼</div>

<div class="abs s-bg"></div><div class="abs s-top"></div>
<div class="abs s-txt"><span class="t">애프터이펙트 2027 완전 실습</span><span class="t2">기본기부터 AI 협업까지</span></div>
<div class="abs s-au">안지아</div>
<div class="abs s-pub">주식회사도쉼</div>

<div class="abs b-band"></div>
<div class="abs b-q">애펙 한 가지 프로그램을 처음부터 끝까지.<br>손으로 먼저 익히고, AI와 함께 완성합니다.</div>
<ul class="abs b-l"><li>기본기 · 모션그래픽 · 익스프레션 · 합성 · 3D</li><li>힉스필드 플러그인 패널 · Claude 브리지 · 애펙 AI Assistant</li><li>실제 화면 캡처와 실제 크레딧 기록</li></ul>
<div class="abs b-gh"><img src="qr_github.svg"><span>실습 자료 · 프로젝트 파일</span>github.com/aixrartdesign-maker/ae-2027-ai-workbook<em>QR을 찍으면 저장소로 바로 갑니다.</em></div>
<div class="abs b-pub">주식회사도쉼<small>안지아 지음</small></div>
<div class="abs b-code"><b>ISBN 바코드 자리</b>46 × 30 mm</div>
<div class="abs b-price">정가 00,000원</div>
</body></html>'''
open('cover_print.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    pg=b.new_page(); pg.goto('file://'+__import__('os').path.abspath('cover_print.html')); pg.wait_for_timeout(500)
    pg.pdf(path='cover_print.pdf',width=f'{W}mm',height=f'{H}mm',print_background=True)
    b.close()
print(W,H)
