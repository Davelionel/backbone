from proj_en import tag, EN as EN_TXT, SITES_EN
import json as _json
# Projet Packet Tracer : Banque Nordia (fictive) — Montréal + 3 agences à Toronto
SITES = {
 'mtl': dict(n='Montréal · Siège social', c='#3ddc84', r='Router15', lan='192.168.1–7.0/24', wan='110.23.45.0/30 vers le FAI',
   d="Le siège et la salle des serveurs : DHCP, RADIUS et contrôleur Wi-Fi (WLC). Le poste IT surveille tout depuis ici.",
   t=['WLC', 'RADIUS', 'DHCP', 'GRE + IPsec']),
 'fd': dict(n='Toronto · Financial District', c='#ffd84d', r='Router13', lan='192.168.110–170.0/24', wan='110.23.45.4/30 vers le FAI',
   d="L'agence principale de Toronto. Elle relie les deux autres agences et garde le tunnel GRE chiffré IPsec vers Montréal. Elle a ses propres serveurs et un 2e WLC.",
   t=['Hub Toronto', 'WLC 2', 'GRE + IPsec', '2 liens /30']),
 'mi': dict(n='Toronto · Midtown', c='#3ee0ff', r='Router (site 1)', lan='192.168.10–70.0/24', wan='192.168.100.0/30 vers Financial District',
   d="Agence de quartier avec son propre serveur DHCP (DHCP_MI), téléphones IP, Wi-Fi employés et visiteurs séparés.",
   t=['DHCP_MI', 'VoIP', 'IoT']),
 'be': dict(n='Toronto · The Beaches', c='#ff9f43', r='Router11', lan='192.168.210–250.0/24 + .68 et .78', wan='192.168.101.0/30 vers Financial District',
   d="La plus petite agence. Même plan de VLAN que les autres, avec son serveur DHCP_BA et ses capteurs IoT.",
   t=['DHCP_BA', 'VoIP', 'IoT']),
}
VLANS = [('10','ADMIN'),('20','FINANCE'),('30','WIFI_EMP'),('40','WIFI_VISITEURS'),('50','SERVEURS'),('60','VOICE'),('70','IOT')]
OCT = {'mtl':lambda v:f'{v[0]}', 'mi':lambda v:f'{v}', 'fd':lambda v:f'1{v}', 'be':lambda v:{'60':'68','70':'78'}.get(v,f'2{v}')}

