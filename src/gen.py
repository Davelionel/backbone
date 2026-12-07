import os
from proj import build as build_proj
from art import ad,net,cyber,linux,support,case,tp_art
FONTS=''
TT='https://www.tiktok.com/@backbone_000'; IG='https://www.instagram.com/backbone__o/'
I_TT='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 2h-3.3v13.2a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9a6.3 6.3 0 1 0 5.3 6.2V8.6a8 8 0 0 0 4.7 1.5V6.8a4.7 4.7 0 0 1-4.7-4.8Z"/></svg>'
I_IG='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4Zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6Zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0ZM12 2c-2.7 0-3 0-4.1.1-1 0-1.8.2-2.4.5a5 5 0 0 0-2.9 2.9c-.3.6-.5 1.4-.5 2.4C2 9 2 9.3 2 12s0 3 .1 4.1c0 1 .2 1.8.5 2.4a5 5 0 0 0 2.9 2.9c.6.3 1.4.5 2.4.5 1.1.1 1.4.1 4.1.1s3 0 4.1-.1c1 0 1.8-.2 2.4-.5a5 5 0 0 0 2.9-2.9c.3-.6.5-1.4.5-2.4.1-1.1.1-1.4.1-4.1s0-3-.1-4.1c0-1-.2-1.8-.5-2.4a5 5 0 0 0-2.9-2.9c-.6-.3-1.4-.5-2.4-.5C15 2 14.7 2 12 2Zm0 1.8c2.7 0 3 0 4 .1.9 0 1.4.2 1.8.3.4.2.8.4 1.1.7.3.3.6.7.7 1.1.1.4.3.9.3 1.8.1 1 .1 1.3.1 4s0 3-.1 4c0 .9-.2 1.4-.3 1.8-.2.4-.4.8-.7 1.1-.3.3-.7.6-1.1.7-.4.1-.9.3-1.8.3-1 .1-1.3.1-4 .1s-3 0-4-.1c-.9 0-1.4-.2-1.8-.3a3 3 0 0 1-1.1-.7 3 3 0 0 1-.7-1.1c-.1-.4-.3-.9-.3-1.8-.1-1-.1-1.3-.1-4s0-3 .1-4c0-.9.2-1.4.3-1.8.2-.4.4-.8.7-1.1.3-.3.7-.6 1.1-.7.4-.1.9-.3 1.8-.3 1-.1 1.3-.1 4-.1Z"/></svg>'
SOC=f'<a class="soc" href="{TT}" aria-label="TikTok BACKBONE 0">{I_TT}</a><a class="soc" href="{IG}" aria-label="Instagram BACKBONE 0">{I_IG}</a>'
INTRO='<div id="intro" aria-hidden="true">\n  <div class="boot"></div>\n  <div class="wire"></div><div class="pk" style="animation-delay:.55s"></div><div class="pk" style="animation-delay:.75s"></div><div class="pk" style="animation-delay:.95s"></div>\n  <div class="ring"></div>\n  <div class="mark"><div class="word">'+''.join(f'<span style="animation-delay:{0.75+i*0.09:.2f}s">{c}</span>' for i,c in enumerate('BACKBONE'))+'<span class="z">0</span></div>\n  <div class="tagl">AREA 0 · LÀ OÙ TOUT PASSE</div></div>\n  <div class="skip">TOUCHE POUR PASSER</div>\n</div>\n'
def head(title,root,desc):
    return f'<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>{title}</title>\n<meta name="description" content="{desc}">\n<meta name="theme-color" content="#02050d">\n{FONTS}\n<link rel="stylesheet" href="{root}assets/site.css">\n</head>\n<body>\n'
