# English versions of the Banque Nordia page (FR innerHTML -> EN innerHTML)
import html as _h
EN = {
'Fiches':'Guides','← Accueil':'← Home',
'<i></i>PROJET RÉSEAU · CISCO PACKET TRACER':'<i></i>NETWORK PROJECT · CISCO PACKET TRACER',
'Banque Nordia : <span class="g">4 agences, 2 villes, 1 réseau.</span>':'Nordia Bank: <span class="g">4 branches, 2 cities, 1 network.</span>',
"J'ai construit tout le réseau d'une banque fictive : le siège à <b>Montréal</b> et trois agences dans différents quartiers de <b>Toronto</b>. VLAN, Wi-Fi d'entreprise, téléphonie IP, objets connectés, et un tunnel GRE chiffré en IPsec entre les deux villes.":
"I built the entire network of a fictional bank: head office in <b>Montreal</b> and three branches in different <b>Toronto</b> neighbourhoods. VLANs, enterprise Wi-Fi, IP phones, IoT devices, and a GRE tunnel encrypted with IPsec between the two cities.",
'👤 Par Dave Lionel':'👤 By Dave Lionel','🧩 28 sous-réseaux':'🧩 28 subnets','📡 2 contrôleurs Wi-Fi':'📡 2 Wi-Fi controllers','⚙️ 27 protocoles':'⚙️ 27 protocols',
'⤢ Voir en grand':'⤢ View full size',
'© Dave Lionel · Tu partages ? Tague <b>@backbone_000</b>. La vraie topologie, dans Cisco Packet Tracer. En vert : Montréal. En cyan, jaune et orange : les trois agences de Toronto.':
'© Dave Lionel · Sharing it? Tag <b>@backbone_000</b>. The real topology, in Cisco Packet Tracer. Green: Montreal. Cyan, yellow and orange: the three Toronto branches.',
'Le défi':'The challenge',
"La Banque Nordia est née à Montréal. Elle ouvre trois agences à Toronto : <b>Midtown</b>, le <b>Financial District</b> et <b>The Beaches</b>. Le client veut que chaque employé, peu importe la ville, se connecte comme s'il était au siège. Mais un visiteur dans le hall ne doit jamais voir le réseau des finances : des <b>ACL</b> le bloquent dès l'entrée.":
"Nordia Bank was born in Montreal. It is opening three branches in Toronto: <b>Midtown</b>, the <b>Financial District</b> and <b>The Beaches</b>. The client wants every employee, whatever the city, to connect as if they were at head office. But a visitor in the lobby must never see the finance network: <b>ACLs</b> block them at the door.",
'Le même plan partout':'The same plan everywhere',
'Chaque agence reçoit les <b>7 mêmes VLAN</b> : admin, finance, Wi-Fi employés, Wi-Fi visiteurs, serveurs, voix et IoT. Seul le 3<sup>e</sup> octet change selon le site. Un technicien qui connaît une agence connaît les quatre.':
'Every branch gets the <b>same 7 VLANs</b>: admin, finance, staff Wi-Fi, guest Wi-Fi, servers, voice and IoT. Only the 3<sup>rd</sup> octet changes per site. A tech who knows one branch knows all four.',
'Montréal ↔ Toronto':'Montreal ↔ Toronto',
"Les deux villes passent par Internet, chez le même FAI. Pour que ça reste un réseau privé, un <b>tunnel GRE</b> (10.10.10.0/30), <b>chiffré avec IPsec</b>, relie le routeur de Montréal à celui du Financial District. GRE transporte le trafic entre les sites, IPsec le rend illisible pour n'importe qui sur Internet. Le Financial District relie ensuite Midtown et The Beaches par deux liens séries en /30.":
"Both cities go through the Internet, via the same ISP. To keep it a private network, a <b>GRE tunnel</b> (10.10.10.0/30), <b>encrypted with IPsec</b>, links the Montreal router to the Financial District one. GRE carries traffic between sites, IPsec makes it unreadable to anyone on the Internet. The Financial District then links Midtown and The Beaches over two /30 serial links.",
'Un bureau intelligent':'A smart office',
"Téléphones IP Cisco 7960 sur le VLAN voix, points d'accès <b>lightweight</b> pilotés par un <b>WLC</b> (chaque WLAN relié à son VLAN), et tout le bâtiment connecté sur son propre VLAN : caméras, portes, détecteurs de mouvement et de fumée, sirènes, climatiseurs, fenêtres, porte de garage.":
"Cisco 7960 IP phones on the voice VLAN, <b>lightweight</b> access points managed by a <b>WLC</b> (each WLAN mapped to its VLAN), and the whole building connected on its own VLAN: cameras, doors, motion and smoke detectors, sirens, air conditioners, windows, garage door.",
'LA CARTE':'THE MAP','Touche une agence':'Tap a branch',
'MONTRÉAL':'MONTREAL','FAI':'ISP','Routeur 2811':'Router 2811','Choisis un site sur la carte':'Pick a site on the map',
'Montréal · Siège social':'Montreal · Head office',
'Le siège et la salle des serveurs : DHCP, RADIUS et contrôleur Wi-Fi (WLC). Le poste IT surveille tout depuis ici.':'Head office and server room: DHCP, RADIUS and the Wi-Fi controller (WLC). The IT workstation monitors everything from here.',
"L'agence principale de Toronto. Elle relie les deux autres agences et garde le tunnel GRE chiffré IPsec vers Montréal. Elle a ses propres serveurs et un 2e WLC.":"Toronto's main branch. It links the two other branches and holds the IPsec-encrypted GRE tunnel to Montreal. It has its own servers and a 2nd WLC.",
'2 liens /30':'2 /30 links',
'Agence de quartier avec son propre serveur DHCP (DHCP_MI), téléphones IP, Wi-Fi employés et visiteurs séparés.':'Neighbourhood branch with its own DHCP server (DHCP_MI), IP phones, and separate staff and guest Wi-Fi.',
'La plus petite agence. Même plan de VLAN que les autres, avec son serveur DHCP_BA et ses capteurs IoT.':'The smallest branch. Same VLAN plan as the others, with its DHCP_BA server and IoT sensors.',
"PLAN D'ADRESSAGE":'ADDRESSING PLAN','7 VLAN × 4 sites':'7 VLANs × 4 sites','Glisse le tableau sur le côté sur ton téléphone.':'Swipe the table sideways on your phone.',
'Rôle':'Role','Montréal':'Montreal','WIFI_VISITEURS':'WIFI_GUESTS','SERVEURS':'SERVERS',
'PROTOCOLES':'PROTOCOLS','Ce qui fait tourner le réseau':'What makes the network run','Touche un protocole pour voir son rôle dans la banque.':'Tap a protocol to see its role in the bank.',
'Couche 2 · commutation':'Layer 2 · switching',
'Fast Ethernet vers les postes et Gigabit (Gig0/x) entre les switchs et les routeurs.':'Fast Ethernet to the workstations and Gigabit (Gig0/x) between switches and routers.',
'Les trunks entre switchs transportent les 7 VLAN sur un seul câble, avec une étiquette par trame.':'Trunks between switches carry all 7 VLANs on a single cable, with a tag on each frame.',
'Spanning Tree coupe les boucles créées par les liens redondants entre switchs.':'Spanning Tree breaks the loops created by redundant links between switches.',
'Les liens doublés et triplés entre switchs sont regroupés en un seul lien logique, plus rapide et sans coupure.':'The double and triple links between switches are bundled into one logical link, faster and with no downtime.',
"Les téléphones IP l'utilisent pour apprendre leur VLAN voix auprès du switch.":'IP phones use it to learn their voice VLAN from the switch.',
'Les switchs 3560-24PS alimentent les téléphones IP par le câble réseau.':'The 3560-24PS switches power the IP phones over the network cable.',
'Couche 3 · routage':'Layer 3 · routing','Routage inter-VLAN':'Inter-VLAN routing',
'Les switchs multicouches 3560 routent entre les VLAN avec leurs interfaces SVI.':'The 3560 multilayer switches route between VLANs with their SVI interfaces.',
'Des /24 pour chaque VLAN, des /30 pour les liens point à point entre routeurs.':'A /24 for each VLAN, /30s for the point-to-point links between routers.',
'Le tunnel 10.10.10.0/30 relie Montréal au Financial District à travers le FAI, comme un câble privé.':'The 10.10.10.0/30 tunnel links Montreal to the Financial District across the ISP, like a private cable.',
'Chiffre tout ce qui passe dans le tunnel GRE : sur Internet, personne ne peut lire les données de la banque.':"Encrypts everything inside the GRE tunnel: on the Internet, no one can read the bank's data.",
"Les deux routeurs négocient les clés de chiffrement et vérifient leur identité avant d'ouvrir le tunnel.":'Both routers negotiate the encryption keys and verify each other before opening the tunnel.',
"Des listes de contrôle d'accès sur les interfaces : le Wi-Fi visiteurs sort sur Internet mais ne touche jamais l'admin, la finance ni les serveurs.":'Access control lists on the interfaces: guest Wi-Fi reaches the Internet but never touches admin, finance or the servers.',
"Les adresses privées 192.168.x.x sortent sur Internet avec l'adresse publique du routeur.":"Private 192.168.x.x addresses go out to the Internet with the router's public address.",
'Route par défaut':'Default route','Tout ce qui ne va pas vers une agence part vers le FAI : 0.0.0.0/0.':"Anything that isn't for a branch goes to the ISP: 0.0.0.0/0.",
"Trouve l'adresse MAC qui correspond à une IP sur chaque réseau local.":'Finds the MAC address that matches an IP on each local network.',
"Le ping et le traceroute qui ont servi à tester chaque lien, d'un bout à l'autre du réseau.":'The ping and traceroute used to test every link, end to end.',
'WAN · liens séries':'WAN · serial links','Liens séries (HDLC / PPP)':'Serial links (HDLC / PPP)',
"Les liens Se0/0/x entre routeurs et vers le FAI. HDLC par défaut sur Cisco, PPP si on veut de l'authentification.":'The Se0/0/x links between routers and to the ISP. HDLC by default on Cisco, PPP when you want authentication.',
'DHCP + relais':'DHCP + relay',
'Chaque site a son serveur DHCP sur le VLAN 50. Les autres VLAN y arrivent grâce à ip helper-address.':'Each site has its DHCP server on VLAN 50. The other VLANs reach it through ip helper-address.',
'Traduit les noms des serveurs WEB-01 et WEB-02 en adresses IP.':'Resolves the WEB-01 and WEB-02 server names to IP addresses.',
'Les serveurs web chez le FAI (209.11.24.21 et .22), et la page de gestion des objets connectés.':'The web servers at the ISP (209.11.24.21 and .22), and the IoT management page.',
"Wi-Fi d'entreprise":'Enterprise Wi-Fi',
"Les points d'accès lightweight 3702i ne se configurent pas un par un comme des AP autonomes : ils trouvent le WLC et reçoivent automatiquement toute leur config.":"The 3702i lightweight access points aren't configured one by one like autonomous APs: they find the WLC and receive their whole config automatically.",
'WLAN sur le WLC':'WLANs on the WLC',
'Chaque SSID est créé sur le contrôleur et relié à son VLAN : WIFI_EMP au VLAN 30, WIFI_VISITEURS au VLAN 40.':'Each SSID is created on the controller and mapped to its VLAN: WIFI_EMP to VLAN 30, WIFI_VISITEURS to VLAN 40.',
'Deux réseaux séparés : WIFI_EMP pour le personnel, WIFI_VISITEURS pour le public.':'Two separate networks: WIFI_EMP for staff, WIFI_VISITEURS for the public.',
'RADIUS · WPA2-Entreprise':'RADIUS · WPA2-Enterprise',
'Les employés se connectent avec leur propre identifiant, vérifié par le serveur RADIUS.':'Employees sign in with their own credentials, checked by the RADIUS server.',
"Les téléphones Cisco 7960 s'enregistrent auprès du routeur (Call Manager Express) et reçoivent leur numéro.":'The Cisco 7960 phones register with the router (Call Manager Express) and get their extension.',
"Transporte la voix pendant l'appel, sur le VLAN 60.":'Carries the voice during the call, on VLAN 60.',
"IoT · serveur d'enregistrement":'IoT · registration server',
"Caméras, portes, détecteurs et sirènes s'enregistrent sur un serveur et se pilotent depuis le VLAN 70.":'Cameras, doors, detectors and sirens register with a server and are controlled from VLAN 70.',
"Ce que ce projet m'a appris":'What this project taught me',
"<b>Un plan d'adressage logique</b> fait gagner des heures de dépannage.":'<b>A logical addressing plan</b> saves hours of troubleshooting.',
"<b>Séparer les VLAN</b> et poser des <b>ACL</b>, c'est la première ligne de sécurité : les visiteurs ne voient jamais la finance.":'<b>Separating VLANs</b> and adding <b>ACLs</b> is the first line of security: guests never see finance.',
"Un <b>WLC avec des AP lightweight</b>, c'est une seule config pour toutes les bornes, au lieu de les régler une par une.":'A <b>WLC with lightweight APs</b> means one config for every access point, instead of setting them up one by one.',
"<b>GRE relie</b> deux sites à travers Internet comme s'ils étaient voisins, et <b>IPsec chiffre</b> tout ce qui passe dedans.":'<b>GRE links</b> two sites across the Internet as if they were neighbours, and <b>IPsec encrypts</b> everything inside.',
'Les <b>objets connectés</b> ont leur place, mais sur leur propre VLAN, loin des postes de travail.':'<b>IoT devices</b> belong on the network, but on their own VLAN, away from the workstations.',
'Toi, pour relier deux villes : GRE + IPsec, MPLS ou SD-WAN ?':'You: to link two cities, GRE + IPsec, MPLS or SD-WAN?',
'Réponds en commentaire sous la vidéo 👇':'Answer in the comments under the video 👇',
'110.23.45.0/30 vers le FAI':'110.23.45.0/30 to the ISP','110.23.45.4/30 vers le FAI':'110.23.45.4/30 to the ISP',
'192.168.100.0/30 vers Financial District':'192.168.100.0/30 to Financial District','192.168.101.0/30 vers Financial District':'192.168.101.0/30 to Financial District',
'192.168.210–250.0/24 + .68 et .78':'192.168.210–250.0/24 + .68 and .78',
'BACKBONE 0 · Area 0, là où tout passe. On décode la tech en 60 s.':'BACKBONE 0 · Area 0, where everything flows. We decode tech in 60 s.',
}
# dynamic map panel (site key -> name, description, lan, wan)
SITES_EN = {
 'mtl': dict(n='Montreal · Head office', wan='110.23.45.0/30 to the ISP'),
 'fd': dict(n='Toronto · Financial District', wan='110.23.45.4/30 to the ISP'),
 'mi': dict(n='Toronto · Midtown', wan='192.168.100.0/30 to Financial District'),
 'be': dict(n='Toronto · The Beaches', lan='192.168.210–250.0/24 + .68 and .78', wan='192.168.101.0/30 to Financial District'),
}
WAN_FR_EN = {'vers le FAI':'to the ISP','vers Financial District':'to Financial District'}

def tag(html):
    """Add data-en to every element whose inner HTML exactly matches a French key."""
    for fr, en in sorted(EN.items(), key=lambda kv: -len(kv[0])):
        needle = '>' + fr + '<'
        start = 0
        while True:
            i = html.find(needle, start)
            if i < 0: break
            j = html.rfind('<', 0, i)
            opening = html[j:i]
            if 'data-en=' not in opening and not opening.startswith('</'):
                attr = ' data-en="' + _h.escape(en, quote=True) + '"'
                html = html[:i] + attr + html[i:]
                i += len(attr)
            start = i + len(needle)
    for fr, en in WAN_FR_EN.items():
        pass
    return html
