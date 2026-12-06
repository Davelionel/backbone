# SVG illustrations for category cards (300x400)
def defs(id,c1,c2,c3):
    return f'<defs><linearGradient id="bg{id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset=".55" stop-color="{c2}"/><stop offset="1" stop-color="#02050d"/></linearGradient><radialGradient id="gl{id}" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="{c3}" stop-opacity=".85"/><stop offset="1" stop-color="{c3}" stop-opacity="0"/></radialGradient><pattern id="gr{id}" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="#ffffff" stroke-opacity=".05"/></pattern></defs><rect width="300" height="400" fill="url(#bg{id})"/><rect width="300" height="400" fill="url(#gr{id})"/><ellipse cx="150" cy="170" rx="170" ry="150" fill="url(#gl{id})"/>'
def svg(inner): return f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{inner}</svg>'
def ad():
    s=defs('a','#0b2a6b','#0a1638','#2f6bff')
    # OU tree
    s+='<g stroke="#7fd8ff" stroke-width="2" fill="none" opacity=".8"><path d="M150 60V95M150 95H85V120M150 95H215V120M150 95V120"/></g>'
    for x,l in [(150,'corp'),(85,'OU'),(150,'OU'),(215,'OU')]:
        y=48 if l=='corp' else 120
        s+=f'<rect x="{x-26}" y="{y}" width="52" height="22" rx="6" fill="#0b1f45" stroke="#3ee0ff" stroke-width="1.5"/><text x="{x}" y="{y+15}" fill="#bff6ff" font-family="monospace" font-size="11" text-anchor="middle">{l}</text>'
    for i in range(4):
        y=170+i*40
        s+=f'<rect x="70" y="{y}" width="160" height="32" rx="6" fill="#0a1430" stroke="#2f6bff" stroke-opacity=".7"/><rect x="82" y="{y+12}" width="70" height="8" rx="4" fill="#1d3b78"/>'
        for k in range(3): s+=f'<circle cx="{190+k*12}" cy="{y+16}" r="3.4" fill="{["#3ddc84","#3ee0ff","#ffc94d"][(i+k)%3]}"><animate attributeName="opacity" values="1;.25;1" dur="{1.2+((i+k)%3)*.5}s" repeatCount="indefinite"/></circle>'
    return svg(s)
def net():
    s=defs('n','#0c3b5e','#061a33','#3ee0ff')
    s+='<rect x="55" y="170" width="190" height="56" rx="10" fill="#081a33" stroke="#3ee0ff"/>'
    for k in range(8): s+=f'<rect x="{70+k*21}" y="190" width="14" height="14" rx="2" fill="#020a18" stroke="#{"3ee0ff" if k<4 else "a78bfa"}"/>'
    pcs=[(60,80,'#3ee0ff'),(130,60,'#3ee0ff'),(200,70,'#a78bfa'),(250,110,'#a78bfa'),(70,300,'#3ee0ff'),(230,300,'#a78bfa')]
    for i,(x,y,c) in enumerate(pcs):
        px=77+i*21 if i<4 else (77 if i==4 else 224)
        s+=f'<path d="M{px} {190 if y<170 else 204} C{px} {150 if y<170 else 250} {x} {y+30 if y<170 else y-30} {x} {y+ (14 if y<170 else 0)}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="5 5"><animate attributeName="stroke-dashoffset" from="20" to="0" dur="1s" repeatCount="indefinite"/></path><rect x="{x-16}" y="{y-12}" width="32" height="24" rx="5" fill="#0a1430" stroke="{c}"/>'
    s+='<text x="150" y="248" fill="#7fd8ff" font-family="monospace" font-size="11" text-anchor="middle" opacity=".8">VLAN 10 · VLAN 20</text>'
    return svg(s)
def cyber():
    s=defs('c','#2a0f5e','#120a33','#8b5cf6')
    for r in [40,75,110,145]: s+=f'<circle cx="150" cy="180" r="{r}" fill="none" stroke="#a78bfa" stroke-opacity=".35"/>'
    s+='<path d="M150 180 L150 35 A145 145 0 0 1 268 112Z" fill="#a78bfa" opacity=".22"><animateTransform attributeName="transform" type="rotate" from="0 150 180" to="360 150 180" dur="4s" repeatCount="indefinite"/></path>'
    s+='<path d="M150 118 L196 136 V178 C196 210 176 230 150 242 C124 230 104 210 104 178 V136Z" fill="#160b33" stroke="#c4b5fd" stroke-width="2.5"/><circle cx="150" cy="172" r="11" fill="#c4b5fd"/><rect x="145" y="176" width="10" height="26" rx="4" fill="#c4b5fd"/>'
    for x,y in [(90,110),(220,230),(205,95),(80,240)]: s+=f'<circle cx="{x}" cy="{y}" r="4" fill="#3ee0ff"><animate attributeName="r" values="3;6;3" dur="1.6s" repeatCount="indefinite"/></circle>'
    return svg(s)