def map_svg():
    P = {'mtl':(140,110),'isp':(400,70),'fd':(470,250),'mi':(250,370),'be':(570,390),'web':(620,70)}
    L = [('mtl','isp','#ff4d6d','110.23.45.0/30',''),('fd','isp','#ff4d6d','110.23.45.4/30',''),
         ('fd','mi','#ff4d6d','192.168.100.0/30',''),('fd','be','#ff4d6d','192.168.101.0/30',''),('isp','web','#3ddc84','209.11.24.0/24','')]
    s = '<svg class="pmap" viewBox="0 0 700 460" role="img" aria-label="Carte du réseau de la Banque Nordia">'
    s += '<defs><filter id="pglow"><feGaussianBlur stdDeviation="4"/></filter><pattern id="pgrid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern></defs><rect width="700" height="460" fill="url(#pgrid)"/>'
    s += '<text x="40" y="40" class="pm-city">MONTRÉAL</text><text x="668" y="226" class="pm-city" text-anchor="end">TORONTO</text>'
    s += '<rect x="190" y="200" width="490" height="245" rx="26" fill="none" stroke="#ffffff1a" stroke-dasharray="4 8"/>'
    for a,b,c,lab,_ in L:
        (x1,y1),(x2,y2) = P[a],P[b]
        s += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-opacity=".55" stroke-width="2"/>'
        lx,ly={'192.168.101.0/30':(590,320),'192.168.100.0/30':(330,300)}.get(lab,((x1+x2)/2,(y1+y2)/2-8))
        s += f'<text x="{lx}" y="{ly}" class="pm-lab" text-anchor="middle">{lab}</text>'
    gre = f'M{P["mtl"][0]} {P["mtl"][1]} Q 250 260 {P["fd"][0]} {P["fd"][1]}'
    s += f'<path d="{gre}" fill="none" stroke="#ff4fd8" stroke-width="7" opacity=".25" filter="url(#pglow)"/><path id="gre" d="{gre}" fill="none" stroke="#ff4fd8" stroke-width="3" stroke-dasharray="10 8"><animate attributeName="stroke-dashoffset" from="36" to="0" dur="1s" repeatCount="indefinite"/></path>'
    s += '<text x="215" y="232" class="pm-lab" fill="#ff9ff0" style="fill:#ff9ff0">GRE + IPsec · 10.10.10.0/30</text>'
    for i in range(3): s += f'<circle r="5" fill="#fff"><animateMotion dur="2.4s" begin="{i*.8}s" repeatCount="indefinite" path="{gre}"/></circle>'
    for a,b in [('mtl','isp'),('isp','fd'),('fd','mi'),('fd','be')]:
        (x1,y1),(x2,y2)=P[a],P[b]; s += f'<circle r="3.5" fill="#ff8fa3"><animateMotion dur="1.8s" repeatCount="indefinite" path="M{x1} {y1} L{x2} {y2}"/></circle>'
    # ISP + web
    x,y=P['isp']; s += f'<g><circle cx="{x}" cy="{y}" r="30" fill="#0a1430" stroke="#ff4d6d" stroke-width="2"/><text x="{x}" y="{y+5}" class="pm-n" text-anchor="middle">FAI</text><text x="{x}" y="{y+50}" class="pm-lab" text-anchor="middle">Routeur 2811</text></g>'
    x,y=P['web']; s += f'<g><rect x="{x-38}" y="{y-24}" width="76" height="48" rx="10" fill="#06251a" stroke="#3ddc84" stroke-width="2"/><text x="{x}" y="{y-2}" class="pm-n" text-anchor="middle" style="font-size:12px">WEB-01/02</text><text x="{x}" y="{y+14}" class="pm-lab" text-anchor="middle">Internet</text></g>'
    short={'mtl':'MTL','fd':'FIN. DIST.','mi':'MIDTOWN','be':'BEACHES'}
    for k,v in SITES.items():
        x,y=P[k]; s += f'<g class="psite" data-s="{k}" tabindex="0" role="button" aria-label="{v["n"]}"><circle cx="{x}" cy="{y}" r="46" fill="{v["c"]}" opacity=".12" class="halo"/><circle cx="{x}" cy="{y}" r="32" fill="#071228" stroke="{v["c"]}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="7" fill="{v["c"]}"><animate attributeName="r" values="6;9;6" dur="2s" repeatCount="indefinite"/></circle><text x="{x}" y="{y+56}" class="pm-n" text-anchor="middle">{short[k]}</text></g>'
    return s + '</svg>'

def vlan_table():
    h = '<div class="vt-wrap"><table class="vt"><thead><tr><th>VLAN</th><th>Rôle</th><th>Montréal</th><th>Midtown</th><th>Fin. District</th><th>Beaches</th></tr></thead><tbody>'
    for v,n in VLANS:
        h += f'<tr><td><b>{v}</b></td><td>{n}</td>' + ''.join(f'<td>192.168.{OCT[k](v)}.0/24</td>' for k in ['mtl','mi','fd','be']) + '</tr>'
    return h + '</tbody></table></div>'