BG='<canvas id="net" aria-hidden="true"></canvas><div class="glow-a"></div><div class="glow-b"></div><div class="grain"></div>\n'
bar=lambda r:f'<header class="bar"><a class="logo" href="{r}">BACKBONE <span class="zero">0</span></a><nav class="nav"><a href="{r}#fiches">Fiches</a><a href="{r}#tp">TP</a>{SOC}</nav><div class="progress"></div></header>\n'
FOOT=f'<footer><span>BACKBONE 0 · Area 0, là où tout passe. On décode la tech en 60 s.</span><div class="socs">{SOC}</div></footer>\n'
END=lambda r:f'<script src="{r}assets/site.js"></script>\n'+(f'<script src="{r}assets/i18n.js"></script>\n' if r=='' else '')+('<script type="module" src="assets/core.js"></script>\n' if r=='' else '')+'</body>\n</html>\n'
cmd=lambda c:f'<div class="cmd"><code>{c}</code></div>'
blk=lambda c:f'<div class="cmd block"><code>{c}</code></div>'
def page(path,root,title,kick,h1,lead,steps,ask,meta=None):
    p=head(title+' · BACKBONE 0',root,lead.replace('<b>','').replace('</b>',''))+BG+bar(root)
    p+=f'<main>\n<section class="f-hero"><a class="back rv" href="{root}#{"tp" if meta else "fiches"}">← {"Tous les TP" if meta else "Toutes les fiches"}</a><br><span class="kicker rv"><i></i>{kick}</span><h1 class="rv" data-d="80">{h1}</h1><p class="lead rv" data-d="160">{lead}</p>'
    if meta: p+='<div class="tp-meta rv" data-d="220">'+''.join(f'<span>{m}</span>' for m in meta)+'</div>'
    p+='</section>\n<section class="steps">\n'
    for (lab,tt),b,*cls in steps:
        p+=f'<article class="step rv {cls[0] if cls else ""}"><span class="node">{lab}</span><h2>{tt}</h2>{b}</article>\n'
    p+=f'</section>\n<section class="ask rv"><div><b>{ask}</b><p>Réponds en commentaire sous la vidéo 👇</p></div></section>\n</main>\n'+FOOT+END(root)
    open(path,'w').write(p)

