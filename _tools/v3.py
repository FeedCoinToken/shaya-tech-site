# Shaya-Tech Website 3.0 — "Technology & Global Business" (concept D approved 16 Dec 2026; "Night route" visual rebuild).
# Applied on top of build.py: same URLs, services, prices, samples, tools and legal texts; new identity,
# home structure and practice architecture. Run: python3 _tools/build.py
import json, random, html, os

E = html.escape

# ---------------------------------------------------------------- practices
# Each practice lists ONLY services that are active today (indices into SERVICES).
# To add a future service: add it to services_content.SERVICES, then list its index here.
PRACTICES = [
    {"id": "ai", "svc": [4, 0], "art": "ai",
     "it": ("Tecnologia e intelligenza artificiale", "IA", "Automazioni e assistenti con l'intelligenza artificiale che tolgono ore di lavoro ripetitivo ogni settimana, installati sugli strumenti che usate già e documentati."),
     "en": ("Technology & artificial intelligence", "AI", "AI automations and assistants that remove hours of repetitive work every week, set up on the tools you already use and fully documented.")},
    {"id": "dig", "svc": [0, 5], "art": "dig",
     "it": ("Soluzioni digitali e automazione", "Digitale", "Siti che generano richieste qualificate, contenuti per buyer B2B e flussi digitali che collegano sito, email e ufficio."),
     "en": ("Digital solutions & automation", "Digital", "Websites that generate qualified enquiries, content for B2B buyers and digital flows that connect website, email and office.")},
    {"id": "biz", "svc": [3], "art": "biz",
     "it": ("Sviluppo commerciale internazionale", "Mercati", "Ingresso in nuovi mercati: distributori, agenti e partner nel paese obiettivo, scelti con dati verificabili."),
     "en": ("International business development", "Markets", "Entering new markets: distributors, agents and partners in the target country, selected with verifiable data.")},
    {"id": "src", "svc": [2, 1], "art": "src",
     "it": ("Sourcing globale e partnership commerciali", "Sourcing", "Fornitori trovati e confrontati in Italia e in Europa, e presentazioni commerciali a provvigione regolate da un accordo scritto."),
     "en": ("Global sourcing & commercial partnerships", "Sourcing", "Suppliers found and compared in Italy and Europe, and commission-based introductions governed by a written agreement.")},
    {"id": "eng", "svc": [6], "art": "eng",
     "it": ("Ingegneria e consulenza tecnica", "Ingegneria", "Documenti tecnici, rapporti di qualità e offerte riesaminati da un ingegnere meccanico, a distanza e per iscritto."),
     "en": ("Engineering & technical consulting", "Engineering", "Technical documents, quality reports and quotes reviewed by a mechanical engineer, remotely and in writing.")},
]

