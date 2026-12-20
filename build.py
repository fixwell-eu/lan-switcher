"""Bouwt de website in vijf talen uit één sjabloon.

    python3 build.py

Schrijft index.html + privacy.html (Engels, met doorsturen naar de taal van de bezoeker) en
nl/, fr/, de/, es/ met dezelfde twee pagina's. Teksten aanpassen: hieronder in TEXT.
Screenshots: img/profiles-<taal>-<light|dark>.png (gemaakt met tools/website_shots.py in de app-repo).
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = ["en", "nl", "fr", "de", "es"]
NAMES = {"en": "English", "nl": "Nederlands", "fr": "Français", "de": "Deutsch", "es": "Español"}
DL = "https://github.com/fixwell-eu/lan-switcher/releases/latest"
MAIL = "support@fixwell.eu"
SITE = "https://fixwell.eu/lan-switcher/"
# False = stempel "binnenkort" in plaats van de downloads (tot de Pro-versie echt betalend is)
DOWNLOADS = False

ICO = {
    "win": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
    "mac": '<path d="M12 20.94c1.5 0 2.75 1.06 4 1.06 3 0 6-8 6-12.22A4.91 4.91 0 0 0 17 5c-2.22 0-4 1.44-5 2-1-.56-2.78-2-5-2a4.9 4.9 0 0 0-5 4.78C2 14 5 22 8 22c1.25 0 2.5-1.06 4-1.06Z"/><path d="M10 2c1 .5 2 2 2 5"/>',
    "linux": '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>',
    "profiles": '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
    "auto": '<path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 16h5v5"/>',
    "tools": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "scan": '<path d="M19.07 4.93A10 10 0 0 0 6.99 3.34"/><path d="M4 6h.01"/><path d="M2.29 9.62A10 10 0 1 0 21.31 8.35"/><path d="M16.24 7.76A6 6 0 1 0 8.23 16.67"/><path d="M12 18h.01"/><path d="M17.99 11.66A6 6 0 0 1 15.77 16.67"/><circle cx="12" cy="12" r="2"/><path d="m13.41 10.59 5.66-5.66"/>',
    "menubar": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="M15 13l-3 3-3-3"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
}


def ico(name: str) -> str:
    return (f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICO[name]}</svg>')


TEXT = {
    "en": dict(
        title="LAN Switcher – switch network profiles in one click",
        desc="LAN Switcher switches network settings in one click (static IP or DHCP, DNS), picks the right profile automatically and scans your network. For Windows, Mac and Linux.",
        tagline="Switch network profiles in one click.",
        intro="DHCP at home, a static IP address at the office, a separate subnet at a customer's to set up a printer or router: LAN Switcher saves every situation as a profile, and you switch in one click, or let the app choose.",
        alt="The profiles screen of LAN Switcher",
        cards=[
            ("profiles", "Profiles", [
                "One profile changes several network adapters at once: per adapter automatic (DHCP) or a static IP address, mask and gateway",
                "Flexible rules: “any USB network adapter”, or one of several adapters (e.g. USB1 / USB2 / USB8)",
                "Profiles in groups, and scenarios: a combination of profiles you activate together",
                "DNS automatic or your own choice, with several servers",
                "Save sets of profiles in the app (per customer or location), and import or export them to a file",
                "Light and dark theme; in English, Dutch, French, German and Spanish",
            ]),
            ("menubar", "Menu bar and system tray", [
                "One click on the icon shows the current IP address, subnet and gateway of each connected adapter",
                "Activate a profile or load a set straight from there",
            ]),
            ("auto", "Choose automatically", [
                "Picks the right profile based on the gateway, the Wi-Fi network or a device that responds",
                "Combine conditions: the profile only becomes active if everything matches",
                'For scripts and shortcuts: <code>--profile "Office"</code>',
            ]),
            ("tools", "Network tools", [
                "Ping, traceroute, DNS lookup, port check and Wake-on-LAN in their own window",
                "A simple terminal for quick commands",
            ]),
            ("scan", "Network scanner", [
                "See which devices are on your network, with IP address, MAC address and name",
                "Fast via ping, or via ARP to also find devices that block ping",
                "Name, manufacturer, type and open ports per device; search and save as CSV",
            ]),
        ],
        soon="Coming soon",
        soon_txt="LAN Switcher is still in development. Downloads and the Pro version will be available here soon.",
        dl_h="Download",
        dl=["(LAN-Switcher.exe, Windows 10 or newer)", "(dmg: drag the app to Applications, Apple silicon)", "(tar.gz)"],
        dl_more='All versions, what\'s new and the checksums are on <a href="{dl}">GitHub</a>. After that, LAN Switcher keeps itself up to date: the app reports a new version and installs it in one click.',
        priv_h="Privacy",
        priv='LAN Switcher only connects to the internet to check for updates, and you can turn that off. Your profiles stay on your own computer and the scanner only looks at your local network. Read the full <a href="{p}">privacy policy</a>.',
        contact_h="Contact",
        contact='Questions or problems? Mail <a href="mailto:{m}">{m}</a>.',
        priv_link="Privacy policy",
        lang_label="Language",
        # privacybeleid
        p_title="Privacy policy",
        p_updated="Last updated: 20 December 2026",
        p_intro="This privacy policy applies to the desktop app <b>LAN Switcher</b> (Windows, Mac, Linux), published by Jelle Coremans (trading as Fixwell), Aannemersstraat 166, 9040 Ghent, Belgium (company/VAT number: BE0636677514). In short: <b>LAN Switcher sends nothing to us. The app only connects to the internet to check for updates, and you can turn that off.</b>",
        p_data_h="What data does the app use?",
        p_data=[
            "<b>Your profiles and settings</b> (names, IP addresses, DNS servers, conditions for choosing automatically) are stored only on your own computer.",
            "<b>Current network state</b>: to choose the right profile automatically, the app reads the gateway and the name of your Wi-Fi network. These are not sent anywhere.",
            "<b>Network scanner</b>: when you start a scan yourself, the app sends ping or ARP requests to addresses in the range you choose, and looks up the names of devices it finds at your network's DNS server. The results stay on your computer, unless you save them as CSV yourself.",
            "<b>Export and import</b>: when you export profiles, you choose where that file goes.",
            "<b>Updates</b>: once a day the app asks GitHub (github.com, owned by Microsoft) which version is the latest. Only your IP address and the app's version number are sent, as with any visit to a website; no profiles or network data. If there is a new version, it is only downloaded when you choose to. Turn this off via <i>{settings} → {autoupd}</i>.",
            "<b>LAN Switcher Pro</b>: when you enter a license key, the app sends only that key and the name of your computer to Polar (polar.sh), the shop that sells LAN Switcher Pro and handles the payment. After that the app checks the key with Polar about once a week. No profiles or network data are sent. When you buy Pro, Polar processes your payment details under its own privacy policy.",
        ],
        p_not_h="What the app does <i>not</i> do",
        p_not=[
            "No account, no analytics, no ads, no crash reports to us.",
            "No internet connections other than the update check, the public address (WAN) and the check of a Pro license key, and nothing is installed without you clicking it.",
        ],
        p_rights_h="Permissions",
        p_rights="To change network settings, the app asks your operating system for administrator rights. These are only used to apply the network settings of the chosen profile.",
        p_contact="Questions about privacy? Mail <a href=\"mailto:{m}\">{m}</a>.",
        settings="Settings", autoupd="Check for updates automatically",
    ),
    "nl": dict(
        title="LAN Switcher – netwerkprofielen wisselen met één klik",
        desc="LAN Switcher wisselt met één klik tussen netwerkinstellingen (vast IP of DHCP, DNS), kiest automatisch het juiste profiel en scant je netwerk. Voor Windows, Mac en Linux.",
        tagline="Netwerkprofielen wisselen met één klik.",
        intro="Thuis DHCP, op kantoor een vast IP-adres, bij een klant een apart subnet om een printer of router in te stellen: met LAN Switcher bewaar je elke situatie als profiel en schakel je in één klik, of laat je de app zelf kiezen.",
        alt="Het profielenscherm van LAN Switcher",
        cards=[
            ("profiles", "Profielen", [
                "Eén profiel wisselt meerdere netwerkkaarten tegelijk: per kaart automatisch (DHCP) of een vast IP-adres, masker en gateway",
                "Soepele regels: „elke USB-netwerkkaart”, of een van meerdere kaarten (bv. USB1 / USB2 / USB8)",
                "Profielen in groepen, en scenario's: een combinatie van profielen die je samen activeert",
                "DNS automatisch of zelf gekozen, met meerdere servers",
                "Sets van profielen bewaren in de app (per klant of locatie), en importeren of exporteren naar een bestand",
                "Licht en donker thema; in het Nederlands, Engels, Frans, Duits en Spaans",
            ]),
            ("menubar", "Menubalk en systeemvak", [
                "Eén klik op het icoon toont het huidige IP-adres, subnet en de gateway van elke verbonden kaart",
                "Activeer van daaruit meteen een profiel of laad een set",
            ]),
            ("auto", "Automatisch kiezen", [
                "Kiest zelf het juiste profiel op basis van de gateway, het wifi-netwerk of een toestel dat antwoordt",
                "Combineer voorwaarden: alleen als alles klopt, wordt het profiel actief",
                'Voor scripts en snelkoppelingen: <code>--profile "Kantoor"</code>',
            ]),
            ("tools", "Netwerktools", [
                "Ping, traceroute, DNS opzoeken, poortcheck en Wake-on-LAN in een eigen venster",
                "Een eenvoudige terminal voor snelle opdrachten",
            ]),
            ("scan", "Netwerkscanner", [
                "Zie welke toestellen er op je netwerk zitten, met IP-adres, MAC-adres en naam",
                "Snel via ping, of via ARP om ook toestellen te vinden die ping blokkeren",
                "Naam, fabrikant, type en open poorten per toestel; zoeken en bewaren als CSV",
            ]),
        ],
        soon="Binnenkort",
        soon_txt="LAN Switcher is nog in ontwikkeling. Downloads en de Pro-versie komen hier binnenkort.",
        dl_h="Downloaden",
        dl=["(LAN-Switcher.exe, Windows 10 of nieuwer)", "(dmg: sleep de app naar Programma's, Apple-chip)", "(tar.gz)"],
        dl_more='Alle versies, wat er nieuw is en de controlesommen staan op <a href="{dl}">GitHub</a>. Daarna houdt LAN Switcher zichzelf bij: de app meldt een nieuwe versie en installeert ze met één klik.',
        priv_h="Privacy",
        priv='LAN Switcher maakt alleen verbinding met internet om te kijken of er een update is, en dat kun je uitzetten. Je profielen blijven op je eigen computer en de scanner kijkt alleen naar je lokale netwerk. Lees het volledige <a href="{p}">privacybeleid</a>.',
        contact_h="Contact",
        contact='Vragen of problemen? Mail naar <a href="mailto:{m}">{m}</a>.',
        priv_link="Privacybeleid",
        lang_label="Taal",
        p_title="Privacybeleid",
        p_updated="Laatst bijgewerkt: 20 december 2026",
        p_intro="Dit privacybeleid geldt voor de desktop-app <b>LAN Switcher</b> (Windows, Mac, Linux), uitgegeven door Jelle Coremans (handelsnaam Fixwell), Aannemersstraat 166, 9040 Gent, België (KBO/btw: BE0636677514). Kort samengevat: <b>LAN Switcher stuurt niets naar ons. De app maakt alleen verbinding met internet om te kijken of er een update is, en dat kun je uitzetten.</b>",
        p_data_h="Welke gegevens gebruikt de app?",
        p_data=[
            "<b>Je profielen en instellingen</b> (namen, IP-adressen, DNS-servers, voorwaarden voor automatisch kiezen) worden alleen op je eigen computer bewaard.",
            "<b>Huidige netwerktoestand</b>: om automatisch het juiste profiel te kiezen, leest de app de gateway en de naam van je wifi-netwerk. Die worden niet doorgestuurd.",
            "<b>Netwerkscanner</b>: als je zelf een scan start, stuurt de app ping- of ARP-verzoeken naar adressen in het bereik dat je kiest, en vraagt ze de namen van gevonden toestellen op bij de DNS-server van je netwerk. De resultaten blijven op je computer, tenzij je ze zelf als CSV bewaart.",
            "<b>Exporteren en importeren</b>: als je profielen exporteert, kies je zelf waar dat bestand terechtkomt.",
            "<b>Updates</b>: één keer per dag vraagt de app aan GitHub (github.com, van Microsoft) welke versie de nieuwste is. Daarbij gaan alleen je IP-adres en het versienummer van de app mee, zoals bij elk bezoek aan een website; er gaan geen profielen of netwerkgegevens mee. Is er een nieuwe versie, dan wordt die pas gedownload als je daarvoor kiest. Je zet dit uit via <i>{settings} → {autoupd}</i>.",
            "<b>LAN Switcher Pro</b>: als je een licentiesleutel invult, stuurt de app enkel die sleutel en de naam van je computer naar Polar (polar.sh), de winkel die LAN Switcher Pro verkoopt en de betaling regelt. Daarna controleert de app de sleutel ongeveer één keer per week bij Polar. Er gaan geen profielen of netwerkgegevens mee. Koop je Pro, dan verwerkt Polar je betaalgegevens volgens zijn eigen privacybeleid.",
        ],
        p_not_h="Wat de app <i>niet</i> doet",
        p_not=[
            "Geen account, geen analytics, geen advertenties, geen crashrapporten naar ons.",
            "Geen andere internetverbindingen dan de update-controle, het publieke adres (WAN) en de controle van een Pro-licentiesleutel, en niets wordt geïnstalleerd zonder dat je erop klikt.",
        ],
        p_rights_h="Rechten",
        p_rights="Om netwerkinstellingen te wijzigen vraagt de app beheerdersrechten van je besturingssysteem. Die worden alleen gebruikt om de netwerkinstellingen van het gekozen profiel toe te passen.",
        p_contact="Vragen over privacy? Mail naar <a href=\"mailto:{m}\">{m}</a>.",
        settings="Instellingen", autoupd="Automatisch op updates controleren",
    ),
    "fr": dict(
        title="LAN Switcher – changer de profil réseau en un clic",
        desc="LAN Switcher change les réglages réseau en un clic (IP fixe ou DHCP, DNS), choisit automatiquement le bon profil et analyse votre réseau. Pour Windows, Mac et Linux.",
        tagline="Changer de profil réseau en un clic.",
        intro="DHCP à la maison, une adresse IP fixe au bureau, un sous-réseau séparé chez un client pour configurer une imprimante ou un routeur : LAN Switcher enregistre chaque situation comme profil, et vous changez en un clic, ou vous laissez l'app choisir.",
        alt="L'écran des profils de LAN Switcher",
        cards=[
            ("profiles", "Profils", [
                "Un profil modifie plusieurs cartes réseau à la fois : par carte, automatique (DHCP) ou une adresse IP fixe, un masque et une passerelle",
                "Règles souples : « n'importe quelle carte réseau USB », ou une carte parmi plusieurs (p. ex. USB1 / USB2 / USB8)",
                "Profils en groupes, et scénarios : une combinaison de profils que vous activez ensemble",
                "DNS automatique ou choisi, avec plusieurs serveurs",
                "Enregistrez des jeux de profils dans l'app (par client ou par site), et importez-les ou exportez-les vers un fichier",
                "Thème clair et sombre ; en français, anglais, néerlandais, allemand et espagnol",
            ]),
            ("menubar", "Barre des menus et zone de notification", [
                "Un clic sur l'icône affiche l'adresse IP, le sous-réseau et la passerelle de chaque carte connectée",
                "Activez directement un profil ou chargez un jeu de profils",
            ]),
            ("auto", "Choix automatique", [
                "Choisit le bon profil selon la passerelle, le réseau Wi-Fi ou un appareil qui répond",
                "Combinez des conditions : le profil n'est activé que si tout correspond",
                'Pour les scripts et raccourcis : <code>--profile "Bureau"</code>',
            ]),
            ("tools", "Outils réseau", [
                "Ping, traceroute, recherche DNS, test de port et Wake-on-LAN dans une fenêtre dédiée",
                "Un terminal simple pour des commandes rapides",
            ]),
            ("scan", "Scanner réseau", [
                "Voyez quels appareils sont sur votre réseau, avec adresse IP, adresse MAC et nom",
                "Rapide par ping, ou par ARP pour trouver aussi les appareils qui bloquent le ping",
                "Nom, fabricant, type et ports ouverts par appareil ; recherche et export CSV",
            ]),
        ],
        soon="Bientôt disponible",
        soon_txt="LAN Switcher est encore en développement. Les téléchargements et la version Pro arriveront bientôt ici.",
        dl_h="Télécharger",
        dl=["(LAN-Switcher.exe, Windows 10 ou plus récent)", "(dmg : glissez l'app dans Applications, puce Apple)", "(tar.gz)"],
        dl_more='Toutes les versions, les nouveautés et les sommes de contrôle sont sur <a href="{dl}">GitHub</a>. Ensuite, LAN Switcher se met à jour tout seul : l\'app signale une nouvelle version et l\'installe en un clic.',
        priv_h="Confidentialité",
        priv='LAN Switcher ne se connecte à Internet que pour vérifier les mises à jour, et vous pouvez le désactiver. Vos profils restent sur votre ordinateur et le scanner n\'examine que votre réseau local. Lisez la <a href="{p}">politique de confidentialité</a> complète.',
        contact_h="Contact",
        contact='Des questions ou des problèmes ? Écrivez à <a href="mailto:{m}">{m}</a>.',
        priv_link="Politique de confidentialité",
        lang_label="Langue",
        p_title="Politique de confidentialité",
        p_updated="Dernière mise à jour : 20 décembre 2026",
        p_intro="Cette politique de confidentialité s'applique à l'application de bureau <b>LAN Switcher</b> (Windows, Mac, Linux), éditée par Jelle Coremans (nom commercial Fixwell), Aannemersstraat 166, 9040 Gand, Belgique (BCE/TVA : BE0636677514). En bref : <b>LAN Switcher ne nous envoie rien. L'app ne se connecte à Internet que pour vérifier les mises à jour, et vous pouvez le désactiver.</b>",
        p_data_h="Quelles données l'app utilise-t-elle ?",
        p_data=[
            "<b>Vos profils et réglages</b> (noms, adresses IP, serveurs DNS, conditions du choix automatique) sont enregistrés uniquement sur votre ordinateur.",
            "<b>État actuel du réseau</b> : pour choisir automatiquement le bon profil, l'app lit la passerelle et le nom de votre réseau Wi-Fi. Ces données ne sont transmises nulle part.",
            "<b>Scanner réseau</b> : quand vous lancez vous-même une analyse, l'app envoie des requêtes ping ou ARP aux adresses de la plage choisie et demande le nom des appareils trouvés au serveur DNS de votre réseau. Les résultats restent sur votre ordinateur, sauf si vous les enregistrez vous-même en CSV.",
            "<b>Export et import</b> : quand vous exportez des profils, vous choisissez où ce fichier est enregistré.",
            "<b>Mises à jour</b> : une fois par jour, l'app demande à GitHub (github.com, propriété de Microsoft) quelle est la dernière version. Seuls votre adresse IP et le numéro de version de l'app sont transmis, comme lors de toute visite d'un site web ; aucun profil ni donnée réseau. S'il existe une nouvelle version, elle n'est téléchargée que si vous le choisissez. Désactivez cela via <i>{settings} → {autoupd}</i>.",
            "<b>LAN Switcher Pro</b> : quand vous saisissez une clé de licence, l'app n'envoie que cette clé et le nom de votre ordinateur à Polar (polar.sh), la boutique qui vend LAN Switcher Pro et gère le paiement. Ensuite, l'app vérifie la clé auprès de Polar environ une fois par semaine. Aucun profil ni aucune donnée réseau n'est envoyé. Si vous achetez Pro, Polar traite vos données de paiement selon sa propre politique de confidentialité.",
        ],
        p_not_h="Ce que l'app ne fait <i>pas</i>",
        p_not=[
            "Pas de compte, pas d'analytics, pas de publicité, pas de rapports de plantage envoyés.",
            "Aucune connexion Internet en dehors de la vérification des mises à jour, de l'adresse publique (WAN) et de la vérification d'une clé de licence Pro, et rien n'est installé sans votre clic.",
        ],
        p_rights_h="Droits",
        p_rights="Pour modifier les réglages réseau, l'app demande les droits d'administrateur à votre système d'exploitation. Ils servent uniquement à appliquer les réglages réseau du profil choisi.",
        p_contact="Des questions sur la confidentialité ? Écrivez à <a href=\"mailto:{m}\">{m}</a>.",
        settings="Réglages", autoupd="Rechercher les mises à jour automatiquement",
    ),
    "de": dict(
        title="LAN Switcher – Netzwerkprofile mit einem Klick wechseln",
        desc="LAN Switcher wechselt Netzwerkeinstellungen mit einem Klick (feste IP oder DHCP, DNS), wählt automatisch das passende Profil und scannt Ihr Netzwerk. Für Windows, Mac und Linux.",
        tagline="Netzwerkprofile mit einem Klick wechseln.",
        intro="Zu Hause DHCP, im Büro eine feste IP-Adresse, beim Kunden ein eigenes Subnetz, um einen Drucker oder Router einzurichten: LAN Switcher speichert jede Situation als Profil, und Sie wechseln mit einem Klick, oder lassen die App selbst wählen.",
        alt="Die Profilansicht von LAN Switcher",
        cards=[
            ("profiles", "Profile", [
                "Ein Profil ändert mehrere Netzwerkadapter gleichzeitig: pro Adapter automatisch (DHCP) oder feste IP-Adresse, Maske und Gateway",
                "Flexible Regeln: „jeder USB-Netzwerkadapter“, oder einer von mehreren Adaptern (z. B. USB1 / USB2 / USB8)",
                "Profile in Gruppen, und Szenarien: eine Kombination von Profilen, die Sie zusammen aktivieren",
                "DNS automatisch oder selbst gewählt, mit mehreren Servern",
                "Profil-Sets in der App speichern (pro Kunde oder Standort) und in eine Datei importieren oder exportieren",
                "Helles und dunkles Design; auf Deutsch, Englisch, Niederländisch, Französisch und Spanisch",
            ]),
            ("menubar", "Menüleiste und Infobereich", [
                "Ein Klick auf das Symbol zeigt IP-Adresse, Subnetz und Gateway jedes verbundenen Adapters",
                "Direkt von dort ein Profil aktivieren oder ein Set laden",
            ]),
            ("auto", "Automatisch wählen", [
                "Wählt das passende Profil anhand des Gateways, des WLANs oder eines Geräts, das antwortet",
                "Bedingungen kombinieren: Das Profil wird nur aktiv, wenn alles passt",
                'Für Skripte und Verknüpfungen: <code>--profile "Büro"</code>',
            ]),
            ("tools", "Netzwerk-Tools", [
                "Ping, Traceroute, DNS-Abfrage, Portprüfung und Wake-on-LAN in einem eigenen Fenster",
                "Ein einfaches Terminal für schnelle Befehle",
            ]),
            ("scan", "Netzwerkscanner", [
                "Sehen Sie, welche Geräte in Ihrem Netzwerk sind, mit IP-Adresse, MAC-Adresse und Name",
                "Schnell per Ping, oder per ARP, um auch Geräte zu finden, die Ping blockieren",
                "Name, Hersteller, Typ und offene Ports pro Gerät; suchen und als CSV speichern",
            ]),
        ],
        soon="Demnächst",
        soon_txt="LAN Switcher ist noch in Entwicklung. Downloads und die Pro-Version gibt es hier bald.",
        dl_h="Herunterladen",
        dl=["(LAN-Switcher.exe, Windows 10 oder neuer)", "(DMG: App in den Ordner „Programme“ ziehen, Apple-Chip)", "(tar.gz)"],
        dl_more='Alle Versionen, die Neuerungen und die Prüfsummen finden Sie auf <a href="{dl}">GitHub</a>. Danach hält sich LAN Switcher selbst aktuell: Die App meldet eine neue Version und installiert sie mit einem Klick.',
        priv_h="Datenschutz",
        priv='LAN Switcher verbindet sich nur mit dem Internet, um nach Updates zu suchen, und das können Sie abschalten. Ihre Profile bleiben auf Ihrem Computer, und der Scanner betrachtet nur Ihr lokales Netzwerk. Lesen Sie die vollständige <a href="{p}">Datenschutzerklärung</a>.',
        contact_h="Kontakt",
        contact='Fragen oder Probleme? Schreiben Sie an <a href="mailto:{m}">{m}</a>.',
        priv_link="Datenschutzerklärung",
        lang_label="Sprache",
        p_title="Datenschutzerklärung",
        p_updated="Zuletzt aktualisiert: 20. Dezember 2026",
        p_intro="Diese Datenschutzerklärung gilt für die Desktop-App <b>LAN Switcher</b> (Windows, Mac, Linux), herausgegeben von Jelle Coremans (Handelsname Fixwell), Aannemersstraat 166, 9040 Gent, Belgien (Unternehmens-/USt-Nr.: BE0636677514). Kurz gesagt: <b>LAN Switcher sendet uns nichts. Die App verbindet sich nur mit dem Internet, um nach Updates zu suchen, und das können Sie abschalten.</b>",
        p_data_h="Welche Daten verwendet die App?",
        p_data=[
            "<b>Ihre Profile und Einstellungen</b> (Namen, IP-Adressen, DNS-Server, Bedingungen für die automatische Wahl) werden nur auf Ihrem eigenen Computer gespeichert.",
            "<b>Aktueller Netzwerkstatus</b>: Um automatisch das passende Profil zu wählen, liest die App das Gateway und den Namen Ihres WLANs. Diese Daten werden nicht weitergegeben.",
            "<b>Netzwerkscanner</b>: Wenn Sie selbst einen Scan starten, sendet die App Ping- oder ARP-Anfragen an Adressen im gewählten Bereich und fragt die Namen gefundener Geräte beim DNS-Server Ihres Netzwerks ab. Die Ergebnisse bleiben auf Ihrem Computer, es sei denn, Sie speichern sie selbst als CSV.",
            "<b>Export und Import</b>: Wenn Sie Profile exportieren, bestimmen Sie selbst, wo die Datei gespeichert wird.",
            "<b>Updates</b>: Einmal täglich fragt die App bei GitHub (github.com, im Besitz von Microsoft) nach der neuesten Version. Dabei werden nur Ihre IP-Adresse und die Versionsnummer der App übertragen, wie bei jedem Website-Besuch; keine Profile oder Netzwerkdaten. Gibt es eine neue Version, wird sie erst heruntergeladen, wenn Sie das wählen. Abschalten unter <i>{settings} → {autoupd}</i>.",
            "<b>LAN Switcher Pro</b>: Wenn Sie einen Lizenzschlüssel eingeben, sendet die App nur diesen Schlüssel und den Namen Ihres Computers an Polar (polar.sh), den Shop, der LAN Switcher Pro verkauft und die Zahlung abwickelt. Danach prüft die App den Schlüssel etwa einmal pro Woche bei Polar. Es werden keine Profile oder Netzwerkdaten gesendet. Wenn Sie Pro kaufen, verarbeitet Polar Ihre Zahlungsdaten nach seiner eigenen Datenschutzerklärung.",
        ],
        p_not_h="Was die App <i>nicht</i> tut",
        p_not=[
            "Kein Konto, keine Analyse, keine Werbung, keine Absturzberichte an uns.",
            "Keine anderen Internetverbindungen als die Update-Prüfung, die öffentliche Adresse (WAN) und die Prüfung eines Pro-Lizenzschlüssels, und nichts wird ohne Ihren Klick installiert.",
        ],
        p_rights_h="Berechtigungen",
        p_rights="Um Netzwerkeinstellungen zu ändern, fragt die App Ihr Betriebssystem nach Administratorrechten. Diese werden nur verwendet, um die Netzwerkeinstellungen des gewählten Profils anzuwenden.",
        p_contact="Fragen zum Datenschutz? Schreiben Sie an <a href=\"mailto:{m}\">{m}</a>.",
        settings="Einstellungen", autoupd="Automatisch nach Updates suchen",
    ),
    "es": dict(
        title="LAN Switcher – cambia de perfil de red con un clic",
        desc="LAN Switcher cambia la configuración de red con un clic (IP fija o DHCP, DNS), elige automáticamente el perfil correcto y escanea tu red. Para Windows, Mac y Linux.",
        tagline="Cambia de perfil de red con un clic.",
        intro="DHCP en casa, una dirección IP fija en la oficina, una subred aparte en casa de un cliente para configurar una impresora o un router: LAN Switcher guarda cada situación como perfil, y cambias con un clic, o dejas que la app elija.",
        alt="La pantalla de perfiles de LAN Switcher",
        cards=[
            ("profiles", "Perfiles", [
                "Un perfil cambia varios adaptadores de red a la vez: por adaptador, automático (DHCP) o una dirección IP fija, máscara y puerta de enlace",
                "Reglas flexibles: «cualquier adaptador de red USB», o uno de varios adaptadores (p. ej. USB1 / USB2 / USB8)",
                "Perfiles en grupos, y escenarios: una combinación de perfiles que activas a la vez",
                "DNS automático o elegido por ti, con varios servidores",
                "Guarda conjuntos de perfiles en la app (por cliente o ubicación), e impórtalos o expórtalos a un archivo",
                "Tema claro y oscuro; en español, inglés, neerlandés, francés y alemán",
            ]),
            ("menubar", "Barra de menús y bandeja del sistema", [
                "Un clic en el icono muestra la dirección IP, la subred y la puerta de enlace de cada adaptador conectado",
                "Activa un perfil o carga un conjunto directamente desde ahí",
            ]),
            ("auto", "Elegir automáticamente", [
                "Elige el perfil correcto según la puerta de enlace, la red Wi-Fi o un dispositivo que responde",
                "Combina condiciones: el perfil solo se activa si todo coincide",
                'Para scripts y accesos directos: <code>--profile "Oficina"</code>',
            ]),
            ("tools", "Herramientas de red", [
                "Ping, traceroute, consulta DNS, comprobación de puertos y Wake-on-LAN en su propia ventana",
                "Un terminal sencillo para comandos rápidos",
            ]),
            ("scan", "Escáner de red", [
                "Ve qué dispositivos hay en tu red, con dirección IP, dirección MAC y nombre",
                "Rápido por ping, o por ARP para encontrar también dispositivos que bloquean el ping",
                "Nombre, fabricante, tipo y puertos abiertos por dispositivo; busca y guarda como CSV",
            ]),
        ],
        soon="Próximamente",
        soon_txt="LAN Switcher todavía está en desarrollo. Las descargas y la versión Pro llegarán pronto aquí.",
        dl_h="Descargar",
        dl=["(LAN-Switcher.exe, Windows 10 o posterior)", "(dmg: arrastra la app a Aplicaciones, chip de Apple)", "(tar.gz)"],
        dl_more='Todas las versiones, las novedades y las sumas de comprobación están en <a href="{dl}">GitHub</a>. Después, LAN Switcher se mantiene al día solo: la app avisa de una nueva versión y la instala con un clic.',
        priv_h="Privacidad",
        priv='LAN Switcher solo se conecta a internet para buscar actualizaciones, y puedes desactivarlo. Tus perfiles se quedan en tu ordenador y el escáner solo mira tu red local. Lee la <a href="{p}">política de privacidad</a> completa.',
        contact_h="Contacto",
        contact='¿Preguntas o problemas? Escribe a <a href="mailto:{m}">{m}</a>.',
        priv_link="Política de privacidad",
        lang_label="Idioma",
        p_title="Política de privacidad",
        p_updated="Última actualización: 20 de diciembre de 2026",
        p_intro="Esta política de privacidad se aplica a la app de escritorio <b>LAN Switcher</b> (Windows, Mac, Linux), publicada por Jelle Coremans (nombre comercial Fixwell), Aannemersstraat 166, 9040 Gante, Bélgica (n.º de empresa/IVA: BE0636677514). En resumen: <b>LAN Switcher no nos envía nada. La app solo se conecta a internet para buscar actualizaciones, y puedes desactivarlo.</b>",
        p_data_h="¿Qué datos usa la app?",
        p_data=[
            "<b>Tus perfiles y ajustes</b> (nombres, direcciones IP, servidores DNS, condiciones para elegir automáticamente) se guardan solo en tu propio ordenador.",
            "<b>Estado actual de la red</b>: para elegir automáticamente el perfil correcto, la app lee la puerta de enlace y el nombre de tu red Wi-Fi. Estos datos no se envían a ninguna parte.",
            "<b>Escáner de red</b>: cuando inicias un escaneo, la app envía solicitudes ping o ARP a las direcciones del rango que elijas y consulta los nombres de los dispositivos encontrados al servidor DNS de tu red. Los resultados se quedan en tu ordenador, salvo que tú los guardes como CSV.",
            "<b>Exportar e importar</b>: cuando exportas perfiles, tú eliges dónde se guarda el archivo.",
            "<b>Actualizaciones</b>: una vez al día la app pregunta a GitHub (github.com, propiedad de Microsoft) cuál es la última versión. Solo se envían tu dirección IP y el número de versión de la app, como en cualquier visita a un sitio web; ningún perfil ni dato de red. Si hay una versión nueva, solo se descarga si tú lo eliges. Desactívalo en <i>{settings} → {autoupd}</i>.",
            "<b>LAN Switcher Pro</b>: cuando introduces una clave de licencia, la app solo envía esa clave y el nombre de tu ordenador a Polar (polar.sh), la tienda que vende LAN Switcher Pro y gestiona el pago. Después la app comprueba la clave con Polar aproximadamente una vez por semana. No se envían perfiles ni datos de red. Si compras Pro, Polar trata tus datos de pago según su propia política de privacidad.",
        ],
        p_not_h="Lo que la app <i>no</i> hace",
        p_not=[
            "Sin cuenta, sin analíticas, sin anuncios, sin informes de errores enviados a nosotros.",
            "Ninguna conexión a internet aparte de la comprobación de actualizaciones, la dirección pública (WAN) y la comprobación de una clave de licencia Pro, y nada se instala sin tu clic.",
        ],
        p_rights_h="Permisos",
        p_rights="Para cambiar la configuración de red, la app pide permisos de administrador a tu sistema operativo. Solo se usan para aplicar la configuración de red del perfil elegido.",
        p_contact="¿Preguntas sobre privacidad? Escribe a <a href=\"mailto:{m}\">{m}</a>.",
        settings="Configuración", autoupd="Buscar actualizaciones automáticamente",
    ),
}


def head(lang: str, title: str, desc: str, pre: str, page: str) -> str:
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{"" if l == "en" else l + "/"}{page}">'
                   for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{page}">'
    meta = f'<meta name="description" content="{desc}">' if desc else ""
    return (f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{title}</title>\n{meta}\n'
            f'{alts}\n<link rel="icon" href="{pre}icon.svg" type="image/svg+xml"><link rel="icon" href="{pre}favicon.ico" '
            f'sizes="any"><link rel="apple-touch-icon" href="{pre}apple-touch-icon.png"><link rel="stylesheet" '
            f'href="{pre}style.css"></head><body><main>\n')


def langbar(lang: str, pre: str, page: str) -> str:
    links = []
    for l in LANGS:
        href = f'{pre}{"" if l == "en" else l + "/"}{page}' or "./"
        cur = ' aria-current="page"' if l == lang else ""
        links.append(f'<a href="{href}" hreflang="{l}" lang="{l}" title="{NAMES[l]}" data-lang="{l}"{cur}>'
                     f'{l.upper()}</a>')
    return f'<nav class="langs" aria-label="{TEXT[lang]["lang_label"]}">{ico("globe")}{"".join(links)}</nav>'


# Kies de taal van de bezoeker (eenmalig); een keuze in de taalbalk wordt onthouden.
REMEMBER = ('<script>document.querySelectorAll(".langs a").forEach(a=>a.addEventListener("click",()=>'
            '{try{localStorage.setItem("lang",a.dataset.lang)}catch(e){}}));</script>')
REDIRECT = ('<script>(function(){try{var s=localStorage.getItem("lang");var l=s||((navigator.languages||'
            '[navigator.language])[0]||"en").slice(0,2).toLowerCase();if(["nl","fr","de","es"].indexOf(l)>=0)'
            '{location.replace(l+"/"+location.pathname.split("/").pop()+location.hash)}}catch(e){}})();</script>')


def index(lang: str) -> str:
    t = TEXT[lang]
    pre = "" if lang == "en" else "../"
    out = head(lang, t["title"], t["desc"], pre, "")
    if lang == "en":
        out = out.replace("</title>", "</title>\n" + REDIRECT, 1)
    out += (f'<header><img class="logo" src="{pre}icon.svg" alt=""><h1>LAN Switcher</h1>{langbar(lang, pre, "")}'
            f'</header>\n<p class="tagline">{t["tagline"]}</p>\n'
            + ("" if DOWNLOADS else f'<p><span class="stamp">{t["soon"]}</span></p>\n')
            + f'<p>{t["intro"]}</p>\n<div class="os">'
            f'<span>{ico("win")}Windows</span><span>{ico("mac")}Mac</span><span>{ico("linux")}Linux</span></div>\n\n'
            f'<picture><source srcset="{pre}img/profiles-{lang}-dark.png" media="(prefers-color-scheme: dark)">'
            f'<img class="shot" src="{pre}img/profiles-{lang}-light.png" alt="{t["alt"]}" width="1060" height="660">'
            f'</picture>\n')
    for icon, h, items in t["cards"]:
        out += f'\n<div class="card">\n<h2>{ico(icon)}{h}</h2>\n<ul>\n'
        out += "".join(f"<li>{i}</li>\n" for i in items)
        out += "</ul>\n</div>\n"
    files = ["LAN-Switcher.exe", "LAN-Switcher-mac.dmg", "LAN-Switcher-linux.tar.gz"]
    out += f'\n<h2>{t["dl_h"]}</h2>\n'
    if DOWNLOADS:
        out += "<ul>\n"
        for name, f, d in zip(("Windows", "Mac", "Linux"), files, t["dl"]):
            out += f'<li><a href="{DL}/download/{f}">{name}</a> {d}</li>\n'
        out += f'</ul>\n<p>{t["dl_more"].format(dl=DL)}</p>\n'
    else:
        out += f'<p><span class="stamp">{t["soon"]}</span></p>\n<p>{t["soon_txt"]}</p>\n'
    out += (f'\n<h2>{t["priv_h"]}</h2>\n'
            f'<p>{t["priv"].format(p="privacy.html")}</p>\n\n<h2>{t["contact_h"]}</h2>\n'
            f'<p>{t["contact"].format(m=MAIL)}</p>\n\n'
            # Banner "Meer van Fixwell" met de andere apps: gedeeld script, bron FIXWELL/website/site/more.js
            '<div data-fixwell-more="lan"><a href="https://fixwell.eu/">Fixwell</a></div>\n'
            f'<footer>© 2026 Fixwell · <a href="privacy.html">{t["priv_link"]}</a></footer>\n'
            f'</main>{REMEMBER}<script src="https://fixwell.eu/more.js" defer></script></body></html>\n')
    return out


def privacy(lang: str) -> str:
    t = TEXT[lang]
    pre = "" if lang == "en" else "../"
    out = head(lang, f'{t["p_title"]} – LAN Switcher', "", pre, "privacy.html")
    if lang == "en":
        out = out.replace("</title>", "</title>\n" + REDIRECT, 1)
    out += (f'<header class="sub"><a href="./">← LAN Switcher</a>{langbar(lang, pre, "privacy.html")}</header>\n'
            f'<h1>{t["p_title"]}</h1>\n<p class="muted">{t["p_updated"]}</p>\n\n<p>{t["p_intro"]}</p>\n\n'
            f'<h2>{t["p_data_h"]}</h2>\n<ul>\n')
    out += "".join(f'<li>{i.format(settings=t["settings"], autoupd=t["autoupd"])}</li>\n' for i in t["p_data"])
    out += f'</ul>\n\n<h2>{t["p_not_h"]}</h2>\n<ul>\n' + "".join(f"<li>{i}</li>\n" for i in t["p_not"])
    out += (f'</ul>\n\n<h2>{t["p_rights_h"]}</h2>\n<p>{t["p_rights"]}</p>\n\n<h2>{t["contact_h"]}</h2>\n'
            f'<p>{t["p_contact"].format(m=MAIL)}</p>\n\n<footer>© 2026 Fixwell</footer>\n'
            f'</main>{REMEMBER}</body></html>\n')
    return out


def main() -> None:
    for lang in LANGS:
        d = ROOT if lang == "en" else ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(index(lang), encoding="utf-8")
        (d / "privacy.html").write_text(privacy(lang), encoding="utf-8")
    print("ok:", ", ".join(LANGS))


if __name__ == "__main__":
    main()