# ================= FICHES (vidéos) =================
FICHES=[('6-pannes','🛠️','Les 6 pannes du support TI','PC lent, pas d\'IP, DNS, compte verrouillé, imprimante, Outlook. Les réflexes de tous les jours.',['ipconfig','flushdns','Spooler','AD']),
('ecran-bleu','💙','Écran bleu : trouver la cause','Du code d\'arrêt au mode sans échec, en 6 étapes, même si Windows ne démarre plus.',['BugCheck','sfc','DISM','chkdsk']),
('replication-ad','🧪','Réplication Active Directory','Deux sites, deux contrôleurs de domaine : intra-site, inter-site, lien de site et repadmin.',['dssite.msc','KCC','repadmin'])]
os.makedirs('fiches',exist_ok=True);os.makedirs('tp',exist_ok=True)
page('fiches/6-pannes.html','../','Les 6 pannes du support TI','SUPPORT TI · TOP 6','Les 6 pannes <span class="g">de chaque semaine.</span>',"Avant tout, demande : c'est <b>un seul utilisateur</b> (son poste, son compte) ou <b>tout le monde</b> (serveur, réseau, panne générale) ?",[
(('1','« Mon PC est super lent »'),'<p class="how">Ouvre le <b>Gestionnaire des tâches</b> : <b>Ctrl + Maj + Échap</b>.</p><ul><li>Trie par <b>Processeur</b> ou <b>Mémoire</b> : le coupable est en haut.</li><li>Onglet <b>Performance › Processeur</b> : regarde le <b>temps d\'activité</b>. 20 jours sans redémarrage ? Redémarre.</li></ul>'),
(('2','« Pas d\'adresse IP »'),'<p>Une adresse en <b>169.254.x.x</b> = le DHCP ne t\'a rien donné.</p>'+cmd('ipconfig')+cmd('ipconfig /release')+cmd('ipconfig /renew')+'<div class="tip">Toujours 169.254 ? Vérifie le câble ou le Wi-Fi, puis le serveur DHCP.</div>'),
(('3','« Internet marche, pas les sites »'),'<p>Si l\'IP répond mais pas le nom, c\'est le <b>DNS</b>.</p>'+cmd('ping 8.8.8.8')+cmd('ping google.com')+cmd('ipconfig /flushdns')+'<div class="tip">Toujours rien ? Carte réseau › IPv4 › Propriétés : vérifie le serveur DNS.</div>'),
(('4','« Mon compte est bloqué »'),'<p class="how">Ouvre <b>Utilisateurs et ordinateurs Active Directory</b> (<b>dsa.msc</b>), clic droit sur l\'utilisateur › <b>Réinitialiser le mot de passe</b>.</p><ul><li>Coche <b>Déverrouiller le compte de l\'utilisateur</b>.</li><li>Coche <b>L\'utilisateur doit changer le mot de passe à la prochaine ouverture de session</b>.</li></ul><p>En PowerShell :</p>'+cmd('Unlock-ADAccount -Identity jdupont')),
(('5','« L\'imprimante marche pas »'),'<p class="how">Ouvre <b>Services</b> (<b>Windows + R › services.msc</b>), clic droit sur <b>Spouleur d\'impression › Redémarrer</b>. La file se vide.</p><p>En PowerShell (admin) :</p>'+cmd('Restart-Service -Name Spooler')),
(('6','« Outlook s\'ouvre plus »'),'<p class="how">Lance-le en <b>mode sans échec</b> : <b>Windows + R</b>, puis :</p>'+cmd('outlook.exe /safe')+'<p>Ça marche ? Fichier › Options › <b>Compléments</b> : désactive-les un par un.</p>')],
"C'est quoi LA panne que tu reçois le plus ?")
page('fiches/ecran-bleu.html','../','Écran bleu','SUPPORT TI · ÉCRAN BLEU','Écran bleu ? <span class="g">Pas de panique.</span>','6 étapes pour trouver la cause et la régler, même si Windows ne démarre plus.',[
(('1','Lis le code d\'arrêt'),'<p>En bas de l\'écran bleu : par exemple <b>CRITICAL_PROCESS_DIED</b>, <b>IRQL_NOT_LESS_OR_EQUAL</b>, <b>MEMORY_MANAGEMENT</b>. Prends-le en photo ou scanne le QR code : c\'est ton premier indice.</p>'),
(('2','L\'Observateur d\'événements'),'<p class="how">Clic droit sur <b>Démarrer › Observateur d\'événements</b>, ou <b>Windows + R</b> :</p>'+cmd('eventvwr.msc')+'<p>Va dans <b>Journaux Windows › Système</b> et cherche l\'erreur <b>BugCheck, ID 1001</b> : elle donne le code et l\'heure du plantage.</p>'),
(('3','Un pilote récent ?'),'<p class="how">Clic droit sur <b>Démarrer › Gestionnaire de périphériques</b>, ouvre le pilote › onglet <b>Pilote</b> › <b>Restaurer le pilote</b>.</p><div class="tip">Une mise à jour Windows juste avant le problème ? Désinstalle-la aussi.</div>'),
(('4','Répare les fichiers système'),'<p class="how">Ouvre l\'<b>invite de commandes en administrateur</b>, puis :</p>'+cmd('sfc /scannow')+cmd('DISM /Online /Cleanup-Image /RestoreHealth')),
(('5','Teste la mémoire'),'<p class="how"><b>Windows + R</b>, puis redémarre quand il le propose :</p>'+cmd('mdsched')+'<div class="tip">Code MEMORY_MANAGEMENT ? C\'est souvent la RAM.</div>'),
(('6','Vérifie le disque'),'<p class="how">Invite de commandes en admin, réponds <b>O</b> pour vérifier au prochain redémarrage :</p>'+cmd('chkdsk C: /f /r')+'<p><b>/f</b> corrige les erreurs, <b>/r</b> répare les secteurs défectueux.</p>'),
(('+','Windows ne démarre plus ?'),'<p>Écran de récupération : <b>Dépannage › Options avancées › Paramètres de démarrage › 4) Activer le mode sans échec</b>. Puis refais les étapes 3 à 6.</p>')],
"C'est quoi le pire écran bleu que tu as vu ? Donne le code.")
page('fiches/replication-ad.html','../','Réplication Active Directory','PROJET CYBER · ACTIVE DIRECTORY','Réplication AD <span class="g">entre 2 sites.</span>','Comment Active Directory reste synchronisé entre deux contrôleurs de domaine, à Paris et à Montréal.',[
(('1','Le lab'),'<ul><li><b>DC01-PAR</b> : 10.1.0.10, sous-réseau 10.1.0.0/24, site PARIS.</li><li><b>DC02-MTL</b> : 10.2.0.10, sous-réseau 10.2.0.0/24, site MONTRÉAL.</li><li>Même domaine : <b>corp.local</b>.</li></ul>'),
(('2','Intra-site vs inter-site'),'<ul><li><b>Intra-site</b> (même site) : rapide, environ <b>15 secondes</b> après une modification.</li><li><b>Inter-site</b> : passe par un <b>lien de site</b>. Par défaut, coût <b>100</b> et réplication toutes les <b>180 minutes</b>.</li><li>Le <b>KCC</b> crée les connexions automatiquement, et un <b>serveur tête de pont</b> par site échange les changements.</li></ul>'),
(('3','Configurer les sites'),'<p class="how">Ouvre <b>Sites et services Active Directory</b> :</p>'+cmd('dssite.msc')+'<ul><li>Crée les sites <b>PARIS</b> et <b>MONTRÉAL</b>.</li><li>Dans <b>Sous-réseaux</b>, associe 10.1.0.0/24 à PARIS et 10.2.0.0/24 à MONTRÉAL.</li><li>Dans <b>Transports inter-sites › IP</b>, crée le lien <b>PARIS-MONTRÉAL</b>.</li></ul>'),
(('4','Accélérer le lien'),'<p>Propriétés du lien › <b>Répliquer toutes les</b> : passe de 180 à <b>15 minutes</b> (le minimum).</p>'),
(('5','Vérifier'),'<p class="how">Invite de commandes en admin sur un contrôleur de domaine :</p>'+cmd('repadmin /replsummary')+'<p><b>0 échec</b> = tout est synchronisé.</p>'),
(('6','Forcer la réplication'),'<p>Pressé ? Pousse tout, vers tous les sites :</p>'+cmd('repadmin /syncall /AdeP')+'<ul><li><b>A</b> : toutes les partitions</li><li><b>d</b> : noms complets (DN)</li><li><b>e</b> : tous les sites</li><li><b>P</b> : pousse les changements</li></ul>')],
"Tu as déjà monté un lab AD multi-sites ?")