V3 = {
"it": {
    "home_title": "Shaya-Tech | Tecnologia, intelligenza artificiale e sviluppo commerciale internazionale",
    "home_desc": "Automazioni con intelligenza artificiale, soluzioni digitali, sviluppo commerciale internazionale, sourcing globale e consulenza tecnica per le imprese. Con il metodo di un ingegnere meccanico.",
    "h1": "Tecnologia, automazione e crescita internazionale.",
    "lede": "Aiutiamo le imprese ad automatizzare i processi, trovare partner commerciali e sviluppare nuovi mercati attraverso soluzioni digitali e intelligenza artificiale.",
    "trust": "Con il metodo di un ingegnere meccanico: 8 anni tra controllo qualità e produzione.",
    "cta1": "Primo confronto gratuito",
    "cta2": "Servizi e prezzi",
    "stations": "Cinque aree",
    "st_h": "Otto anni in fabbrica, tra controllo qualità e direzione di produzione. Oggi lo stesso metodo guida progetti di intelligenza artificiale, digitale e sviluppo internazionale.",
    "facts": [("Formazione", "Ingegnere meccanico"), ("Esperienza", "8 anni, qualità e produzione"), ("Sede", "Italia, lavoro da remoto"), ("Lingue", "Italiano, inglese, persiano"), ("Mercati", "UE, Golfo, Turchia")],
    "pr_h": "Cinque aree, un solo referente.",
    "pr_lede": "Ogni area mostra solo i servizi disponibili oggi. Le nuove proposte arriveranno qui quando saranno pronte, non prima.",
    "pr_avail": "Disponibile ora",
    "pr_more": "Avete un'esigenza che non vedete in elenco? Descrivetela: vi diciamo con franchezza se possiamo aiutarvi.",
    "ai_k": "Laboratorio IA",
    "ai_h": "IA che lavora dentro i vostri processi.",
    "ai_lede": "Partiamo da un compito ripetitivo e misurabile, lo automatizziamo con gli strumenti che avete già e lasciamo istruzioni chiare. Ogni passaggio critico resta sotto controllo umano.",
    "ai_cases": [("Smistamento delle richieste", "Email e moduli letti, classificati e girati alla persona giusta, con priorità."),
                 ("Bozze di risposta", "Risposte a richieste ricorrenti preparate dall'IA e approvate da voi prima dell'invio."),
                 ("Dati da PDF e ordini", "Codici, quantità e date estratti da ordini e documenti in un foglio o nel gestionale.")],
    "flow": ["Email, PDF, moduli", "Estrazione con IA", "Controllo umano", "Foglio o gestionale"],
    "flow_aria": "Flusso: email, PDF e moduli; estrazione con intelligenza artificiale; controllo umano; dati nel foglio di calcolo o nel gestionale.",
    "calc": {"h": "Stima del tempo recuperabile", "hours": "Ore a settimana sul compito", "people": "Persone coinvolte", "share": "Quota automatizzabile", "rate": "Costo orario medio (€)",
             "out_h": "Ore all'anno", "out_v": "Valore indicativo", "out_w": "Settimane equivalenti",
             "note": "Stima indicativa su 46 settimane lavorative, non una promessa di risultato. La valutazione reale arriva dopo l'analisi del processo.",
             "cta": "Valutiamo il vostro processo"},
    "m_h": "L'IA accelera il lavoro. Ogni risultato viene verificato prima della consegna.",
    "m_steps": [("Brief", "Ci descrivete l'obiettivo: un processo da automatizzare, un mercato, un fornitore o una domanda tecnica."),
                ("Proposta a prezzo fisso", "Contenuto, consegna, tempi e prezzo per iscritto, prima di iniziare."),
                ("Lavoro assistito dall'IA", "Ricerca, raccolta dati e bozze, con ogni fonte conservata e verificabile."),
                ("Verifica e consegna", "Fonti controllate, rischi segnalati, raccomandazione scritta e chiara.")],
    "svc_h": "Servizi e prezzi di partenza.",
    "svc_lede": "Svolti direttamente da Shaya-Tech. Prezzi «a partire da», IVA esclusa se dovuta, confermati in una proposta scritta dopo aver capito il caso.",
    "filter_all": "Tutti",
    "pt_k": "Partnership a provvigione",
    "pt_h": "Portiamo clienti qualificati a chi sa servirli.",
    "pt_lede": "Shaya-Tech lavora come segnalatore indipendente per aziende tecnologiche, produttori e partner internazionali. Nessun costo iniziale: la provvigione matura solo sul fatturato che incassate davvero.",
    "pt_who": [("Aziende tecnologiche e software", "Presentazioni a imprese italiane con un bisogno reale e documentato di soluzioni digitali, software o IA."),
               ("Produttori e fornitori industriali", "Buyer, distributori e agenti qualificati in Europa, nel Golfo e in Turchia."),
               ("Partner internazionali", "Aziende estere che cercano fornitori o un primo accesso al mercato italiano.")],
    "pt_terms": [("Nessun costo iniziale", "Solo provvigione sul fatturato incassato."),
                 ("Accordo scritto prima", "Registrazione del cliente e protezione concordate prima di ogni presentazione."),
                 ("La vendita resta vostra", "Offerta, contratto, consegna e incasso restano al partner."),
                 ("Solo contatti qualificati", "Nessun invio di massa: solo aziende con un'esigenza concreta.")],
    "pt_cta": "Proponete una partnership",
    "pt_subject": "Proposta di partnership",
    "bg_k": "Il fondatore",
    "bg_h": "Formazione da ingegnere, visione da tecnologia.",
    "bg_p": "Sono Shaya Ahmadi. Otto anni in controllo qualità, progettazione meccanica e direzione di produzione mi hanno insegnato a definire il requisito, verificare le prove e documentare la decisione. Oggi applico lo stesso metodo all'intelligenza artificiale, al digitale e allo sviluppo commerciale internazionale.",
    "smp_lede": "Cinque formati reali di consegna. I dati sono inventati; struttura, colonne e livello di dettaglio sono quelli che ricevete.",
    "foot_tag": "Tecnologia, intelligenza artificiale, sviluppo commerciale internazionale, sourcing e consulenza tecnica. Cassino, Italia.",
    "nav": [("Aree", "aree"), ("IA", "ia"), ("Servizi", None), ("Partnership", "partnership"), ("Esempi", "esempi"), ("Insights", "ins")],
    "eval_tab": "Valutazione fornitori",
    "go_h": "Come iniziare.",
    "go": [("Primo confronto gratuito", "20 minuti in call o via email, senza impegno. Ci dite cosa vi serve, vi diciamo se e come possiamo aiutarvi.", "Prenota il confronto", "free"),
           ("Acquista un servizio", "Scegliete tra S1 e S7 con prezzo di partenza chiaro. Ricevete una proposta scritta prima di iniziare.", "Vedi servizi e prezzi", "buy"),
           ("Proponi una partnership", "Per aziende tecnologiche, produttori e partner internazionali: provvigione solo sull'incassato, accordo scritto prima.", "Scrivi una proposta", "partner")],
    "bar": ["Servizi", "Prezzi", "Contatto"],
    "tool_open": "Apri lo strumento",
    "scroll": "Scorri",
},
"en": {
    "home_title": "Shaya-Tech | Technology, artificial intelligence and international business development",
    "home_desc": "AI automation, digital solutions, international business development, global sourcing and technical consulting for companies. With a mechanical engineer's method.",
    "h1": "Technology, automation and international growth.",
    "lede": "We help companies automate processes, find commercial partners and develop new markets through digital solutions and artificial intelligence.",
    "trust": "With a mechanical engineer's method: 8 years in quality control and production.",
    "cta1": "Free first call",
    "cta2": "Services and prices",
    "stations": "Five practices",
    "st_h": "Eight years on the factory floor, in quality control and production management. Today the same method drives artificial-intelligence, digital and international-growth projects.",
    "facts": [("Background", "Mechanical engineer"), ("Experience", "8 years, quality and production"), ("Based in", "Italy, working remotely"), ("Languages", "English, Italian, Persian"), ("Markets", "EU, Gulf, Turkey")],
    "pr_h": "Five practices, one point of contact.",
    "pr_lede": "Each practice lists only the services available today. New offers appear here once they are ready, never before.",
    "pr_avail": "Available now",
    "pr_more": "Need something you don't see listed? Describe it: we'll tell you honestly whether we can help.",
    "ai_k": "AI lab",
    "ai_h": "AI that works inside your processes.",
    "ai_lede": "We start from one repetitive, measurable task, automate it with the tools you already have and leave clear instructions. Every critical step stays under human control.",
    "ai_cases": [("Enquiry triage", "Emails and forms read, classified and routed to the right person, with priority."),
                 ("Draft replies", "Answers to recurring requests drafted by AI and approved by you before sending."),
                 ("Data from PDFs and orders", "Codes, quantities and dates extracted from orders and documents into a sheet or your ERP.")],
    "flow": ["Email, PDF, forms", "AI extraction", "Human check", "Sheet or ERP"],
    "flow_aria": "Flow: email, PDF and forms; artificial-intelligence extraction; human check; data in a spreadsheet or ERP.",
    "calc": {"h": "Time-saving estimate", "hours": "Hours per week on the task", "people": "People involved", "share": "Share that can be automated", "rate": "Average hourly cost (€)",
             "out_h": "Hours per year", "out_v": "Indicative value", "out_w": "Equivalent weeks",
             "note": "Indicative estimate over 46 working weeks, not a promise of results. The real assessment follows an analysis of the process.",
             "cta": "Assess your process"},
    "m_h": "AI speeds up the work. Every result is checked before delivery.",
    "m_steps": [("Brief", "You describe the goal: a process to automate, a market, a supplier or a technical question."),
                ("Fixed-price proposal", "Scope, deliverable, timeline and price in writing before work starts."),
                ("AI-assisted work", "Research, data collection and drafts, with every source kept and traceable."),
                ("Check and delivery", "Sources checked, risks flagged, a clear written recommendation.")],
    "svc_h": "Services and starting prices.",
    "svc_lede": "Delivered directly by Shaya-Tech. Starting prices, VAT excluded where applicable, confirmed in a written proposal once the case is clear.",
    "filter_all": "All",
    "pt_k": "Commission partnerships",
    "pt_h": "We bring qualified customers to companies that can serve them.",
    "pt_lede": "Shaya-Tech works as an independent referral partner for technology companies, manufacturers and international partners. No upfront cost: commission is earned only on revenue you actually collect.",
    "pt_who": [("Technology and software companies", "Introductions to Italian companies with a real, documented need for digital solutions, software or AI."),
               ("Manufacturers and industrial suppliers", "Qualified buyers, distributors and agents in Europe, the Gulf and Turkey."),
               ("International partners", "Foreign companies looking for suppliers or a first route into the Italian market.")],
    "pt_terms": [("No upfront cost", "Commission on collected revenue only."),
                 ("Written agreement first", "Client registration and protection agreed before any introduction."),
                 ("You own the sale", "Offer, contract, delivery and collection stay with the partner."),
                 ("Qualified contacts only", "No mass outreach: only companies with a concrete need.")],
    "pt_cta": "Propose a partnership",
    "pt_subject": "Partnership proposal",
    "bg_k": "The founder",
    "bg_h": "An engineer's training, a technology outlook.",
    "bg_p": "I'm Shaya Ahmadi. Eight years in quality control, mechanical design and production management taught me to define the requirement, check the evidence and document the decision. Today I apply the same method to artificial intelligence, digital work and international business development.",
    "smp_lede": "Five real delivery formats. The data is invented; the structure, columns and level of detail are what you receive.",
    "foot_tag": "Technology, artificial intelligence, international business development, sourcing and technical consulting. Cassino, Italy.",
    "nav": [("Practices", "practices"), ("AI", "ai"), ("Services", None), ("Partnerships", "partnerships"), ("Samples", "samples"), ("Insights", "ins")],
    "eval_tab": "Supplier evaluation",
    "go_h": "How to start.",
    "go": [("Free first call", "20 minutes by call or email, no obligation. Tell us what you need; we tell you whether and how we can help.", "Book the call", "free"),
           ("Buy a service", "Choose from S1 to S7 with a clear starting price. You get a written proposal before work starts.", "See services and prices", "buy"),
           ("Propose a partnership", "For technology companies, manufacturers and international partners: commission on collected revenue only, written agreement first.", "Send a proposal", "partner")],
    "bar": ["Services", "Prices", "Contact"],
    "tool_open": "Open the tool",
    "scroll": "Scroll",
},
}