def linux():
    s=defs('l','#063b3b','#05202a','#2dd4bf')
    s+='<rect x="40" y="90" width="220" height="170" rx="12" fill="#03121a" stroke="#2dd4bf" stroke-opacity=".8"/><rect x="40" y="90" width="220" height="24" rx="12" fill="#06303a"/>'
    for k,c in enumerate(['#ff5f57','#febc2e','#28c840']): s+=f'<circle cx="{56+k*14}" cy="102" r="4" fill="{c}"/>'
    lines=[('$ ssh-keygen -t ed25519','#5eead4'),('$ sudo ufw enable','#5eead4'),('Firewall is active','#86efac'),('$ sshd -T | grep root','#5eead4'),('permitrootlogin no','#86efac')]
    for i,(t,c) in enumerate(lines): s+=f'<text x="56" y="{138+i*22}" fill="{c}" font-family="monospace" font-size="11.5">{t}</text>'
    s+='<rect x="56" y="244" width="8" height="12" fill="#5eead4"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>'
    s+='<g transform="translate(205 280)"><circle r="20" fill="none" stroke="#2dd4bf" stroke-width="5"/><rect x="16" y="-4" width="44" height="8" rx="3" fill="#2dd4bf"/><rect x="46" y="4" width="6" height="10" fill="#2dd4bf"/></g>'
    return svg(s)
def support():
    s=defs('s','#123a8a','#0a1a40','#3ee0ff')
    s+='<rect x="55" y="110" width="190" height="125" rx="10" fill="#0a5fd6" stroke="#7cc4ff" stroke-width="2"/><text x="78" y="160" fill="#fff" font-size="34" font-family="sans-serif">:(</text><rect x="78" y="178" width="120" height="7" rx="3" fill="#ffffff99"/><rect x="78" y="193" width="80" height="7" rx="3" fill="#ffffff66"/>'
    s+='<path d="M40 235 H260 L272 252 H28Z" fill="#1a2a4a" stroke="#7cc4ff" stroke-opacity=".6"/>'
    s+='<g><rect x="150" y="50" width="120" height="44" rx="12" fill="#0b1f45" stroke="#3ee0ff"/><text x="162" y="70" fill="#bff6ff" font-family="monospace" font-size="10">TICKET #1042</text><text x="162" y="85" fill="#3ddc84" font-family="monospace" font-size="10">● Résolu</text><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="3s" repeatCount="indefinite"/></g>'
    s+='<g transform="translate(60 300) rotate(-35)"><rect x="0" y="-5" width="70" height="10" rx="4" fill="#7cc4ff"/><circle cx="76" cy="0" r="12" fill="none" stroke="#7cc4ff" stroke-width="6"/></g>'
    return svg(s)
def case():
    s='<defs><linearGradient id="cs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b0f45"/><stop offset="1" stop-color="#050816"/></linearGradient><linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="#3ee0ff"/><stop offset="1" stop-color="#a78bfa"/></linearGradient><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3ee0ff" stop-opacity=".45"/><stop offset="1" stop-color="#3ee0ff" stop-opacity="0"/></linearGradient></defs>'
    s+='<rect width="500" height="400" fill="url(#cs)"/>'
    for i in range(6): s+=f'<line x1="40" x2="470" y1="{80+i*50}" y2="{80+i*50}" stroke="#ffffff10"/>'
    pts=[(40,320),(110,312),(180,300),(250,288),(300,250),(340,170),(390,120),(440,90),(470,70)]
    d='M'+' L'.join(f'{x} {y}' for x,y in pts)
    s+=f'<path d="{d} L470 350 L40 350Z" fill="url(#ar)"/><path d="{d}" fill="none" stroke="url(#ln)" stroke-width="4" stroke-linecap="round"/>'
    s+='<circle cx="470" cy="70" r="7" fill="#fff"><animate attributeName="r" values="6;10;6" dur="1.6s" repeatCount="indefinite"/></circle>'
    s+='<g font-family="monospace" fill="#8aa4c8" font-size="13"><text x="40" y="60">VUES · VIDÉO « 6 PANNES »</text></g><text x="40" y="112" fill="#fff" font-family="Orbitron, sans-serif" font-weight="800" font-size="44">3 422</text>'
    return f'<svg viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{s}</svg>'

