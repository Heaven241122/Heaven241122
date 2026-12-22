import os
M="font-family=\"ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace\""
C,G,P,T,D="#22d3ee","#34d399","#a78bfa","#e6edf3","#7d8b9d"
def w(n,s): open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','aset',n),'w',encoding='utf-8',newline='\n').write(s)
# ---------- hero
W,H=1200,420
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="ClemensGanteng: guru SMK, membuat bahan ajar IoT, jembatan PLC, dan aplikasi web" {M}>',
'''<defs><linearGradient id="g"><stop offset="0" stop-color="#22d3ee"/><stop offset=".55" stop-color="#34d399"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>
<filter id="n" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
<radialGradient id="r" cx=".8" cy=".3" r=".7"><stop offset="0" stop-color="#22d3ee" stop-opacity=".16"/><stop offset="1" stop-color="#0a0e14" stop-opacity="0"/></radialGradient></defs>
<style>.b{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}.p{stroke-dasharray:14 420;animation:p 4.5s linear infinite}@keyframes p{from{stroke-dashoffset:434}to{stroke-dashoffset:0}}.l{animation:l .35s ease-out backwards}@keyframes l{from{opacity:0}}.k{animation:k 2.4s ease-in-out infinite}@keyframes k{50%{opacity:.25}}
@media (prefers-reduced-motion:reduce){.b,.p,.k{animation:none}.l{animation:none;opacity:1}}</style>''',
f'<rect width="{W}" height="{H}" rx="16" fill="#0a0e14"/><rect width="{W}" height="{H}" rx="16" fill="url(#r)"/><rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="15.5" fill="none" stroke="#1f2a37" stroke-width="1.5"/>',
f'<path d="M0 46H{W}" stroke="#1f2a37"/>'+''.join(f'<circle cx="{26+i*22}" cy="23" r="6" fill="{c}"/>' for i,c in enumerate(("#f87171","#fbbf24",G)))+f'<text x="600" y="29" text-anchor="middle" font-size="15" fill="{D}">clemens@bengkel: ~/github</text>']
# papan chip kanan
cx,cy,s=985,232,64
tr=[]
for i in range(6):
    d=-50+i*20
    tr+= [f'M{cx-s} {cy+d}H{cx-s-22-i*6}L{cx-s-44-i*6} {cy+d*1.5:.0f}H{cx-s-92}', f'M{cx+s} {cy+d}H{cx+s+16+i*5}L{cx+s+36+i*5} {cy+d*1.5:.0f}H{cx+s+92}']
    tr+= [f'M{cx+d} {cy-s}V{cy-s-16-i*4}L{cx+d*1.5:.0f} {cy-s-34-i*4}V{cy-s-66}', f'M{cx+d} {cy+s}V{cy+s+16+i*4}L{cx+d*1.5:.0f} {cy+s+34+i*4}V{cy+s+66}']
for i,t in enumerate(tr):
    c=(C,G,P)[i%3]
    o.append(f'<path d="{t}" fill="none" stroke="#1f3340" stroke-width="2"/><path class="p" style="animation-delay:-{(i*.71)%4.5:.2f}s" d="{t}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>')
o.append(f'<rect x="{cx-s}" y="{cy-s}" width="{2*s}" height="{2*s}" rx="10" fill="#0f1720" stroke="{C}" stroke-width="2"/><circle cx="{cx-s+15}" cy="{cy-s+15}" r="4" fill="{G}" class="k"/><text x="{cx}" y="{cy+1}" text-anchor="middle" font-size="22" font-weight="700" fill="{T}">ESP8266</text><text x="{cx}" y="{cy+25}" text-anchor="middle" font-size="15" fill="{D}">80 MHz</text>')
o.append(f'<text x="48" y="100" font-size="18" fill="{D}"><tspan fill="{G}">$</tspan> whoami</text>')
o.append(f'<text x="46" y="162" font-size="56" font-weight="800" fill="{C}" opacity=".45" filter="url(#n)">ClemensGanteng</text><text x="46" y="162" font-size="56" font-weight="800" fill="url(#g)">ClemensGanteng</text>')
rows=[("Guru SMK. Membuat bahan ajar IoT dan aplikasi web.",T,20),None,("cat keahlian.txt",G,18),("ESP8266 · MQTT · Node-RED · PLC Omron · JavaScript",T,19),("ls proyek/",G,18),("jobsheet-esp8266-mqtt · nusa-terminal · Motion-Stickman",C,19)]
y=202;t=.3
for r in rows:
    if r is None: y+=16;continue
    s_,c,f=r; cmd=c==G
    body=f'<tspan fill="{G}">$</tspan> <tspan fill="{D}">{s_}</tspan>' if cmd else s_
    o.append(f'<text x="48" y="{y}" font-size="{f}" fill="{c}" class="l" style="animation-delay:{t:.2f}s">{body}</text>'); y+=32 if cmd else 38; t+=.45