# ================= TP =================
CATS=[('ad','Windows Server & AD'),('net','Réseau'),('cyber','Cyber'),('linux','Linux'),('support','Support TI')]
CN=dict(CATS)
LV={1:'<span class="lv1">● Débutant</span>',2:'<span class="lv2">● Intermédiaire</span>',3:'<span class="lv3">● Avancé</span>'}
TPS=[]
def tp(slug,cat,lvl,dur,title,short,lead,mat,steps,ask):
    TPS.append((slug,cat,lvl,dur,title,short))
    meta=[f'📁 {CN[cat]}',LV[lvl].replace('<span class="lv1">','').replace('<span class="lv2">','').replace('<span class="lv3">','').replace('</span>',''),f'⏱️ {dur}',f'🧰 {mat}']
    page(f'tp/{slug}.html','../',title,'TP · '+CN[cat].upper(),title.split(' : ')[0]+(' : <span class="g">'+title.split(' : ')[1]+'</span>' if ' : ' in title else ''),lead,steps,ask,meta)

tp('ad-ds-premier-domaine','ad',1,'45 min','Active Directory : ton premier domaine','Installer AD DS sur Windows Server et créer le domaine corp.local, avec DNS.',
'Transformer un Windows Server tout neuf en contrôleur de domaine pour <b>corp.local</b>.','1 VM Windows Server 2022, 4 Go de RAM',[
(('🎯','Objectif'),'<p>À la fin : un contrôleur de domaine <b>DC01</b> avec le DNS intégré, prêt à accueillir des utilisateurs et des PC.</p>','goal'),
(('1','Prépare le serveur'),'<p class="how">Donne-lui une <b>IP fixe</b> (ex. 10.1.0.10 / 24, DNS = lui-même) puis renomme-le. PowerShell en <b>admin</b> :</p>'+cmd('Rename-Computer -NewName DC01 -Restart')),
(('2','Installe le rôle AD DS'),cmd('Install-WindowsFeature AD-Domain-Services -IncludeManagementTools')),
(('3','Crée la forêt et le domaine'),'<p>Il te demande un mot de passe de restauration (DSRM), puis le serveur redémarre.</p>'+cmd('Install-ADDSForest -DomainName corp.local -DomainNetbiosName CORP -InstallDns')),
(('✓','Vérifie'),'<p>Reconnecte-toi en <b>CORP\\Administrateur</b>, puis :</p>'+cmd('Get-ADDomain')+cmd('Get-ADDomainController')+'<p>Tu vois <b>corp.local</b> et <b>DC01</b> ? C\'est gagné.</p>','check')],
"Tu as monté ton premier domaine ? Il s'appelle comment ?")

tp('ad-ou-utilisateurs-gpo','ad',2,'40 min','OU, utilisateurs et GPO : en PowerShell','Créer une OU, un utilisateur, un groupe, puis appliquer une GPO et la vérifier sur un poste.',
'Organiser ton domaine comme en entreprise : une OU par service, des groupes, et une GPO qui s\'applique vraiment.','Le domaine du TP précédent + 1 PC Windows 10/11 joint au domaine',[
(('🎯','Objectif'),'<p>Créer le service <b>Comptabilité</b> avec l\'utilisatrice <b>Julie Martin</b>, son groupe, et une GPO liée à l\'OU.</p>','goal'),
(('1','Crée l\'OU'),cmd('New-ADOrganizationalUnit -Name Comptabilite -Path "DC=corp,DC=local"')),
(('2','Crée l\'utilisateur'),'<p>Il te demandera le mot de passe :</p>'+blk('New-ADUser -Name "Julie Martin" -SamAccountName jmartin `\n  -UserPrincipalName jmartin@corp.local `\n  -Path "OU=Comptabilite,DC=corp,DC=local" `\n  -AccountPassword (Read-Host -AsSecureString "Mot de passe") `\n  -Enabled $true')),
(('3','Crée le groupe et ajoute-la'),cmd('New-ADGroup -Name GRP_Compta -GroupScope Global -Path "OU=Comptabilite,DC=corp,DC=local"')+cmd('Add-ADGroupMember -Identity GRP_Compta -Members jmartin')),
(('4','Crée et lie la GPO'),cmd('New-GPO -Name "Compta-Bureau" | New-GPLink -Target "OU=Comptabilite,DC=corp,DC=local"')+'<p class="how">Puis règle-la dans <b>gpmc.msc</b> : Configuration utilisateur › Stratégies › Modèles d\'administration › Bureau › Bureau › <b>Papier peint du Bureau</b>.</p>'),
(('✓','Vérifie sur le poste'),'<p>Connecte-toi avec <b>jmartin</b> sur le PC, puis :</p>'+cmd('gpupdate /force')+cmd('gpresult /r')+'<p>« Compta-Bureau » apparaît dans les <b>objets de stratégie appliqués</b> ? Parfait.</p>','check')],
"Quelle est la première GPO que tu as déployée au boulot ?")