# ---------- TP banners (400x190) ----------
PAL={'ad':('#0b2a6b','#2f6bff','#7fd8ff'),'net':('#0c3b5e','#3ee0ff','#a78bfa'),'cyber':('#2a0f5e','#8b5cf6','#c4b5fd'),'linux':('#063b3b','#2dd4bf','#5eead4'),'support':('#123a8a','#3ee0ff','#7cc4ff')}
def _bn(id,cat,inner):
    a,b,c=PAL[cat]
    d=f'<defs><linearGradient id="tb{id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="#03060f"/></linearGradient><radialGradient id="tg{id}" cx=".7" cy=".3" r=".7"><stop offset="0" stop-color="{b}" stop-opacity=".55"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient><pattern id="tpat{id}" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern></defs>'
    return f'<svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{d}<rect width="400" height="190" fill="url(#tb{id})"/><rect width="400" height="190" fill="url(#tpat{id})"/><rect width="400" height="190" fill="url(#tg{id})"/>{inner}</svg>'
def _box(x,y,w,h,s,t='',fs=11,fill='#07122a'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{s}" stroke-width="1.5"/>'+(f'<text x="{x+w/2}" y="{y+h/2+4}" fill="#e6f6ff" font-family="monospace" font-size="{fs}" text-anchor="middle">{t}</text>' if t else '')
def _flow(d,c,dur=1.2):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="5 5"><animate attributeName="stroke-dashoffset" from="20" to="0" dur="{dur}s" repeatCount="indefinite"/></path>'
def tp_art(slug):
    if slug=='ad-ds-premier-domaine':
        s=_box(150,40,100,40,'#7fd8ff','DC01')+'<text x="200" y="100" fill="#7fd8ff" font-family="monospace" font-size="12" text-anchor="middle">corp.local</text>'
        s+='<g transform="translate(200 145)"><polygon points="0,-26 30,-9 30,24 0,40 -30,24 -30,-9" fill="none" stroke="#2f6bff" stroke-width="2"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/></polygon><circle r="8" fill="#3ee0ff"><animate attributeName="r" values="6;10;6" dur="2s" repeatCount="indefinite"/></circle></g>'
        s+=_box(40,120,70,30,'#2f6bff','DNS')+_box(290,120,70,30,'#2f6bff','AD DS')+_flow('M110 135 H168','#3ee0ff')+_flow('M290 135 H232','#3ee0ff')
        return _bn('a1','ad',s)
    if slug=='ad-ou-utilisateurs-gpo':
        s=_box(40,30,110,30,'#7fd8ff','OU=Compta')+_flow('M95 60 V100 H130','#7fd8ff')
        s+='<g transform="translate(150 85)"><circle cx="15" cy="12" r="9" fill="#7fd8ff"/><path d="M0 40 C0 24 30 24 30 40Z" fill="#7fd8ff"/></g><text x="190" y="115" fill="#e6f6ff" font-family="monospace" font-size="12">jmartin</text>'
        s+=_box(260,30,110,120,'#2f6bff','',fill='#0a1838')+'<text x="315" y="52" fill="#7fd8ff" font-family="monospace" font-size="11" text-anchor="middle">GPO</text>'
        for i in range(4): s+=f'<rect x="275" y="{66+i*18}" width="80" height="8" rx="4" fill="#1d3b78"/><circle cx="{347}" cy="{70+i*18}" r="4" fill="#3ddc84"><animate attributeName="opacity" values="0;1" dur=".4s" begin="{i*.5}s" fill="freeze"/></circle>'
        s+=_flow('M215 110 H258','#3ee0ff')
        return _bn('a2','ad',s)
    if slug=='../fiches/replication-ad':
        s=_box(30,70,90,50,'#7fd8ff','DC-MTL')+_box(280,70,90,50,'#7fd8ff','DC-TOR')
        s+='<path d="M120 95 C170 40 230 40 280 95" fill="none" stroke="#2f6bff" stroke-width="2"/><path d="M280 100 C230 150 170 150 120 100" fill="none" stroke="#a78bfa" stroke-width="2"/>'
        s+='<circle r="5" fill="#3ee0ff"><animateMotion dur="2s" repeatCount="indefinite" path="M120 95 C170 40 230 40 280 95"/></circle><circle r="5" fill="#c4b5fd"><animateMotion dur="2s" begin="1s" repeatCount="indefinite" path="M280 100 C230 150 170 150 120 100"/></circle>'
        s+='<text x="200" y="168" fill="#7fd8ff" font-family="monospace" font-size="11" text-anchor="middle">repadmin /replsummary</text>'
        return _bn('a3','ad',s)
    if slug=='dhcp-windows-server':
        s=_box(30,70,90,50,'#3ee0ff','DHCP')
        for i,(y,ip) in enumerate([(25,'10.1.0.100'),(80,'10.1.0.101'),(135,'10.1.0.102')]):
            s+=_box(270,y,110,32,'#a78bfa',ip,10)+_flow(f'M120 95 C190 95 200 {y+16} 268 {y+16}','#3ee0ff',1+i*.3)
        return _bn('n1','net',s)
    if slug=='vlan-inter-vlan':
        s=_box(150,20,100,34,'#3ee0ff','ROUTEUR')+_box(120,90,160,34,'#3ee0ff','SWITCH')+_flow('M200 54 V88','#3ee0ff')
        for x,c,t in [(40,'#3ee0ff','VLAN 10'),(160,'#3ee0ff','VLAN 10'),(280,'#a78bfa','VLAN 20')]:
            s+=_box(x,145,80,28,c,t,10)+_flow(f'M{x+40} 143 L200 124','#a78bfa' if '20' in t else '#3ee0ff')
        return _bn('n2','net',s)
    if slug=='nmap-qui-est-sur-mon-wifi':
        s=''.join(f'<circle cx="110" cy="95" r="{r}" fill="none" stroke="#a78bfa" stroke-opacity=".4"/>' for r in (25,50,75))
        s+='<path d="M110 95 L110 20 A75 75 0 0 1 175 58Z" fill="#a78bfa" opacity=".3"><animateTransform attributeName="transform" type="rotate" from="0 110 95" to="360 110 95" dur="3s" repeatCount="indefinite"/></path>'
        for x,y in [(80,60),(150,120),(140,55),(70,130)]: s+=f'<circle cx="{x}" cy="{y}" r="4" fill="#3ee0ff"><animate attributeName="opacity" values=".2;1;.2" dur="1.5s" repeatCount="indefinite"/></circle>'
        for i,t in enumerate(['$ nmap -sn 192.168.1.0/24','Host 192.168.1.1  up','Host 192.168.1.23 up','Host 192.168.1.42 up']):
            s+=f'<text x="210" y="{60+i*24}" fill="{"#c4b5fd" if i==0 else "#86efac"}" font-family="monospace" font-size="11">{t}</text>'
        return _bn('c1','cyber',s)
    if slug=='ssh-durci-ubuntu':
        s='<rect x="30" y="30" width="230" height="130" rx="10" fill="#03121a" stroke="#2dd4bf"/>'
        for i,t in enumerate(['$ ssh-copy-id dave@srv','PasswordAuthentication no','PermitRootLogin no','$ sudo ufw allow 22/tcp']):
            s+=f'<text x="44" y="{60+i*26}" fill="{"#5eead4" if t[0]=="$" else "#86efac"}" font-family="monospace" font-size="11">{t}</text>'
        s+='<g transform="translate(325 95)"><rect x="-28" y="-6" width="56" height="46" rx="8" fill="#063b3b" stroke="#5eead4" stroke-width="2"/><path d="M-16 -6 V-20 A16 16 0 0 1 16 -20 V-6" fill="none" stroke="#5eead4" stroke-width="5"/><circle cy="14" r="6" fill="#5eead4"/><animateTransform attributeName="transform" type="translate" values="325 95;325 90;325 95" dur="2.4s" repeatCount="indefinite"/></g>'
        return _bn('l1','linux',s)
    if slug=='script-diagnostic-pc':
        s='<rect x="30" y="30" width="200" height="130" rx="10" fill="#012456" stroke="#7cc4ff"/><text x="44" y="56" fill="#fff" font-family="monospace" font-size="11">PS&gt; .\\diag.ps1</text>'
        for i,(t,v) in enumerate([('CPU','34 %'),('RAM','61 %'),('Disque C:','OK'),('Réseau','OK')]):
            s+=f'<text x="44" y="{82+i*20}" fill="#cfe6ff" font-family="monospace" font-size="11">{t}</text><text x="214" y="{82+i*20}" fill="#3ddc84" font-family="monospace" font-size="11" text-anchor="end">{v}</text>'
        for i,h in enumerate([50,80,35,95,60]): s+=f'<rect x="{260+i*22}" y="{160-h}" width="14" height="{h}" rx="3" fill="#3ee0ff" opacity=".8"><animate attributeName="height" values="{h};{h*.6:.0f};{h}" dur="{1.4+i*.2}s" repeatCount="indefinite"/><animate attributeName="y" values="{160-h};{160-h*.6:.0f};{160-h}" dur="{1.4+i*.2}s" repeatCount="indefinite"/></rect>'
        return _bn('s1','support',s)
    return _bn('x','ad','')