# ---------------------------------------------------------------- conceptual art (generated, deterministic)
def art(kind, dark=True):
    r = random.Random(kind)
    ink = "#7FD1C4" if dark else "#0B7A6E"; mute = "#2A3E5C" if dark else "#D5DDDA"; node = "#F0C23B"
    s = []
    if kind == "ai":
        pts = [(30 + c * 44, 26 + row * 37) for row in range(5) for c in range(7)]
        for i, (x, y) in enumerate(pts):
            for j in (i + 1, i + 7, i + 8):
                if j < len(pts) and r.random() < 0.42 and abs(pts[j][0] - x) < 60:
                    s.append(f'<line x1="{x}" y1="{y}" x2="{pts[j][0]}" y2="{pts[j][1]}" stroke="{ink}" stroke-opacity=".45" stroke-width="1"/>')
        for i, (x, y) in enumerate(pts):
            hot = i in (9, 17, 24, 30)
            s.append(f'<circle cx="{x}" cy="{y}" r="{4.5 if hot else 2.6}" fill="{node if hot else ink}"{" class=\"blink\" style=\"--d:" + str(i % 4) + "\"" if hot else ""}/>')
    elif kind == "dig":
        for k, (x, y, w, h) in enumerate([(28, 30, 190, 120), (90, 62, 200, 118), (152, 96, 128, 74)]):
            s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{"none" if k < 2 else ink}" fill-opacity=".12" stroke="{ink}" stroke-opacity="{.35 + k * .25}"/>')
            s.append(f'<circle cx="{x + 12}" cy="{y + 11}" r="2.5" fill="{node if k == 2 else ink}"/><line x1="{x}" y1="{y + 22}" x2="{x + w}" y2="{y + 22}" stroke="{ink}" stroke-opacity=".3"/>')
        for i in range(4):
            s.append(f'<rect x="{106}" y="{96 + i * 16}" width="{r.randint(40, 120)}" height="6" rx="3" fill="{ink}" fill-opacity=".55"/>')
        s.append(f'<path d="M168 150 l14 -14 l12 8 l22 -26" fill="none" stroke="{node}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "biz":
        cx, cy, R = 160, 100, 78
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ink}" stroke-opacity=".5"/>')
        for k in (0.35, 0.7):
            s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{R * k}" ry="{R}" fill="none" stroke="{ink}" stroke-opacity=".3"/>')
        for k in (-0.5, 0, 0.5):
            yy = cy + R * k; hw = (R * R - (R * k) ** 2) ** 0.5
            s.append(f'<line x1="{cx - hw:.0f}" y1="{yy:.0f}" x2="{cx + hw:.0f}" y2="{yy:.0f}" stroke="{ink}" stroke-opacity=".3"/>')
        o = (138, 92)
        for (x, y) in [(110, 58), (214, 70), (226, 128), (178, 150)]:
            s.append(f'<path d="M{o[0]} {o[1]} Q {(o[0] + x) / 2} {min(o[1], y) - 30} {x} {y}" fill="none" stroke="{node}" stroke-width="1.6" stroke-dasharray="3 4"/><circle cx="{x}" cy="{y}" r="3.5" fill="{ink}"/>')
        s.append(f'<circle cx="{o[0]}" cy="{o[1]}" r="5.5" fill="{node}"/>')
    elif kind == "src":
        hub = (160, 100)
        ring = [(160 + 82 * __import__("math").cos(a / 7 * 6.283), 100 + 70 * __import__("math").sin(a / 7 * 6.283)) for a in range(7)]
        for i, (x, y) in enumerate(ring):
            s.append(f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x:.0f}" y2="{y:.0f}" stroke="{ink}" stroke-opacity=".45"/>')
            nx, ny = ring[(i + 1) % 7]
            s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{nx:.0f}" y2="{ny:.0f}" stroke="{mute}" />')
        for i, (x, y) in enumerate(ring):
            s.append(f'<rect x="{x - 6:.0f}" y="{y - 6:.0f}" width="12" height="12" rx="3" fill="{node if i == 2 else ink}"/>')
        s.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="11" fill="none" stroke="{node}" stroke-width="2"/><circle cx="{hub[0]}" cy="{hub[1]}" r="4" fill="{node}"/>')
    elif kind == "eng":
        s.append(f'<circle cx="150" cy="100" r="62" fill="none" stroke="{ink}" stroke-opacity=".7" stroke-width="1.4"/><circle cx="150" cy="100" r="26" fill="none" stroke="{ink}" stroke-opacity=".7" stroke-width="1.4"/>')
        for a in range(6):
            import math
            x = 150 + 45 * math.cos(a * math.pi / 3); y = 100 + 45 * math.sin(a * math.pi / 3)
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{ink}" stroke-opacity=".7"/>')
        s.append(f'<line x1="70" y1="100" x2="236" y2="100" stroke="{ink}" stroke-opacity=".35" stroke-dasharray="10 4 2 4"/><line x1="150" y1="22" x2="150" y2="178" stroke="{ink}" stroke-opacity=".35" stroke-dasharray="10 4 2 4"/>')
        s.append(f'<path d="M88 172 H212 M88 166 v12 M212 166 v12" stroke="{node}" stroke-width="1.5" fill="none"/><text x="150" y="190" text-anchor="middle" font-size="11" fill="{node}" font-family="inherit">Ø 124 ±0,05</text>')
        s.append(f'<path d="M236 44 l26 0 l0 26" fill="none" stroke="{ink}" stroke-opacity=".5"/>')
    return f'<svg class="art" viewBox="0 0 320 200" aria-hidden="true" focusable="false">{"".join(s)}</svg>'