TPS.append(('../fiches/replication-ad','ad',3,'1 h','Réplication AD : entre 2 sites','Deux contrôleurs de domaine, deux sites, un lien de site et repadmin.'))

tp('dhcp-windows-server','net',1,'30 min','Serveur DHCP : sur Windows Server','Installer le rôle DHCP, l\'autoriser dans AD, créer une étendue et voir les baux.',
'Distribuer automatiquement les adresses IP de ton réseau depuis le contrôleur de domaine.','DC01 (TP Active Directory) + 1 PC client',[
(('🎯','Objectif'),'<p>Les PC du réseau 10.1.0.0/24 reçoivent une IP entre <b>.100 et .200</b>, la passerelle et le DNS, sans rien configurer.</p>','goal'),
(('1','Installe le rôle'),cmd('Install-WindowsFeature DHCP -IncludeManagementTools')),
(('2','Autorise-le dans AD'),cmd('Add-DhcpServerInDC -DnsName dc01.corp.local -IPAddress 10.1.0.10')),
(('3','Crée l\'étendue'),cmd('Add-DhcpServerv4Scope -Name LAN -StartRange 10.1.0.100 -EndRange 10.1.0.200 -SubnetMask 255.255.255.0')),
(('4','Ajoute les options'),cmd('Set-DhcpServerv4OptionValue -ScopeId 10.1.0.0 -Router 10.1.0.1 -DnsServer 10.1.0.10 -DnsDomain corp.local')),
(('✓','Vérifie'),'<p>Sur le client :</p>'+cmd('ipconfig /renew')+'<p>Sur le serveur, tu vois le bail :</p>'+cmd('Get-DhcpServerv4Lease -ScopeId 10.1.0.0'),'check')],
"DHCP sur Windows Server ou sur le routeur : tu préfères quoi ?")

tp('vlan-inter-vlan','net',2,'45 min','VLAN : et routage inter-VLAN','Séparer deux services en VLAN, puis les faire communiquer avec un router-on-a-stick.',
'Isoler l\'Admin et les Élèves sur le même switch, puis laisser le routeur gérer le passage entre les deux.','Cisco Packet Tracer : 1 routeur, 1 switch, 2 PC',[
(('🎯','Objectif'),'<p><b>VLAN 10 ADMIN</b> (192.168.10.0/24) et <b>VLAN 20 ELEVES</b> (192.168.20.0/24). Le PC de chaque VLAN peut pinguer l\'autre via le routeur.</p>','goal'),
(('1','Crée les VLAN sur le switch'),blk('enable\nconfigure terminal\nvlan 10\n name ADMIN\nvlan 20\n name ELEVES')),
(('2','Assigne les ports'),blk('interface fa0/2\n switchport mode access\n switchport access vlan 10\ninterface fa0/3\n switchport mode access\n switchport access vlan 20\ninterface g0/1\n switchport mode trunk')),
(('3','Configure le routeur'),blk('interface g0/0\n no shutdown\ninterface g0/0.10\n encapsulation dot1Q 10\n ip address 192.168.10.1 255.255.255.0\ninterface g0/0.20\n encapsulation dot1Q 20\n ip address 192.168.20.1 255.255.255.0')),
(('4','Configure les PC'),'<ul><li>PC Admin : 192.168.10.10 / 24, passerelle <b>192.168.10.1</b></li><li>PC Élève : 192.168.20.10 / 24, passerelle <b>192.168.20.1</b></li></ul>'),
(('✓','Vérifie'),cmd('show vlan brief')+cmd('show ip interface brief')+'<p>Depuis le PC Admin :</p>'+cmd('ping 192.168.20.10'),'check')],
"Router-on-a-stick ou switch de niveau 3 : tu utilises quoi ?")