PROTOS = [
 ('Couche 2 · commutation', '#3ee0ff', [
   ('Ethernet', 'Fast Ethernet vers les postes et Gigabit (Gig0/x) entre les switchs et les routeurs.'),
   ('802.1Q', 'Les trunks entre switchs transportent les 7 VLAN sur un seul câble, avec une étiquette par trame.'),
   ('STP', 'Spanning Tree coupe les boucles créées par les liens redondants entre switchs.'),
   ('EtherChannel', 'Les liens doublés et triplés entre switchs sont regroupés en un seul lien logique, plus rapide et sans coupure.'),
   ('CDP', 'Les téléphones IP l\'utilisent pour apprendre leur VLAN voix auprès du switch.'),
   ('PoE 802.3af', 'Les switchs 3560-24PS alimentent les téléphones IP par le câble réseau.')]),
 ('Couche 3 · routage', '#a78bfa', [
   ('Routage inter-VLAN', 'Les switchs multicouches 3560 routent entre les VLAN avec leurs interfaces SVI.'),
   ('IPv4 + VLSM', 'Des /24 pour chaque VLAN, des /30 pour les liens point à point entre routeurs.'),
   ('GRE', 'Le tunnel 10.10.10.0/30 relie Montréal au Financial District à travers le FAI, comme un câble privé.'),
   ('IPsec · ESP', 'Chiffre tout ce qui passe dans le tunnel GRE : sur Internet, personne ne peut lire les données de la banque.'),
   ('IKE / ISAKMP', 'Les deux routeurs négocient les clés de chiffrement et vérifient leur identité avant d\'ouvrir le tunnel.'),
   ('ACL', 'Des listes de contrôle d\'accès sur les interfaces : le Wi-Fi visiteurs sort sur Internet mais ne touche jamais l\'admin, la finance ni les serveurs.'),
   ('NAT / PAT', 'Les adresses privées 192.168.x.x sortent sur Internet avec l\'adresse publique du routeur.'),
   ('Route par défaut', 'Tout ce qui ne va pas vers une agence part vers le FAI : 0.0.0.0/0.'),
   ('ARP', 'Trouve l\'adresse MAC qui correspond à une IP sur chaque réseau local.'),
   ('ICMP', 'Le ping et le traceroute qui ont servi à tester chaque lien, d\'un bout à l\'autre du réseau.')]),
 ('WAN · liens séries', '#ff4d6d', [
   ('Liens séries (HDLC / PPP)', 'Les liens Se0/0/x entre routeurs et vers le FAI. HDLC par défaut sur Cisco, PPP si on veut de l\'authentification.')]),
 ('Services', '#3ddc84', [
   ('DHCP + relais', 'Chaque site a son serveur DHCP sur le VLAN 50. Les autres VLAN y arrivent grâce à ip helper-address.'),
   ('DNS', 'Traduit les noms des serveurs WEB-01 et WEB-02 en adresses IP.'),
   ('HTTP / HTTPS', 'Les serveurs web chez le FAI (209.11.24.21 et .22), et la page de gestion des objets connectés.')]),
 ('Wi-Fi d\'entreprise', '#ffd84d', [
   ('CAPWAP', 'Les points d\'accès lightweight 3702i ne se configurent pas un par un comme des AP autonomes : ils trouvent le WLC et reçoivent automatiquement toute leur config.'),
   ('WLAN sur le WLC', 'Chaque SSID est créé sur le contrôleur et relié à son VLAN : WIFI_EMP au VLAN 30, WIFI_VISITEURS au VLAN 40.'),
   ('802.11', 'Deux réseaux séparés : WIFI_EMP pour le personnel, WIFI_VISITEURS pour le public.'),
   ('RADIUS · WPA2-Entreprise', 'Les employés se connectent avec leur propre identifiant, vérifié par le serveur RADIUS.')]),
 ('Voix · IoT', '#ff9f43', [
   ('SCCP · CME', 'Les téléphones Cisco 7960 s\'enregistrent auprès du routeur (Call Manager Express) et reçoivent leur numéro.'),
   ('RTP', 'Transporte la voix pendant l\'appel, sur le VLAN 60.'),
   ('IoT · serveur d\'enregistrement', 'Caméras, portes, détecteurs et sirènes s\'enregistrent sur un serveur et se pilotent depuis le VLAN 70.')]),
]

def protos():
    h = '<div class="pr-grid">'
    for g,c,items in PROTOS:
        h += f'<div class="pr-g rv" style="--c:{c}"><h3>{g}</h3>' + ''.join(f'<details class="pr"><summary>{n}</summary><p>{d}</p></details>' for n,d in items) + '</div>'
    return h + '</div>'