def apply(g):
    """Patch build.py's namespace (g = build.globals())."""
    SERVICES, SVC_UI, ICO, H, MARK, CONFIG = g["SERVICES"], g["SVC_UI"], g["ICO"], g["H"], g["MARK"], g["CONFIG"]
    ROOT = g["ROOT"]
    svc_url, mk, eval_sheet, tool_html, routes_svg = g["svc_url"], g["mk"], g["eval_sheet"], g["tool_html"], g["routes_svg"]
    IT, EN, SAMPLES, POSTS = g["IT"], g["EN"], g["SAMPLES"], g["POSTS"]

    for lang in ("it", "en"):
        H[lang]["home_title"] = V3[lang]["home_title"]; H[lang]["home_desc"] = V3[lang]["home_desc"]
        H[lang]["foot_tag"] = V3[lang]["foot_tag"]
    IT["foot_tag"] = V3["it"]["foot_tag"]; EN["foot_tag"] = V3["en"]["foot_tag"]

    A = {"it": {"svc": "servizi", "proc": "metodo", "con": "contatti", "smp": "esempi", "tool": "confronto-offerte", "bg": "profilo", "pr": "aree", "ai": "ia", "pt": "partnership", "mk": "mercati"},
         "en": {"svc": "services", "proc": "process", "con": "contact", "smp": "samples", "tool": "quote-comparison", "bg": "background", "pr": "practices", "ai": "ai", "pt": "partnerships", "mk": "markets"}}
    g["ANCHORS"].update(A)

    PRIMARY = {4: "ai", 0: "dig", 5: "dig", 3: "biz", 2: "src", 1: "src", 6: "eng"}
    def practice_of(i):
        pid = PRIMARY.get(i)
        for p in PRACTICES:
            if p["id"] == pid or (pid is None and i in p["svc"]):
                return p
        return PRACTICES[0]

    def head(L, title, desc, path, alt_path, extra=""):
        c = CONFIG
        url = c["domain"] + path
        it_path, en_path = (path, alt_path) if L["lang"] == "it" else (alt_path, path)
        tags = [
            '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
            f'<title>{E(title)}</title>', f'<meta name="description" content="{E(desc)}">',
            f'<link rel="canonical" href="{url}">',
            f'<link rel="alternate" hreflang="it" href="{c["domain"]}{it_path}">', f'<link rel="alternate" hreflang="en" href="{c["domain"]}{en_path}">',
            f'<link rel="alternate" hreflang="x-default" href="{c["domain"]}{it_path}">',
            '<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">', '<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">',
            '<meta name="theme-color" content="#070D18">', '<meta name="color-scheme" content="dark light">',
            '<link rel="preload" href="/assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>',
            '<link rel="preload" href="/assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>',
            '<link rel="stylesheet" href="/assets/css/site.css?v=31">',
            '<script>document.documentElement.classList.add("js")</script>',
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Shaya-Tech"><meta property="og:locale" content="{L["locale"]}">',
            f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{c["domain"]}/assets/img/og-image.png"><meta name="twitter:card" content="summary_large_image">',
        ]
        if c["gsc_verification"]:
            tags.append(f'<meta name="google-site-verification" content="{E(c["gsc_verification"])}">')
        return "\n".join(tags) + extra

    def header(L, current=None, alt_path="/"):
        a = A[L["lang"]]; pre = L["prefix"]; U = SVC_UI[L["lang"]]; v = V3[L["lang"]]
        links = ""
        for t, anc in v["nav"]:
            h = f"{pre}/{U['dir']}/" if anc is None else (f"{pre}/insights/" if anc == "ins" else f"{pre}/#{anc}")
            links += f'<a href="{h}"{" aria-current=\"page\"" if current == h else ""}>{E(t)}</a>'
        return f'''<a class="skip" href="#main">{E(L["skip"])}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{pre}/" aria-label="Shaya-Tech, home">{MARK.format(route="#2FBFAE", ink="#EEF2F7")}<span translate="no">Shaya-Tech</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav"><span class="bars" aria-hidden="true"></span>{E(L["menu"])}</button>
<nav class="nav" id="nav" aria-label="{"Principale" if L["lang"] == "it" else "Main"}">{links}<a class="lang" href="{alt_path}" hreflang="{L["other_lang"]}" lang="{L["other_lang"]}">{L["other_lang"].upper()}</a><a class="btn sm" href="{pre}/#{a["con"]}">{E(L["cta"])}</a></nav>
</div></header>'''

    def footer(L):
        c = CONFIG; pre = L["prefix"]; U = SVC_UI[L["lang"]]; it = L["lang"] == "it"; a = A[L["lang"]]
        legal = L["legal"].format(vat=c["vat"], vat_eu=c["vat_eu"])
        phone = f'<li><a href="tel:{c["phone_href"]}">{c["phone"]}</a></li>' if c["show_phone"] else ""
        prs = "".join(f'<li><a href="{pre}/#{a["pr"]}-{p["id"]}">{E(p[L["lang"]][0])}</a></li>' for p in PRACTICES)
        return f'''<footer class="site-foot"><div class="wrap">
<div class="foot-top">
<div class="foot-brand"><p>{E(V3[L["lang"]]["foot_tag"])}</p><a class="btn" href="{pre}/#{a["con"]}">{E(L["cta"])}</a></div>
<div><h2>{"Aree" if it else "Practices"}</h2><ul>{prs}</ul></div>
<div><h2>{"Sito" if it else "Site"}</h2><ul><li><a href="{pre}/{U["dir"]}/">{E(H[L["lang"]]["all"])}</a></li><li><a href="{pre}/#{a["pt"]}">{"Partnership a provvigione" if it else "Commission partnerships"}</a></li><li><a href="{pre}/#{a["smp"]}">{"Esempi di consegna" if it else "Sample deliverables"}</a></li><li><a href="{pre}/#{a["tool"]}">{"Strumenti gratuiti" if it else "Free tools"}</a></li><li><a href="{pre}/insights/">Insights</a></li><li><a href="{pre}/privacy.html">{E(L["privacy_label"])}</a></li><li><a href="{L["other_prefix"]}/" lang="{L["other_lang"]}">{E(L["other_label"])}</a></li></ul></div>
<div><h2>{E(L["foot_con"])}</h2><ul><li><a href="mailto:{c["email"]}">{c["email"]}</a></li>{phone}<li><a href="{c["linkedin"]}" rel="me noopener">LinkedIn</a></li><li><a href="{c["youtube"]}" rel="me noopener">YouTube</a></li><li><a href="{c["x"]}" rel="me noopener">X</a></li><li><a href="{c["tiktok"]}" rel="me noopener">TikTok</a></li></ul></div>
</div>
<p class="wordmark" aria-hidden="true" translate="no">Shaya-Tech</p>
<div class="legal"><p>{E(legal)}</p><p>© {c["year"]} Shaya-Tech</p></div>
</div></footer>
<script src="/assets/js/site.js?v=31" defer></script>
{g["cf_beacon"]()}'''

    def poster():
        # static poster of the 3D route (shown before/without the canvas)
        return ('<svg class="route-poster" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
                '<defs><radialGradient id="rg" cx="62%" cy="42%" r="55%"><stop offset="0" stop-color="#2FBFAE" stop-opacity=".18"/><stop offset="1" stop-color="#070D18" stop-opacity="0"/></radialGradient></defs>'
                '<rect width="1440" height="900" fill="url(#rg)"/>'
                '<path d="M560 760 C700 760 700 560 860 560 H980 C1140 560 1140 300 1290 300" fill="none" stroke="#2FBFAE" stroke-opacity=".55" stroke-width="10" stroke-linecap="round"/>'
                '<circle cx="1290" cy="300" r="16" fill="#F0C23B"/></svg>')

    def calc(L):
        c = V3[L["lang"]]["calc"]; a = A[L["lang"]]
        return f'''<div class="calc" data-calc>
<div class="calc-head"><h3>{E(c["h"])}</h3><span class="live" aria-hidden="true"></span></div>
<div class="calc-in">
<div class="rng"><label for="c-h">{E(c["hours"])}</label><output for="c-h" data-o="h">6</output><input id="c-h" type="range" min="1" max="40" value="6" data-i="h"></div>
<div class="rng"><label for="c-p">{E(c["people"])}</label><output for="c-p" data-o="p">2</output><input id="c-p" type="range" min="1" max="20" value="2" data-i="p"></div>
<div class="rng"><label for="c-s">{E(c["share"])}</label><output for="c-s" data-o="s">50%</output><input id="c-s" type="range" min="10" max="80" step="5" value="50" data-i="s"></div>
<div class="rng"><label for="c-r">{E(c["rate"])}</label><output for="c-r" data-o="r">30</output><input id="c-r" type="range" min="15" max="90" step="1" value="30" data-i="r"></div>
</div>
<dl class="calc-out" aria-live="polite">
<div><dt>{E(c["out_h"])}</dt><dd class="num" data-r="hours">276</dd></div>
<div><dt>{E(c["out_v"])}</dt><dd class="num" data-r="value">8.280 €</dd></div>
<div><dt>{E(c["out_w"])}</dt><dd class="num" data-r="weeks">6,9</dd></div>
</dl>
<p class="calc-note">{E(c["note"])}</p>
<a class="btn" href="#{a["con"]}">{E(c["cta"])}</a>
</div>'''

    def home(L):
        lang = L["lang"]; a = A[lang]; c = CONFIG; f = L["f"]; h = H[lang]; v = V3[lang]; U = SVC_UI[lang]
        stations = "".join(f'<li><a href="#{a["pr"]}-{p["id"]}"><span class="sd" aria-hidden="true"></span>{E(p[lang][1])}</a></li>' for p in PRACTICES)
        facts = "".join(f'<div><dt>{E(k)}</dt><dd>{E(x)}</dd></div>' for k, x in v["facts"])
        st_words = " ".join(f'<span class="w">{E(w)}</span>' for w in v["st_h"].split())
        # practices: sticky stage + chapters
        stage = "".join(f'<div class="stage-art" data-art="{k}"{"" if k == 0 else " hidden"}>{art(p["art"])}</div>' for k, p in enumerate(PRACTICES))
        chapters = ""
        for k, p in enumerate(PRACTICES):
            name, short, blurb = p[lang]
            links = "".join(f'<li><a href="{svc_url(L, SERVICES[i])}"><span><b>S{i + 1}</b>{E(SERVICES[i][lang]["title"])}</span><strong class="num">{E(SERVICES[i][lang]["price"])}</strong></a></li>' for i in p["svc"])
            chapters += f'''<article class="chapter" id="{a["pr"]}-{p["id"]}" data-ch="{k}">
<div class="ch-art">{art(p["art"])}</div>
<p class="ch-k"><span class="sd" aria-hidden="true"></span>{E(short)}</p>
<h3>{E(name)}</h3><p class="ch-p">{E(blurb)}</p>
<p class="ch-av">{E(v["pr_avail"])}</p><ul class="ch-svc">{links}</ul></article>'''
        cases = "".join(f'<li><h3>{E(t)}</h3><p>{E(d)}</p></li>' for t, d in v["ai_cases"])
        flow = "".join(f'<li><span class="fl-dot" aria-hidden="true"></span><span>{E(x)}</span></li>' for x in v["flow"])
        msteps = "".join(f'<li><span class="st-n num" aria-hidden="true">0{k + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for k, (t, d) in enumerate(v["m_steps"]))
        # price index with practice filter
        chips = f'<button type="button" aria-pressed="true" data-f="all">{E(v["filter_all"])}</button>' + "".join(f'<button type="button" aria-pressed="false" data-f="{p["id"]}">{E(p[lang][1])}</button>' for p in PRACTICES)
        rows = ""
        for i in (4, 0, 5, 3, 2, 1, 6):
            s = SERVICES[i][lang]; p = practice_of(i)
            rows += f'<li data-p="{p["id"]}"><a href="{svc_url(L, SERVICES[i])}"><span class="code">S{i + 1}</span><span class="nm">{E(s["title"])}<small>{E(p[lang][0])}</small></span><span class="ds">{E(L["pkgs"][i][1])}</span><span class="tm">{E(s["time"])}</span><span class="pr num">{E(s["price"])}</span><span class="go">{ICO["arrow"]}</span></a></li>'
        # samples
        tabs = f'<button role="tab" id="tab-eval" aria-controls="pan-eval" aria-selected="true" tabindex="0" data-hash="eval">{E(v["eval_tab"])}</button>'
        panels = f'<div class="panel-doc" role="tabpanel" id="pan-eval" aria-labelledby="tab-eval" tabindex="0">{eval_sheet(L)}<div class="doc-foot"><a class="link" href="{svc_url(L, SERVICES[6])}">{E(h["smp_more"])}: {E(SERVICES[6][lang]["title"])}</a></div></div>'
        for (sid, nm, si, sub, cols, srows, foot) in SAMPLES[lang]:
            tabs += f'<button role="tab" id="tab-{sid}" aria-controls="pan-{sid}" aria-selected="false" tabindex="-1" data-hash="{sid}">{E(nm)}</button>'
            thr = "".join(f'<th scope="col">{E(x)}</th>' for x in cols)
            trs = ""
            for r in srows:
                cells = f'<th scope="row">{E(r[0])}</th>'
                for val in r[1:]:
                    if "|" in val and val.split("|")[0] in ("ok", "chk", "no"):
                        kk, vv = val.split("|", 1); cells += f'<td>{mk(kk, vv, h["sheet"]["lbl"])}</td>'
                    else:
                        cells += f'<td>{E(val)}</td>'
                trs += f"<tr>{cells}</tr>"
            panels += f'''<div class="panel-doc" role="tabpanel" id="pan-{sid}" aria-labelledby="tab-{sid}" tabindex="0" hidden>
<div class="doc-head"><div><h3>{E(nm)}</h3><p>{E(sub)}</p></div><span class="pill">{E(h["smp_flag"])}</span></div>
<div class="table-wrap" tabindex="0" role="region" aria-label="{E(nm)}"><table class="data"><thead><tr>{thr}</tr></thead><tbody>{trs}</tbody></table></div>
<div class="doc-foot"><p class="muted">{E(foot)}</p><a class="link" href="{svc_url(L, SERVICES[si])}">{E(h["smp_more"])}: {E(SERVICES[si][lang]["title"])}</a></div></div>'''
        who = "".join(f'<li><span class="who-n num" aria-hidden="true">{k + 1:02d}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for k, (t, d) in enumerate(v["pt_who"]))
        terms = "".join(f'<li><strong>{E(t)}</strong><span>{E(d)}</span></li>' for t, d in v["pt_terms"])
        tl = "".join(f'<li{" class=\"now\"" if k == len(h["tl"]) - 1 else ""}><span class="yr num">{E(y)}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for k, (y, t, d) in enumerate(h["tl"]))
        mlist = "".join(f"<li><strong>{E(t)}</strong><span>{E(d)}</span></li>" for t, d in h["mk"])
        posts = "".join(f'<li><a href="{L["prefix"]}/insights/{q[lang]["slug"]}.html"><span class="meta">{E(q[lang]["date_h"])}</span><span>{E(q[lang]["title"])}</span><span class="go" aria-hidden="true">{ICO["arrow"]}</span></a></li>' for q in POSTS[:3])
        topics = "".join(f"<option>{E(t)}</option>" for t in f["topics"])
        phone_li = f'<li><span class="k">{E(L["k_phone"])}</span><a href="tel:{c["phone_href"]}">{c["phone"]}</a></li>' if c["show_phone"] else ""
        pt_mail = f'mailto:{c["email"]}?subject={E(v["pt_subject"]).replace(" ", "%20")}'
        go_href = {"free": f'#{a["con"]}" data-topic="0', "buy": f'#{a["svc"]}', "partner": pt_mail}
        go = "".join(f'<li class="go-{k}"><h3>{E(t)}</h3><p>{E(d)}</p><a class="btn{" amber" if k == "partner" else (" ghost" if k == "buy" else "")}" href="{go_href[k]}">{E(b)}</a></li>' for t, d, b, k in v["go"])
        photo = os.path.exists(os.path.join(ROOT, "assets", "img", "founder.jpg"))
        founder_img = f'<figure class="founder-photo"><img src="/assets/img/founder.jpg" width="800" height="1000" loading="lazy" alt="Shaya Ahmadi"></figure>' if photo else ""
        bar = v["bar"]
        actionbar = f'<nav class="actionbar" aria-label="{E(v["stations"])}"><a href="{L["prefix"]}/{U["dir"]}/">{E(bar[0])}</a><a href="#{a["svc"]}">{E(bar[1])}</a><a class="btn sm" href="#{a["con"]}" data-topic="0">{E(bar[2])}</a></nav>'
        return f'''
<section class="hero" aria-labelledby="h1">
<div class="hero-bg" aria-hidden="true">{poster()}<canvas class="route3d" data-route3d></canvas><div class="hero-vignette"></div></div>
<div class="wrap hero-in">
<h1 id="h1">{E(v["h1"])}</h1>
<div class="hero-foot">
<div><p class="lede">{E(v["lede"])}</p><p class="trust"><span class="sd" aria-hidden="true"></span>{E(v["trust"])}</p></div>
<div class="actions"><a class="btn" href="#{a["con"]}" data-topic="0">{E(v["cta1"])}</a><a class="btn ghost" href="#{a["svc"]}">{E(v["cta2"])}</a></div>
</div>
<nav class="stations" aria-label="{E(v["stations"])}"><ul>{stations}</ul></nav>
</div>
</section>

<section class="statement dark" aria-labelledby="st-h"><div class="wrap">
<h2 id="st-h" class="lit" data-lit>{st_words}</h2>
<dl class="facts">{facts}</dl>
</div></section>

<section id="{a["pr"]}" class="practices dark" aria-labelledby="pr-h"><div class="wrap">
<div class="sec-head"><h2 id="pr-h">{E(v["pr_h"])}</h2><p class="lede">{E(v["pr_lede"])}</p></div>
<div class="pr-grid">
<div class="stage" data-stage aria-hidden="true"><div class="stage-card" data-tilt>{stage}<div class="stage-glow"></div></div><ol class="stage-dots">{"".join(f'<li data-dot="{k}"></li>' for k in range(len(PRACTICES)))}</ol></div>
<div class="chapters">{chapters}</div>
</div>
<p class="pr-more">{E(v["pr_more"])} <a class="link" href="#{a["con"]}">{E(L["cta"])}</a></p>
</div></section>

<section id="{a["ai"]}" class="ai dark" aria-labelledby="ai-h"><div class="wrap">
<div class="ai-top"><p class="kicker">{E(v["ai_k"])}</p><h2 id="ai-h">{E(v["ai_h"])}</h2><p class="lede">{E(v["ai_lede"])}</p></div>
<ol class="flow" aria-label="{E(v["flow_aria"])}">{flow}</ol>
<div class="ai-grid">
<ul class="cases">{cases}<li class="cases-link"><a class="link" href="{svc_url(L, SERVICES[4])}">S5 · {E(SERVICES[4][lang]["title"])} · {E(SERVICES[4][lang]["price"])}</a></li></ul>
{calc(L)}
</div>
</div></section>

<section id="{a["proc"]}" class="method" aria-labelledby="m-h"><div class="wrap">
<h2 id="m-h">{E(v["m_h"])}</h2>
<ol class="msteps">{msteps}</ol>
</div></section>

<section id="{a["svc"]}" class="prices" aria-labelledby="svc-h"><div class="wrap">
<div class="sec-head split"><h2 id="svc-h">{E(v["svc_h"])}</h2><p class="lede">{E(v["svc_lede"])}</p></div>
<div class="chips" role="group" aria-label="{E(v["stations"])}" data-filter>{chips}</div>
<ul class="price-list" data-list>{rows}</ul>
<div class="svc-foot"><p>{E(h["partner_note"])}</p><a class="link" href="{L["prefix"]}/{U["dir"]}/">{E(h["all"])}</a></div>
</div></section>

<section id="{a["pt"]}" class="partner dark" aria-labelledby="pt-h"><div class="wrap">
<p class="kicker">{E(v["pt_k"])}</p>
<h2 id="pt-h">{E(v["pt_h"])}</h2>
<div class="pt-grid">
<div><p class="lede">{E(v["pt_lede"])}</p><ul class="terms">{terms}</ul><a class="btn amber" href="{pt_mail}">{E(v["pt_cta"])}</a></div>
<ul class="pt-who">{who}</ul>
</div>
</div></section>

<section id="{a["smp"]}" class="samples" aria-labelledby="smp-h"><div class="wrap">
<div class="sec-head"><h2 id="smp-h">{E(h["smp_h"])}</h2><p class="lede">{E(v["smp_lede"])}</p></div>
<div class="win" data-tabs><div class="win-bar"><span></span><span></span><span></span><div class="tabs" role="tablist" aria-label="{E(h["smp_h"])}">{tabs}</div></div>{panels}</div>
</div></section>

<section id="{a["tool"]}" class="tools" aria-labelledby="tool-h" data-collapse="{E(v["tool_open"])}"><div class="wrap">
<div class="sec-head"><h2 id="tool-h">{E(h["tool_h"])}</h2><p class="lede">{E(h["tool_lede"])}</p></div>
{tool_html(L)}
</div></section>

<section id="{a["mk"]}" class="markets-sec dark" aria-labelledby="mk-h"><div class="wrap markets">
<div><h2 id="mk-h">{E(h["mk_h"])}</h2><p class="lede">{E(h["mk_lede"])}</p><ul class="mlist">{mlist}</ul></div>
{routes_svg(L)}
</div></section>

<section id="{a["bg"]}" class="founder" aria-labelledby="bg-h"><div class="wrap">
<p class="kicker">{E(v["bg_k"])}</p>
<div class="bg-grid{" has-photo" if photo else ""}">{founder_img}<h2 id="bg-h">{E(v["bg_h"])}</h2><div><p class="lede">{E(v["bg_p"])}</p><p><a class="link" href="{c["linkedin"]}" rel="me noopener">{E(h["bg_more"])}</a></p></div></div>
<ol class="timeline">{tl}</ol>
</div></section>

<section class="insights" aria-labelledby="ins-h"><div class="wrap">
<div class="sec-head split"><h2 id="ins-h">{E(h["ins_h"])}</h2><p><a class="link" href="{L["prefix"]}/insights/">{E(L["ins_all"])}</a></p></div>
<ul class="posts">{posts}</ul>
</div></section>

<section class="start" aria-labelledby="go-h"><div class="wrap">
<h2 id="go-h">{E(v["go_h"])}</h2>
<ol class="go">{go}</ol>
</div></section>

<section id="{a["con"]}" class="contact-sec dark" aria-labelledby="con-h"><div class="wrap contact">
<div><h2 id="con-h">{E(h["con_h"])}</h2><p class="lede">{E(h["con_lede"])}</p>
<ul class="lines">
<li><span class="k">{E(L["k_email"])}</span><a href="mailto:{c["email"]}">{c["email"]}</a></li>
{phone_li}
<li><span class="k">{E(L["k_li"])}</span><a href="{c["linkedin"]}" rel="me noopener">linkedin.com/in/shaya-ahmadi</a></li>
</ul></div>
<form class="inquiry" novalidate data-fs="{E(c["formspree_id"])}" data-to="{c["email"]}" data-subject="{E(f["subject"])}" data-msg-ok="{E(f["ok"])}" data-msg-mail="{E(f["mail"])}" data-msg-err="{E(f["err"])}" data-msg-sending="{E(f["sending"])}">
<div class="row2">
<div class="field"><label for="f-name">{E(f["name"])}</label><input id="f-name" name="name" data-label="{E(f["name"])}" autocomplete="name" required></div>
<div class="field"><label for="f-company">{E(f["company"])}</label><input id="f-company" name="company" data-label="{E(f["company"])}" autocomplete="organization" required></div>
</div>
<div class="row2">
<div class="field"><label for="f-email">{E(f["email"])}</label><input id="f-email" name="email" data-label="{E(f["email"])}" type="email" autocomplete="email" spellcheck="false" required></div>
<div class="field"><label for="f-phone">{E(f["phone"])} <span class="opt">{E(f["opt"])}</span></label><input id="f-phone" name="phone" data-label="{E(f["phone"])}" type="tel" autocomplete="tel"></div>
</div>
<div class="field"><label for="f-topic">{E(f["topic"])}</label><select id="f-topic" name="topic" data-label="{E(f["topic"])}">{topics}</select></div>
<div class="field"><label for="f-msg">{E(f["message"])}</label><textarea id="f-msg" name="message" required></textarea></div>
<div class="hp" aria-hidden="true"><label>{E(f["hp"])}<input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
<label class="check"><input type="checkbox" name="privacy" required><span>{f["consent"]}</span></label>
<button class="btn" type="submit">{E(f["submit"])}</button>
{"" if c["formspree_id"] else f'<p class="form-note">{E(f["note_mail"])}</p>'}
<p class="form-status" role="status" aria-live="polite"></p>
</form>
</div></section>
{actionbar}'''

    def svc_index(L):
        lang = L["lang"]; U = SVC_UI[lang]; h = H[lang]; v = V3[lang]; a = A[lang]
        blocks = ""
        for p in PRACTICES:
            items = "".join(f'<li><a href="{svc_url(L, SERVICES[i])}"><span class="code">S{i + 1}</span><span class="nm">{E(SERVICES[i][lang]["title"])}</span><span class="ds">{E(SERVICES[i][lang]["desc"])}</span><span class="mt"><span>{E(SERVICES[i][lang]["time"])}</span><strong class="num">{E(SERVICES[i][lang]["price"])}</strong></span></a></li>'
                            for i in p["svc"] if practice_of(i) is p)
            if items:
                blocks += f'<div class="idx-block"><div class="idx-head"><div class="idx-art">{art(p["art"])}</div><div><h2>{E(p[lang][0])}</h2><p>{E(p[lang][2])}</p></div></div><ul class="svc-cards">{items}</ul></div>'
        return f'''<section class="page-head"><div class="wrap"><div class="sec-head"><h1>{E(U["idx_h"])}</h1><p class="lede">{E(h["svc_idx_lede"])} {E(L["pkg_lede"].split(". ", 1)[-1])}</p></div>
{blocks}
<div class="intro-card"><div><h2 class="h3">{E(v["pt_h"])}</h2><p>{E(v["pt_lede"])}</p></div><a class="btn amber" href="{L["prefix"]}/#{a["pt"]}">{E(v["pt_cta"])}</a></div>
</div></section>'''

    orig_svc_page = g["svc_page"]
    def svc_page(L, S):
        body, ld = orig_svc_page(L, S)
        i = SERVICES.index(S); p = practice_of(i); lang = L["lang"]
        tag = f'<p class="svc-tag"><span class="code">S{i + 1}</span><a href="{L["prefix"]}/#{A[lang]["pr"]}-{p["id"]}">{E(p[lang][0])}</a></p>'
        body = body.replace('<h1>', tag + '<h1>', 1)
        return body, ld

    g.update(head=head, header=header, footer=footer, home=home, svc_index=svc_index, svc_page=svc_page)