tp('nmap-qui-est-sur-mon-wifi','cyber',1,'20 min','Nmap : qui est sur mon Wi-Fi ?','Lister les appareils connectés à ton réseau, puis repérer les services ouverts sur ta box.',
'Découvrir tous les appareils connectés à ton propre réseau et sécuriser ton Wi-Fi.','Nmap (Windows, Mac ou Linux) sur ton réseau à toi',[
(('🎯','Objectif'),'<p>Voir chaque appareil connecté (IP, fabricant), repérer un intrus, puis verrouiller le Wi-Fi.</p><div class="warnbox">⚠️ Scanne uniquement <b>ton propre réseau</b>. Scanner le réseau de quelqu\'un d\'autre sans autorisation est illégal.</div>','goal'),
(('1','Trouve ton réseau'),'<p>Repère ton IP et ta passerelle (ex. 192.168.1.1 → réseau 192.168.1.0/24) :</p>'+cmd('ipconfig')),
(('2','Liste les appareils'),'<p>Scan de découverte, sans attaquer les appareils :</p>'+cmd('nmap -sn 192.168.1.0/24')),
(('3','Regarde ta box'),'<p>Quels services tournent sur ton routeur ?</p>'+cmd('nmap -sV 192.168.1.1')),
(('4','Sécurise'),'<ul><li>Un appareil inconnu ? Change le <b>mot de passe Wi-Fi</b>.</li><li>Passe en <b>WPA3</b> (ou WPA2-AES au minimum).</li><li>Désactive le <b>WPS</b> et change le mot de passe admin de la box.</li></ul>'),
(('✓','Vérifie'),'<p>Relance le scan : seuls tes appareils doivent apparaître.</p>'+cmd('nmap -sn 192.168.1.0/24'),'check')],
"Combien d'appareils tu as trouvés sur ton Wi-Fi ?")

tp('ssh-durci-ubuntu','linux',2,'30 min','SSH : sécurisé sur Ubuntu','Connexion par clé, mot de passe et root désactivés, et pare-feu UFW.',
'Rendre l\'accès SSH à ton serveur Ubuntu beaucoup plus difficile à attaquer.','1 serveur Ubuntu 22.04/24.04 + ton PC',[
(('🎯','Objectif'),'<p>Se connecter <b>uniquement avec une clé</b>, sans mot de passe ni compte root, derrière un pare-feu.</p>','goal'),
(('1','Crée ta clé (sur ton PC)'),cmd('ssh-keygen -t ed25519')),
(('2','Copie-la sur le serveur'),cmd('ssh-copy-id utilisateur@192.168.1.50')+'<div class="warnbox">⚠️ Teste la connexion par clé dans un <b>2e terminal</b> avant d\'aller plus loin, sinon tu risques de te bloquer dehors.</div>'),
(('3','Durcis la configuration'),cmd('sudo nano /etc/ssh/sshd_config')+'<p>Mets ces deux lignes :</p>'+blk('PasswordAuthentication no\nPermitRootLogin no')+'<p>Ubuntu peut réactiver les mots de passe dans un autre fichier, vérifie :</p>'+cmd('sudo grep -r PasswordAuthentication /etc/ssh/sshd_config.d/')),
(('4','Redémarre SSH et active le pare-feu'),cmd('sudo systemctl restart ssh')+cmd('sudo ufw allow OpenSSH')+cmd('sudo ufw enable')),
(('✓','Vérifie'),cmd('sudo sshd -T | grep -E "passwordauthentication|permitrootlogin"')+'<p>Les deux doivent afficher <b>no</b>.</p>','check')],
"Clé SSH ou mot de passe : tu utilisais quoi avant ?")

