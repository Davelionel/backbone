/* BACKBONE 0 · FR / EN liquid-glass toggle */
(() => {
const EN = {
'AREA 0 · LÀ OÙ TOUT PASSE':'AREA 0 · WHERE EVERYTHING FLOWS','TOUCHE POUR PASSER':'TAP TO SKIP','Fiches':'Guides',
'EN LIGNE':'ONLINE','LATENCE':'LATENCY','PAQUETS':'PACKETS','BIENVENUE DANS AREA 0':'WELCOME TO AREA 0',
'Là où':'Where','tout passe.':'it all flows.',
'Les commandes de chaque vidéo et de vrais TP à refaire chez toi. Support TI, Windows Server, Active Directory, réseau, Linux et cyber.':'The commands from every video and real hands-on labs to redo at home. IT support, Windows Server, Active Directory, networking, Linux and cyber.',
'Voir les TP ↓':'See the labs ↓','Les fiches':'The guides','✦ TOUCHE-MOI · JE ME RECONSTRUIS':'✦ TAP ME · I REBUILD MYSELF','DAVE · SUPPORT TI':'DAVE · IT SUPPORT','Portrait de Dave Lionel Djapi, technicien support TI, formé de particules':'Portrait of Dave Lionel Djapi, IT support technician, made of particles',
'TP pratiques':'hands-on labs','commandes à copier':'commands to copy','100 % gratuit':'100% free',
'CATÉGORIES':'CATEGORIES','Choisis ton terrain':'Pick your field',
"Chaque domaine de l'IT a ses TP. Touche une carte pour voir les siens.":'Every IT field has its labs. Tap a card to see them.',
'3 TP':'3 labs','2 TP':'2 labs','1 TP':'1 lab','Réseau':'Networking','RÉSEAU':'NETWORKING','Support TI':'IT Support','SUPPORT TI':'IT SUPPORT',
'Domaine, OU, GPO, réplication':'Domain, OUs, GPOs, replication','DHCP, VLAN, routage':'DHCP, VLANs, routing',
'Scanner et sécuriser ton réseau':'Scan and secure your network','SSH, clés, pare-feu UFW':'SSH, keys, UFW firewall',
'Scripts et dépannage au quotidien':'Scripts and everyday troubleshooting','Les TP':'The labs',
'De vrais travaux pratiques, pas à pas, avec la vérification à la fin. Choisis ta catégorie.':'Real hands-on labs, step by step, with a check at the end. Pick your category.',
'Tous':'All','Active Directory : ton premier domaine':'Active Directory: your first domain',
'Installer AD DS sur Windows Server et créer le domaine corp.local, avec DNS.':'Install AD DS on Windows Server and create the corp.local domain, with DNS.',
'● Débutant':'● Beginner','● Intermédiaire':'● Intermediate','● Avancé':'● Advanced',
'OU, utilisateurs et GPO : en PowerShell':'OUs, users and GPOs: in PowerShell',
'Créer une OU, un utilisateur, un groupe, puis appliquer une GPO et la vérifier sur un poste.':'Create an OU, a user and a group, then apply a GPO and check it on a PC.',
'Réplication AD : entre 2 sites':'AD replication: across 2 sites',
'Deux contrôleurs de domaine, deux sites, un lien de site et repadmin.':'Two domain controllers, two sites, a site link and repadmin.',
'Serveur DHCP : sur Windows Server':'DHCP server: on Windows Server',
"Installer le rôle DHCP, l'autoriser dans AD, créer une étendue et voir les baux.":'Install the DHCP role, authorize it in AD, create a scope and see the leases.',
'VLAN : et routage inter-VLAN':'VLANs: and inter-VLAN routing',
'Séparer deux services en VLAN, puis les faire communiquer avec un router-on-a-stick.':'Split two departments into VLANs, then let them talk with a router-on-a-stick.',
'Nmap : qui est sur mon Wi-Fi ?':"Nmap: who's on my Wi-Fi?",
'Lister les appareils connectés à ton réseau, puis repérer les services ouverts sur ta box.':'List the devices on your network, then spot the open services on your router.',
'SSH : sécurisé sur Ubuntu':'SSH: hardened on Ubuntu',
'Connexion par clé, mot de passe et root désactivés, et pare-feu UFW.':'Key-based login, passwords and root disabled, and a UFW firewall.',
'Script PowerShell : diagnostic PC':'PowerShell script: PC diagnostics',
'Un script qui affiche uptime, RAM, disque, IP, Internet et DNS en une seule commande.':'One script that shows uptime, RAM, disk, IP, Internet and DNS in a single command.',
'RÉSULTAT':'RESULTS','Ça parle de lui-même':'It speaks for itself','Une vidéo concrète, des techniciens qui la gardent.':'One practical video, and techs who keep it.',
'SUPPORT TI · TIKTOK':'IT SUPPORT · TIKTOK','VIDÉO PHARE':'FEATURED VIDEO','Une vidéo.':'One video.','6 pannes réglées.':'6 issues fixed.',
'« Les 6 pannes que tout technicien support reçoit chaque semaine » : PC lent, DHCP, DNS, compte bloqué, imprimante et Outlook, avec la solution de chacune en 2 minutes.':'“The 6 issues every support tech gets every week”: slow PC, DHCP, DNS, locked account, printer and Outlook, with the fix for each in 2 minutes.',
"J'AIME SUR TIKTOK · ET DES DIZAINES DE NOUVEAUX ABONNÉS":'LIKES ON TIKTOK · AND DOZENS OF NEW FOLLOWERS',
'Voir la fiche':'See the guide','Une fiche par vidéo, avec toutes les commandes. Garde-la, elle te servira au boulot.':'One guide per video, with every command. Keep it, you will use it at work.',
'FICHE 01':'GUIDE 01','FICHE 02':'GUIDE 02','FICHE 03':'GUIDE 03','Les 6 pannes du support TI':'The 6 IT support issues',
"PC lent, pas d'IP, DNS, compte verrouillé, imprimante, Outlook. Les réflexes de tous les jours.":'Slow PC, no IP, DNS, locked account, printer, Outlook. Everyday reflexes.',
'Ouvrir la fiche':'Open the guide','Écran bleu : trouver la cause':'Blue screen: find the cause',
"Du code d'arrêt au mode sans échec, en 6 étapes, même si Windows ne démarre plus.":"From the stop code to Safe Mode, in 6 steps, even if Windows won't boot.",
'Réplication Active Directory':'Active Directory replication',
'Deux sites, deux contrôleurs de domaine : intra-site, inter-site, lien de site et repadmin.':'Two sites, two domain controllers: intra-site, inter-site, site link and repadmin.',
'BACKBONE 0 · Area 0, là où tout passe. On décode la tech en 60 s.':'BACKBONE 0 · Area 0, where everything flows. We decode tech in 60 s.',
'Précédent':'Previous','JEU · AZ-900':'GAME · AZ-900','Révise en jouant':'Study while you play',
'Cloud Quest : ton jeu pour préparer la certification Azure Fundamentals.':'Cloud Quest: your game to prepare for the Azure Fundamentals certification.',
'● JOUABLE GRATUITEMENT':'● FREE TO PLAY',"Sauve le data center, apprends l'AZ-900":'Save the data center, learn AZ-900',
"Le data center brûle, le boss panique et la facture explose. Choisis ton héros, réponds juste, bats les boss… et apprends le cloud Azure sans t'ennuyer.":'The data center is on fire, the boss is panicking and the bill is exploding. Pick your hero, answer right, beat the bosses… and learn Azure cloud without getting bored.',
'héros':'heroes','certification':'certification','gratuit':'free','Jouer':'Play','PROJET RÉSEAU':'NETWORK PROJECT','Une banque. 4 agences. 2 villes.':'One bank. 4 branches. 2 cities.',
"Mon projet Cisco Packet Tracer : tout le réseau d'une banque, de Montréal à Toronto.":"My Cisco Packet Tracer project: a bank's entire network, from Montreal to Toronto.",
'● TOPOLOGIE RÉELLE':'● REAL TOPOLOGY','Montréal ↔ Toronto, en GRE chiffré IPsec':'Montreal ↔ Toronto, over GRE encrypted with IPsec',
"Le siège à Montréal, trois agences à Toronto : Midtown, Financial District et The Beaches. 7 VLAN par site, Wi-Fi d'entreprise, téléphonie IP et un bâtiment entièrement connecté.":"Head office in Montreal, three branches in Toronto: Midtown, Financial District and The Beaches. 7 VLANs per site, enterprise Wi-Fi, IP phones and a fully connected building.",
'sites':'sites','sous-réseaux':'subnets','tunnel IPsec':'IPsec tunnel','Voir le projet':'See the project','CLASSIFIÉ':'CLASSIFIED','Ouvre le dossier':'Open the file','Classifié : ouvre le dossier Banque Nordia':'Classified: open the Nordia Bank file','Suivant':'Next',"Noyau 3D d'Area 0 : fais-le tourner":'Area 0 3D core: spin it'
};
const SKIP = new Set(['SCRIPT','STYLE','CODE','PRE','svg','SVG','TEXTAREA']);
const nodes = [], attrs = [];
const rich = [...document.querySelectorAll('[data-en]')].map(e => [e, e.innerHTML, e.getAttribute('data-en')]);
const walk = el => { for (const n of el.childNodes) {
  if (n.nodeType === 3) { const k = n.nodeValue.replace(/\s+/g, ' ').trim(); if (EN[k]) nodes.push([n, n.nodeValue, n.nodeValue.replace(k, EN[k])]); }
  else if (n.nodeType === 1 && !SKIP.has(n.tagName) && !n.classList.contains('lang') && !n.hasAttribute('data-en')) walk(n);
} };
walk(document.body);
document.querySelectorAll('[aria-label]').forEach(e => { const v = e.getAttribute('aria-label'); if (EN[v]) attrs.push([e, v, EN[v]]); });
const docFR = document.title;

// --- toggle markup
const t = document.createElement('button');
t.className = 'lang'; t.type = 'button'; t.setAttribute('role', 'switch'); t.setAttribute('aria-label', 'Langue / Language');
t.innerHTML = '<span class="lang-knob"></span><span class="lang-o" data-l="fr">FR</span><span class="lang-o" data-l="en">EN</span>';
const nav = document.querySelector('.bar .nav');
(nav?.querySelector('.soc') ? nav.insertBefore(t, nav.querySelector('.soc')) : (nav || document.body).appendChild(t));

const set = (l, anim) => {
  const en = l === 'en';
  nodes.forEach(([n, fr, e]) => n.nodeValue = en ? e : fr);
  rich.forEach(([e, fr, x]) => e.innerHTML = en ? x : fr);
  attrs.forEach(([e, fr, x]) => e.setAttribute('aria-label', en ? x : fr));
  document.documentElement.lang = en ? 'en' : 'fr';
  t.classList.toggle('en', en); t.setAttribute('aria-checked', en);
  dispatchEvent(new Event('bblang'));
  if (anim) { t.classList.remove('squish'); void t.offsetWidth; t.classList.add('squish'); }
  try { localStorage.setItem('bb-lang', l); } catch (e) {}
};
let cur = 'fr';
try { cur = localStorage.getItem('bb-lang') || (navigator.language || '').startsWith('en') && 'en' || 'fr'; } catch (e) {}
set(cur, false);
t.addEventListener('click', () => { cur = cur === 'fr' ? 'en' : 'fr'; set(cur, true); if (navigator.vibrate) navigator.vibrate(8); });
})();