o.append(f'<text x="48" y="{y}" font-size="18" fill="{G}" class="l" style="animation-delay:{t:.2f}s">$</text><rect x="68" y="{y-15}" width="11" height="19" fill="{C}" class="b"/></svg>')
w('hero.svg','\n'.join(o))
# ---------- kartu
def kartu(n,judul,sub,baris,c,ik):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 218" width="560" height="218" role="img" aria-label="{judul}: {sub}" {M}><rect x="1" y="1" width="558" height="216" rx="14" fill="#0a0e14" stroke="#1f2a37" stroke-width="2"/><rect x="1" y="1" width="558" height="216" rx="14" fill="none" stroke="{c}" stroke-opacity=".45" stroke-width="2"/>{ik}<text x="28" y="50" font-size="26" font-weight="700" fill="{c}">{judul}</text><text x="28" y="82" font-size="17" fill="{T}">{sub}</text>'
    for i,b in enumerate(baris): s+=f'<text x="28" y="{128+i*32}" font-size="17" fill="#b6c2d0"><tspan fill="{c}">&gt;</tspan> {b}</text>'
    w(n,s+'</svg>')
ik1=f'<g fill="none" stroke="{C}" stroke-width="2.5"><rect x="482" y="28" width="40" height="40" rx="5"/><path d="M490 28v-9M502 28v-9M514 28v-9M490 77v-9M502 77v-9M514 77v-9"/></g>'
ik2=''.join(f'<path d="M{478+i*15} {a}V{b}" stroke="{k}" stroke-width="2"/><rect x="{473+i*15}" y="{e}" width="10" height="{f}" fill="{k}"/>' for i,(a,b,e,f,k) in enumerate([(40,76,48,20,"#f87171"),(30,66,36,22,G),(34,60,40,12,"#f87171"),(18,52,24,20,G)]))
ik3='<g fill="none" stroke="#a78bfa" stroke-width="4" stroke-linecap="round"><circle cx="506" cy="27" r="8" fill="#a78bfa"/><path d="M503 36L497 56M502 42L522 38M502 42L486 48M497 56L484 74M497 56L518 72"/></g>'
ik4=f'<g fill="none" stroke="#fbbf24" stroke-width="2.5"><rect x="478" y="24" width="46" height="50" rx="4"/><path d="M486 36h30M486 48h30M486 60h18"/></g>'
kartu('kartu-jobsheet.svg','jobsheet-esp8266-mqtt','Praktikum IoT siap pakai untuk SMK',['12 jobsheet, tiap satu ada PDF','ensiklopedia ESP8266, 14 bab','jembatan PLC Omron CP1E ke MQTT'],C,ik1)
kartu('kartu-nusa.svg','nusa-terminal','Terminal pasar keuangan di browser',['kripto realtime, saham, valas, emas','tanpa server, akun, atau kunci API','berbahasa Indonesia'],G,ik2)
kartu('kartu-stickman.svg','Motion-Stickman','Ketik perintah, stickman bertarung',['"salto belakang lalu hantam lantai"','editor pose, VFX, rekam video','jalan di browser'],P,ik3)
kartu('kartu-ensiklopedia.svg','ensiklopedia-esp8266','Dari sejarah chip sampai 40 ide proyek',['14 bab bergambar, plus PDF','pembiasaan 30 hari','12 contoh kode, lolos kompilasi'],"#fbbf24",ik4)