tp('script-diagnostic-pc','support',1,'15 min','Script PowerShell : diagnostic PC','Un script qui affiche uptime, RAM, disque, IP, Internet et DNS en une seule commande.',
'Gagner du temps au support : un seul script te dit tout de suite où est le problème.','1 PC Windows 10/11',[
(('🎯','Objectif'),'<p>Lancer <b>diag.ps1</b> et voir en 5 secondes : depuis quand le PC tourne, la RAM et le disque libres, l\'IP, Internet et le DNS.</p>','goal'),
(('1','Crée le fichier diag.ps1'),'<p>Copie ce script dans le Bloc-notes et enregistre-le sous <b>diag.ps1</b> :</p>'+blk('$os = Get-CimInstance Win32_OperatingSystem\n$up = (Get-Date) - $os.LastBootUpTime\n"PC        : $env:COMPUTERNAME"\n"Uptime    : $($up.Days) jours"\n"RAM libre : {0:N1} Go" -f ($os.FreePhysicalMemory / 1MB)\n"Disque C: : {0:N0} Go libres" -f ((Get-PSDrive C).Free / 1GB)\nGet-NetIPAddress -AddressFamily IPv4 |\n  Where-Object IPAddress -notlike "127.*" |\n  Select-Object InterfaceAlias, IPAddress\n"Internet  : " + (Test-Connection 8.8.8.8 -Count 1 -Quiet)\n"DNS       : " + [bool](Resolve-DnsName google.com -ErrorAction SilentlyContinue)')),
(('2','Autorise le script (juste cette fenêtre)'),'<p>Ouvre PowerShell dans le dossier du script :</p>'+cmd('Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass')),
(('3','Lance-le'),cmd('.\\diag.ps1')),
(('✓','Lis le résultat'),'<ul><li><b>Uptime</b> élevé → redémarre.</li><li><b>Disque</b> presque plein → nettoyage.</li><li><b>Internet True</b> mais <b>DNS False</b> → c\'est le DNS.</li></ul>','check')],
"Qu'est-ce que tu ajouterais à ce script ?")

# ================= INDEX =================
h=head('BACKBONE 0 · Area 0','','Les fiches et TP des vidéos BACKBONE 0 : support TI, Windows Server, Active Directory, réseau, Linux et cyber.')+INTRO+BG+bar('')
ncmd=0
import glob,re
for f in glob.glob('fiches/*.html')+glob.glob('tp/*.html'): ncmd+=len(re.findall('class="cmd',open(f).read()))
h+=f'''<main>
<section class="hud">
  <div class="hud-frame">
    <span class="cn tl"></span><span class="cn tr"></span><span class="cn bl"></span><span class="cn br"></span>
    <div class="ro tl">SYS · AREA_0<br>NODES <b>162</b><span class="hsm"> · LINK <b>10 Gb/s</b></span></div>
    <div class="ro tr"><span class="live">EN LIGNE</span><br><b id="clk">--:--:--</b></div>
    <div class="ro bl">LATENCE <b id="lat">14 ms</b><br>PAQUETS <b id="pkt">1 342 /s</b></div>
    <div class="ro br">SESSION <b id="up">00:00</b><br>BACKBONE_0 · v2.0</div>
    <div class="hud-txt">
      <span class="kicker rv"><i></i>BIENVENUE DANS AREA 0</span>
      <h1 class="rv" data-d="80"><span class="gl" data-t="Là où">Là où</span><br><span class="g">tout passe.</span></h1>
      <p class="lead rv" data-d="160">Les commandes de chaque vidéo et de vrais TP à refaire chez toi. Support TI, Windows Server, Active Directory, réseau, Linux et cyber.</p>
      <div class="cta rv" data-d="240"><a class="btn pri" href="#tp">Voir les TP ↓</a><a class="btn sec" href="#fiches">Les fiches</a></div>
    </div>
    <div id="core" aria-label="Noyau 3D d'Area 0 : fais-le tourner"></div>
    <div class="drag">⟲ FAIS TOURNER · TOUCHE LE NOYAU</div>
    <div class="core-tag">AREA_0 · CORE</div>
  </div>
</section>
<section class="ticker" aria-hidden="true"><div><p><span>ipconfig /flushdns</span><span>repadmin /replsummary</span><span>Install-ADDSForest -DomainName corp.local</span><span>nmap -sn 192.168.1.0/24</span><span>sfc /scannow</span><span>Restart-Service Spooler</span><span>encapsulation dot1Q 10</span><span>sudo ufw enable</span><span>gpresult /r</span><span>Get-DhcpServerv4Lease</span></p></div></section>
<section class="stats">
  <div class="stat rv"><b>{len(TPS)}</b><span>TP pratiques</span></div>
  <div class="stat rv" data-d="80"><b>{ncmd}</b><span>commandes à copier</span></div>
  <div class="stat rv" data-d="160"><b>0 $</b><span>100 % gratuit</span></div>
</section>
%%CATS%%<div class="sec-h" id="tp"><h2 class="rv">Les TP</h2><p class="rv" data-d="80">De vrais travaux pratiques, pas à pas, avec la vérification à la fin. Choisis ta catégorie.</p></div>
<div class="filters rv"><button class="on" data-cat="all">Tous</button>{''.join(f'<button data-cat="{k}">{v}</button>' for k,v in CATS)}</div>
<section class="tps">
'''
for i,(slug,cat,lvl,dur,title,short) in enumerate(TPS):
    href=('fiches/replication-ad.html' if slug.startswith('../') else f'tp/{slug}.html')
    h+=f'  <a class="tp rv" data-d="{(i%3)*70}" data-cat="{cat}" href="{href}"><div class="tp-img">{tp_art(slug)}</div><span class="tcat">{CN[cat].upper()}</span><h3>{title}</h3><p>{short}</p><div class="meta">{LV[lvl]}<span>⏱️ {dur}</span></div></a>\n'