def build(head, BG, bar, FOOT, END):
    sites = ''.join(f'<div class="ps-card" data-s="{k}" style="--c:{v["c"]}"><small>{v["r"]}</small><h3>{v["n"]}</h3><p>{v["d"]}</p><dl><dt>LAN</dt><dd>{v["lan"]}</dd><dt>WAN</dt><dd>{v["wan"]}</dd></dl><div class="ps-tags">'+''.join(f'<span>{t}</span>' for t in v['t'])+'</div></div>' for k,v in SITES.items())
    p = head('Banque Nordia : le réseau de 4 agences · BACKBONE 0','../','Mon projet Packet Tracer : le réseau complet d\'une banque fictive, un siège à Montréal et 3 agences à Toronto.')+BG+bar('../')
    p += f'''<main>
<section class="f-hero"><a class="back rv" href="../#projet">← Accueil</a><br><span class="kicker rv"><i></i>PROJET RÉSEAU · CISCO PACKET TRACER</span>
<h1 class="rv" data-d="80">Banque Nordia : <span class="g">4 agences, 2 villes, 1 réseau.</span></h1>
<p class="lead rv" data-d="160">J'ai construit tout le réseau d'une banque fictive : le siège à <b>Montréal</b> et trois agences dans différents quartiers de <b>Toronto</b>. VLAN, Wi-Fi d'entreprise, téléphonie IP, objets connectés, et un tunnel GRE chiffré en IPsec entre les deux villes.</p>
<div class="tp-meta rv" data-d="220"><span>👤 Par Dave Lionel</span><span>🏦 4 sites</span><span>🧩 28 sous-réseaux</span><span>🔐 GRE + IPsec</span><span>📡 2 contrôleurs Wi-Fi</span><span>⚙️ 27 protocoles</span></div></section>

<section class="pj-shot rv"><a href="../assets/projets/banque-nordia.jpg" id="lbopen"><img src="../assets/projets/banque-nordia.jpg" alt="Topologie Packet Tracer complète de la Banque Nordia" loading="lazy"><span class="zoom">⤢ Voir en grand</span></a><p class="cap">© Dave Lionel · Tu partages ? Tague <b>@backbone_000</b>. La vraie topologie, dans Cisco Packet Tracer. En vert : Montréal. En cyan, jaune et orange : les trois agences de Toronto.</p></section>

<section class="pj-story">
<article class="chap rv"><span class="num">01</span><h2>Le défi</h2><p>La Banque Nordia est née à Montréal. Elle ouvre trois agences à Toronto : <b>Midtown</b>, le <b>Financial District</b> et <b>The Beaches</b>. Le client veut que chaque employé, peu importe la ville, se connecte comme s'il était au siège. Mais un visiteur dans le hall ne doit jamais voir le réseau des finances : des <b>ACL</b> le bloquent dès l'entrée.</p></article>
<article class="chap rv"><span class="num">02</span><h2>Le même plan partout</h2><p>Chaque agence reçoit les <b>7 mêmes VLAN</b> : admin, finance, Wi-Fi employés, Wi-Fi visiteurs, serveurs, voix et IoT. Seul le 3<sup>e</sup> octet change selon le site. Un technicien qui connaît une agence connaît les quatre.</p></article>
<article class="chap rv"><span class="num">03</span><h2>Montréal ↔ Toronto</h2><p>Les deux villes passent par Internet, chez le même FAI. Pour que ça reste un réseau privé, un <b>tunnel GRE</b> (10.10.10.0/30), <b>chiffré avec IPsec</b>, relie le routeur de Montréal à celui du Financial District. GRE transporte le trafic entre les sites, IPsec le rend illisible pour n'importe qui sur Internet. Le Financial District relie ensuite Midtown et The Beaches par deux liens séries en /30.</p></article>
<article class="chap rv"><span class="num">04</span><h2>Un bureau intelligent</h2><p>Téléphones IP Cisco 7960 sur le VLAN voix, points d'accès <b>lightweight</b> pilotés par un <b>WLC</b> (chaque WLAN relié à son VLAN), et tout le bâtiment connecté sur son propre VLAN : caméras, portes, détecteurs de mouvement et de fumée, sirènes, climatiseurs, fenêtres, porte de garage.</p></article>
</section>

<section class="pj-map rv"><div class="sec-h"><div><small>LA CARTE</small><h2>Touche une agence</h2></div></div>
<div class="pm-box">{map_svg()}<div class="pm-info" id="pminfo"><small>Choisis un site sur la carte</small></div></div></section>

<section class="ps-grid">{sites}</section>

<section class="pj-vlan rv"><div class="sec-h"><div><small>PLAN D'ADRESSAGE</small><h2>7 VLAN × 4 sites</h2><p>Glisse le tableau sur le côté sur ton téléphone.</p></div></div>{vlan_table()}</section>

<section class="pj-vlan rv"><div class="sec-h"><div><small>PROTOCOLES</small><h2>Ce qui fait tourner le réseau</h2><p>Touche un protocole pour voir son rôle dans la banque.</p></div></div>{protos()}</section>

<section class="pj-learn rv"><h2>Ce que ce projet m'a appris</h2><ul>
<li><b>Un plan d'adressage logique</b> fait gagner des heures de dépannage.</li>
<li><b>Séparer les VLAN</b> et poser des <b>ACL</b>, c'est la première ligne de sécurité : les visiteurs ne voient jamais la finance.</li>
<li>Un <b>WLC avec des AP lightweight</b>, c'est une seule config pour toutes les bornes, au lieu de les régler une par une.</li>
<li><b>GRE relie</b> deux sites à travers Internet comme s'ils étaient voisins, et <b>IPsec chiffre</b> tout ce qui passe dedans.</li>
<li>Les <b>objets connectés</b> ont leur place, mais sur leur propre VLAN, loin des postes de travail.</li></ul></section>

<section class="ask rv"><div><b>Toi, pour relier deux villes : GRE + IPsec, MPLS ou SD-WAN ?</b><p>Réponds en commentaire sous la vidéo 👇</p></div></section>
</main>
<script>
(()=>{{const D={{ {",".join(f"{k}:{{n:'{v['n']}',c:'{v['c']}',lan:'{v['lan']}',wan:'{v['wan']}',d:{v['d']!r}}}" for k,v in SITES.items())} }};
const DE={_json.dumps({k:dict(n=EN_TXT.get(v['n'],v['n']) if k!='mtl' else 'Montreal · Head office', d=EN_TXT.get(v['d'],v['d']), lan=SITES_EN[k].get('lan',v['lan']), wan=SITES_EN[k]['wan']) for k,v in SITES.items()}, ensure_ascii=False)};
const box=document.getElementById('pminfo');let cur='mtl';const en=()=>document.documentElement.lang==='en';
const pick=k=>{{cur=k;const v=en()?DE[k]:D[k];document.querySelectorAll('.psite').forEach(g=>g.classList.toggle('on',g.dataset.s===k));
box.style.setProperty('--c',D[k].c);box.innerHTML='<small style="color:'+D[k].c+'">'+(en()?'SELECTED SITE':'SITE SÉLECTIONNÉ')+'</small><h3>'+v.n+'</h3><p>'+v.d+'</p><dl><dt>LAN</dt><dd>'+v.lan+'</dd><dt>WAN</dt><dd>'+v.wan+'</dd></dl>';
box.classList.remove('pop');void box.offsetWidth;box.classList.add('pop');if(navigator.vibrate)navigator.vibrate(8);}};
document.querySelectorAll('.psite').forEach(g=>{{g.addEventListener('click',()=>pick(g.dataset.s));g.addEventListener('keydown',e=>{{if(e.key==='Enter'||e.key===' '){{e.preventDefault();pick(g.dataset.s)}}}})}});
pick('mtl');addEventListener('bblang',()=>pick(cur));
const lb=document.createElement('div');lb.className='lb';lb.innerHTML='<div class="lb-sc"><img src="../assets/projets/banque-nordia.jpg" alt="Topologie complète, © Dave Lionel"></div><div class="lb-bar"><button data-z="-1" aria-label="Dézoomer">−</button><span class="lb-p">100 %</span><button data-z="1" aria-label="Zoomer">+</button><button class="lb-x" aria-label="Fermer">✕</button></div><div class="lb-hint" data-en="Pinch to zoom · drag to move around">Pince pour zoomer · glisse pour te déplacer</div>';
document.body.appendChild(lb);const sc=lb.querySelector('.lb-sc'),im=lb.querySelector('img'),pc=lb.querySelector('.lb-p');let z=1;
const fit=()=>Math.min(1,(innerWidth-24)/1919);
const zoom=(nz,cx,cy)=>{{nz=Math.max(1,Math.min(5,nz));const r=sc.getBoundingClientRect();cx=cx??r.width/2;cy=cy??r.height/2;const fx=(sc.scrollLeft+cx)/im.offsetWidth,fy=(sc.scrollTop+cy)/im.offsetHeight;z=nz;im.style.width=(1919*fit()*z)+'px';sc.scrollLeft=fx*im.offsetWidth-cx;sc.scrollTop=fy*im.offsetHeight-cy;pc.textContent=Math.round(z*100)+' %';}};
document.getElementById('lbopen').addEventListener('click',e=>{{e.preventDefault();lb.classList.add('on');document.documentElement.style.overflow='hidden';zoom(innerWidth<700?2.2:1);}});
const close=()=>{{lb.classList.remove('on');document.documentElement.style.overflow='';}};
lb.querySelector('.lb-x').onclick=close;addEventListener('keydown',e=>{{if(e.key==='Escape')close()}});
lb.querySelectorAll('[data-z]').forEach(b=>b.onclick=()=>zoom(z*(b.dataset.z>0?1.5:1/1.5)));
let last=0;im.addEventListener('click',e=>{{const t=Date.now();if(t-last<300){{const r=sc.getBoundingClientRect();zoom(z>1.6?1:2.5,e.clientX-r.left,e.clientY-r.top)}}last=t;}});
const pts=new Map();let d0=0,z0=1;
sc.addEventListener('pointerdown',e=>{{pts.set(e.pointerId,e);if(pts.size===2){{const[a,b]=[...pts.values()];d0=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);z0=z;}}}});
sc.addEventListener('pointermove',e=>{{if(!pts.has(e.pointerId))return;pts.set(e.pointerId,e);if(pts.size===2&&d0){{const[a,b]=[...pts.values()];const r=sc.getBoundingClientRect();zoom(z0*Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)/d0,(a.clientX+b.clientX)/2-r.left,(a.clientY+b.clientY)/2-r.top);}}}});
['pointerup','pointercancel','pointerleave'].forEach(t=>sc.addEventListener(t,e=>{{pts.delete(e.pointerId);if(pts.size<2)d0=0;}}));
sc.addEventListener('wheel',e=>{{if(e.ctrlKey){{e.preventDefault();const r=sc.getBoundingClientRect();zoom(z*(e.deltaY<0?1.1:1/1.1),e.clientX-r.left,e.clientY-r.top)}}}},{{passive:false}});
}})();
</script>
'''+FOOT+END('../').replace('</body>','<script src="../assets/i18n.js"></script>\n</body>')
    open('projets/banque-nordia.html','w').write(tag(p))
    return '''<div class="sec-h" id="projet"><div><small>PROJET RÉSEAU</small><h2 class="rv">Une banque. 4 agences. 2 villes.</h2><p class="rv" data-d="80">Mon projet Cisco Packet Tracer : tout le réseau d'une banque, de Montréal à Toronto.</p></div></div>
<a class="pj-home rv" href="projets/banque-nordia.html"><div class="pj-img"><img src="assets/projets/banque-nordia.jpg" alt="Topologie Packet Tracer de la Banque Nordia" loading="lazy"><span class="pj-live">● TOPOLOGIE RÉELLE</span></div>
<div class="pj-txt"><span class="pill">BANQUE NORDIA</span><h3>Montréal ↔ Toronto, en GRE chiffré IPsec</h3><p>Le siège à Montréal, trois agences à Toronto : Midtown, Financial District et The Beaches. 7 VLAN par site, Wi-Fi d'entreprise, téléphonie IP et un bâtiment entièrement connecté.</p>
<div class="pj-stats"><div><b>4</b><span>sites</span></div><div><b>28</b><span>sous-réseaux</span></div><div><b>1</b><span>tunnel IPsec</span></div></div><span class="pj-go">Voir le projet <i>→</i></span></div></a>
<a class="fab" href="projets/banque-nordia.html" aria-label="Classifié : ouvre le dossier Banque Nordia"><span class="fab-dot"></span><span class="fab-ic">🗂️</span><span class="fab-t"><small>CLASSIFIÉ</small>Ouvre le dossier</span><span class="fab-a">→</span></a>
'''