h+='</section>\n%%CASE%%<div class="sec-h" id="fiches"><h2 class="rv">Les fiches</h2><p class="rv" data-d="80">Une fiche par vidéo, avec toutes les commandes. Garde-la, elle te servira au boulot.</p></div>\n<section class="cards">\n'
for i,(slug,ic,t,d,tags) in enumerate(FICHES):
    h+=f'  <a class="card rv" data-d="{i*90}" href="fiches/{slug}.html"><span class="n">FICHE 0{i+1}</span><span class="ic">{ic}</span><h3>{t}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in tags)}</div><span class="go">Ouvrir la fiche</span></a>\n'
h+='</section>\n</main>\n'+FOOT+END('')
CATS=[('ad','Windows Server & AD',ad(),'Domaine, OU, GPO, réplication'),('net','Réseau',net(),'DHCP, VLAN, routage'),('cyber','Cyber',cyber(),'Scanner et sécuriser ton réseau'),('linux','Linux',linux(),'SSH, clés, pare-feu UFW'),('support','Support TI',support(),'Scripts et dépannage au quotidien')]
cats_html='<div class="cats-h"><div><small>CATÉGORIES</small><h2 class="rv">Choisis ton terrain</h2><p class="rv" data-d="80">Chaque domaine de l\'IT a ses TP. Touche une carte pour voir les siens.</p></div><div class="arrows"><button class="prev" aria-label="Précédent">←</button><button class="next" aria-label="Suivant">→</button></div></div>\n<div class="rail">'+''.join(f'<button class="cat" data-cat="{k}">{art}<span class="lbl"><i>{sum(1 for t in TPS if t[1]==k)} TP</i><b>{n}</b><span>{d}</span></span></button>' for k,n,art,d in CATS)+'</div>\n'
case_html='''<div class="band-glow"></div>
<div class="case-h rv"><small>RÉSULTAT</small><h2>Ça parle de lui-même</h2><p>Une vidéo concrète, des techniciens qui la gardent.</p></div>
<section class="case rv"><div class="case-in">
  <div class="case-vis">'''+case()+'''<div class="who">BACKBONE 0<small>SUPPORT TI · TIKTOK</small></div></div>
  <div class="case-txt"><span class="pill">VIDÉO PHARE</span><span class="brand2">BACKBONE <span class="zero">0</span></span>
    <h3>Une vidéo.<br>6 pannes réglées.</h3>
    <p>« Les 6 pannes que tout technicien support reçoit chaque semaine » : PC lent, DHCP, DNS, compte bloqué, imprimante et Outlook, avec la solution de chacune en 2 minutes.</p>
    <div class="case-stat"><b>269</b><span>J'AIME SUR TIKTOK · ET DES DIZAINES DE NOUVEAUX ABONNÉS</span></div>
    <div class="notch"><a href="fiches/6-pannes.html">Voir la fiche <span>→</span></a></div>
  </div>
</div></section>
'''
os.makedirs('projets',exist_ok=True); proj_html=build_proj(head,BG,bar,FOOT,END)
game_html='''<div class="sec-h" id="jeu"><div><small>JEU · AZ-900</small><h2 class="rv">Révise en jouant</h2><p class="rv" data-d="80">Cloud Quest : ton jeu pour préparer la certification Azure Fundamentals.</p></div></div>
<a class="pj-home rv gm" href="jeux/cloud-quest/"><div class="pj-img"><img src="assets/jeux/cloud-quest.jpg" alt="Cloud Quest AZ-900, le jeu" loading="lazy"><span class="pj-live">● JOUABLE GRATUITEMENT</span></div>
<div class="pj-txt"><span class="pill">CLOUD QUEST</span><h3>Sauve le data center, apprends l\'AZ-900</h3><p>Le data center brûle, le boss panique et la facture explose. Choisis ton héros, réponds juste, bats les boss… et apprends le cloud Azure sans t\'ennuyer.</p>
<div class="pj-stats"><div><b>4</b><span>héros</span></div><div><b>AZ-900</b><span>certification</span></div><div><b>0 $</b><span>gratuit</span></div></div><span class="pj-go">Jouer <i>→</i></span></div></a>
'''
h=h.replace('%%CASE%%','%%CASE%%'+proj_html+game_html).replace('%%CATS%%',cats_html).replace('%%CASE%%',case_html)
open('index.html','w').write(h)
print('TP',len(TPS),'cmds',ncmd)
