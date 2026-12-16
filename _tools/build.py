#!/usr/bin/env python3
"""Static site generator for shaya-tech.com (no dependencies).

Edit CONFIG and the content dicts below, then run:  python3 _tools/build.py
Pages are written next to this file (GitHub Pages serves the repo root).
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from services_content import SERVICES, SVC_UI

CONFIG = {
    "domain": "https://shaya-tech.com",
    "email": "info@shaya-tech.com",
    "phone": "+39 351 558 1732",
    "phone_href": "+393515581732",
    "linkedin": "https://www.linkedin.com/in/shaya-ahmadi",
    "linkedin_company": "https://www.linkedin.com/company/shaya-tech-consulting/",
    "youtube": "https://www.youtube.com/@shaya-tech",
    "x": "https://x.com/ShayaTechIT",
    "tiktok": "https://www.tiktok.com/@shayatech.it",
    "owner": "Shaya Ahmadi",
    "vat": "03323170609",
    "vat_eu": "IT03323170609",
    # Contact form relay: Formspree form id (the part after formspree.io/f/). Empty = the form
    # opens the visitor's mail app instead. Activate only with Shaya's approval.
    "formspree_id": "",  # Formspree form xgayajak exists but is disabled until its DPA is resolved
    # Public phone number on the site: pending Shaya's final confirmation.
    "show_phone": True,
    # Cookieless statistics (Cloudflare Web Analytics token). Empty = no analytics script.
    "cf_analytics_token": "366bf67247f04cb5ac6368e2b049fa11",
    # Google Search Console HTML-tag verification code. Empty = no tag.
    "gsc_verification": "",
    "updated": "2026-12-16",
    "year": "2026",
}
E = html.escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root (this file lives in _tools/)

MARK = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M47 14H23a9 9 0 0 0-9 9v0a9 9 0 0 0 9 9h18a9 9 0 0 1 9 9v0a9 9 0 0 1-9 9H17" '
        'fill="none" stroke="{route}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="48" cy="14" r="6.5" fill="#E9B92E"/>'
        '<rect x="9" y="43" width="14" height="14" rx="2" fill="{ink}"/></svg>')

# ---------------------------------------------------------------- content
IT = {
    "lang": "it", "locale": "it_IT", "prefix": "", "other_prefix": "/en", "other_label": "English", "other_lang": "en",
    "skip": "Vai al contenuto", "menu": "Menu",
    "nav": [("Servizi", "/#servizi"), ("Come lavoro", "/#metodo"), ("Insights", "/insights/"), ("Contatti", "/#contatti")],
    "cta": "Descrivi la tua esigenza",
    "home_title": "Shaya-Tech | Consulenza tecnica e digitale per le imprese",
    "home_desc": "Consulenza tecnica e digitale, sviluppo commerciale B2B e supporto allo sviluppo internazionale per piccole e medie imprese.",
    "h1": "Consulenza tecnica e digitale per imprese che vogliono crescere.",
    "lede": "Shaya-Tech aiuta le aziende a chiarire di cosa hanno bisogno, a scegliere soluzioni tecnologiche adatte, a trovare e confrontare fornitori e a cercare nuove opportunità commerciali, in Italia e all'estero. Un solo referente, dal primo confronto all'avvio del lavoro.",
    "cta2": "Come lavoro",
    "schem": {"you": "La tua azienda", "you_s": "esigenza o obiettivo", "me_s": "analisi e coordinamento",
              "a": "Soluzione tecnica", "b": "Professionista partner", "c": "Nuovo cliente o mercato",
              "aria": "Schema: la tua azienda si rivolge a Shaya-Tech, che analizza l'esigenza e la collega a una soluzione tecnica, a un professionista partner o a un nuovo cliente o mercato."},
    "svc_h": "Servizi", "svc_lede": "Alcuni servizi sono svolti direttamente da Shaya-Tech. Per le competenze specialistiche intervengono professionisti e aziende indipendenti. La differenza è indicata qui sotto.",
    "direct_t": "Svolti da Shaya-Tech", "direct_n": "Consulenza erogata direttamente da Shaya Ahmadi.",
    "direct": [
        ("Analisi tecnica e digitale", "Valutazione di sito, strumenti e processi digitali dell'azienda. Il risultato è un quadro chiaro di priorità e requisiti, scritto in modo comprensibile."),
        ("Definizione del progetto", "Un'esigenza diventa un brief preciso: obiettivi, funzioni, vincoli e tempi. Così le offerte di fornitori diversi si possono confrontare sulla stessa base."),
        ("Sviluppo commerciale B2B", "Ricerca di mercato, individuazione di potenziali clienti, fornitori e partner, e presentazioni mirate tra aziende quando c'è un interesse reale da entrambe le parti."),
        ("Sviluppo internazionale", "Supporto alle aziende che cercano fornitori, acquirenti o partner in altri paesi, e alle aziende estere interessate al mercato italiano."),
        ("Coordinamento con professionisti", "Quando servono competenze specialistiche, Shaya-Tech individua professionisti adatti e, se concordato, resta il punto di riferimento durante l'avvio."),
    ],
    "pkg_h": "Servizi a pacchetto", "pkg_lede": "Interventi con contenuto e tempi definiti, svolti direttamente da Shaya-Tech. I prezzi sono indicativi «a partire da» e vengono confermati in una proposta scritta dopo aver capito il caso. Prezzi IVA esclusa se dovuta.",
    "pkgs": [
        ("Check-up del sito e delle richieste di preventivo", "Analisi del sito (mobile, velocità, SEO di base) e del percorso con cui arrivano contatti e richieste. Report con 10 interventi prioritari.", "3 giorni lavorativi", "da 290 €"),
        ("Brief di progetto e confronto preventivi", "Il brief scritto del nuovo sito, e-commerce o gestionale, più una griglia per confrontare fino a 3 preventivi sulla stessa base.", "3 giorni lavorativi", "da 390 €"),
        ("Ricerca fornitori", "Shortlist di 5–10 fornitori italiani o europei per un prodotto o un componente, con fonti pubbliche e criteri di confronto.", "5 giorni lavorativi", "da 490 €"),
        ("Ricerca distributori e partner esteri", "Elenco motivato di 10–15 potenziali distributori o partner in un paese obiettivo, con fonti verificabili.", "5 giorni lavorativi", "da 590 €"),
        ("Piccole automazioni con AI", "Per esempio smistamento delle richieste, bozze di risposta o estrazione dati da PDF e ordini, con gli strumenti che l'azienda già usa.", "da 5 giorni lavorativi", "da 490 €"),
        ("Contenuti B2B per LinkedIn", "8 post in italiano e inglese e 2 brevi video al mese sui temi del settore dell'azienda.", "mensile", "da 450 €/mese"),
        ("Revisione documentazione tecnica e fornitori", "Certificati materiale, rapporti dimensionali, offerte tecniche e documenti dei fornitori controllati a distanza rispetto al disegno. Non è un'ispezione ufficiale né una certificazione.", "3 giorni lavorativi", "da 190 €"),
    ],
    "pkg_cta": "Chiedi una proposta",
    "partner_t": "Svolti da partner indipendenti", "partner_n": "Professionisti e agenzie scelti per il singolo progetto.",
    "partner": [
        ("Siti web ed e-commerce", "Progettazione, sviluppo e manutenzione."),
        ("Marketing digitale e SEO", "Visibilità nei motori di ricerca, campagne e contenuti."),
        ("Software e automazioni", "Strumenti su misura e integrazioni tra sistemi."),
        ("Altri servizi specialistici", "Secondo le esigenze del progetto."),
    ],
    "disclosure": "Il partner presenta la propria offerta, firma il contratto direttamente con il cliente ed è responsabile del lavoro che svolge.",
    "proc_h": "Come lavoro", "proc_lede": "Quattro passaggi, dal primo messaggio all'avvio del lavoro.",
    "steps": [
        ("Primo contatto", "Descrivi la tua esigenza con il modulo o via email. Ricevi una risposta con le domande utili a capire il caso."),
        ("Analisi", "Si chiariscono obiettivi, vincoli e priorità. Se serve, si esaminano sito, strumenti o mercato di riferimento."),
        ("Proposta", "Ricevi una proposta di lavoro diretto oppure la presentazione di uno o più partner adatti, con il ruolo di ciascuno indicato chiaramente."),
        ("Avvio", "Se lo desideri, Shaya-Tech resta il punto di riferimento durante l'avvio. Il lavoro specialistico resta responsabilità di chi lo svolge."),
    ],
    "who_h": "A chi mi rivolgo",
    "who": ["Piccole e medie imprese, in particolare industriali e manifatturiere",
            "Aziende che devono rinnovare il sito o gli strumenti digitali e non sanno da dove partire",
            "Aziende che cercano nuovi clienti, fornitori o partner, anche all'estero",
            "Aziende estere interessate a fornitori o partner italiani"],
    "about_h": "Chi è Shaya-Tech",
    "about": ["Shaya-Tech è l'attività professionale di Shaya Ahmadi, consulente in servizi tecnici e digitali con partita IVA in Italia. L'attività è stata avviata di recente.",
              "Sono ingegnere meccanico e ho lavorato 8 anni nell'industria manifatturiera: controllo qualità e ispezione, progettazione meccanica e, per tre anni, responsabile di produzione. È l'esperienza che porto nella ricerca e nel confronto dei fornitori.",
              "Lavoro come consulente indipendente. Non rappresento un unico fornitore: per ogni progetto cerco la soluzione o il partner più adatto, e il mio ruolo è indicato chiaramente."],
    "about_link": "Profilo LinkedIn",
    "ins_h": "Insights", "ins_lede": "Note pratiche su tecnologia, digitale e sviluppo commerciale per le imprese.", "ins_all": "Tutti gli articoli",
    "ins_title": "Insights | Shaya-Tech", "ins_desc": "Articoli pratici di Shaya-Tech su tecnologia, digitale e sviluppo commerciale per le imprese.",
    "ins_empty": "Nuovi articoli in preparazione.",
    "con_h": "Descrivi la tua esigenza",
    "con_lede": "Bastano poche righe: cosa vuoi ottenere, entro quando e cosa hai già. Il primo confronto (20 minuti, in call o via email) è gratuito e senza impegno.",
    "k_email": "Email", "k_phone": "Telefono", "k_li": "LinkedIn",
    "f": {"name": "Nome e cognome", "company": "Azienda", "email": "Email", "phone": "Telefono", "opt": "(facoltativo)",
          "topic": "Argomento", "topics": ["Primo confronto gratuito (20 minuti)", "Ricerca fornitori o confronto offerte", "Consulenza tecnica o digitale", "Sito web o progetto digitale", "Nuovi clienti o mercati", "Fornitori o acquisti internazionali", "Altro"],
          "message": "Messaggio", "consent": "Ho letto l'<a href=\"/privacy.html\">informativa privacy</a>.", "submit": "Invia richiesta",
          "subject": "Richiesta dal sito", "ok": "Richiesta inviata. Riceverai una risposta all'indirizzo indicato.",
          "mail": "Si è aperto il tuo programma di posta con il messaggio già compilato: premi Invia per completare.",
          "err": "L'invio non è riuscito. Scrivi direttamente a info@shaya-tech.com.", "sending": "Invio in corso…",
          "hp": "Non compilare questo campo",
          "note_mail": "Premendo il pulsante si apre il tuo programma di posta con il messaggio già compilato. Se non si apre, scrivi direttamente a info@shaya-tech.com."},
    "foot_tag": "Consulenza tecnica e digitale per le imprese.",
    "foot_nav": "Sito", "foot_con": "Contatti",
    "legal": "Shaya-Tech di Shaya Ahmadi, libero professionista. Consulente in servizi tecnici e digitali. Partita IVA {vat}.",
    "privacy_label": "Privacy",
    "privacy_title": "Informativa privacy | Shaya-Tech", "privacy_desc": "Come Shaya-Tech tratta i dati personali raccolti tramite il sito.",
    "nf_title": "Pagina non trovata | Shaya-Tech", "nf_h": "Questa pagina non esiste.", "nf_p": "Il link potrebbe essere vecchio o contenere un errore.", "nf_home": "Vai alla pagina iniziale",
    "read": "Leggi", "back": "Insights", "published": "Pubblicato il",
}
EN = {
    "lang": "en", "locale": "en_GB", "prefix": "/en", "other_prefix": "", "other_label": "Italiano", "other_lang": "it",
    "skip": "Skip to content", "menu": "Menu",
    "nav": [("Services", "/en/#services"), ("How I work", "/en/#process"), ("Insights", "/en/insights/"), ("Contact", "/en/#contact")],
    "cta": "Describe your project",
    "home_title": "Shaya-Tech | Technical and digital consulting for businesses",
    "home_desc": "Technical and digital consulting, B2B business development and international business support for small and mid-sized companies.",
    "h1": "Technical and digital consulting for companies that want to grow.",
    "lede": "Shaya-Tech helps companies clarify what they need, choose suitable technology, find and compare suppliers, and look for new business opportunities, in Italy and abroad. One point of contact from the first conversation to the start of work.",
    "cta2": "How I work",
    "schem": {"you": "Your company", "you_s": "need or goal", "me_s": "analysis and coordination",
              "a": "Technical solution", "b": "Partner professional", "c": "New customer or market",
              "aria": "Diagram: your company comes to Shaya-Tech, which analyses the need and connects it to a technical solution, a partner professional or a new customer or market."},
    "svc_h": "Services", "svc_lede": "Some services are delivered by Shaya-Tech directly. Specialist work is done by independent professionals and companies. Which is which is shown below.",
    "direct_t": "Delivered by Shaya-Tech", "direct_n": "Consulting provided directly by Shaya Ahmadi.",
    "direct": [
        ("Technical and digital review", "A review of the company's website, tools and digital processes. The result is a clear, readable list of priorities and requirements."),
        ("Project definition", "A need becomes a precise brief: goals, features, constraints and timing, so quotes from different suppliers can be compared on the same basis."),
        ("B2B business development", "Market research, identifying potential customers, suppliers and partners, and targeted introductions between companies when there is real interest on both sides."),
        ("International business development", "Support for companies looking for suppliers, buyers or partners in other countries, and for foreign companies interested in the Italian market."),
        ("Coordination with professionals", "When specialist skills are needed, Shaya-Tech finds suitable professionals and, if agreed, remains the point of contact while the work starts."),
    ],
    "pkg_h": "Fixed-scope services", "pkg_lede": "Defined scope and timing, delivered directly by Shaya-Tech. Prices are indicative starting prices and are confirmed in a written proposal once the case is clear. VAT excluded where applicable.",
    "pkgs": [
        ("Website and quote-request check-up", "Review of the website (mobile, speed, basic SEO) and of the path that brings contacts and quote requests. Report with 10 priority actions.", "3 working days", "from €290"),
        ("Project brief and quote comparison", "A written brief for the new website, e-shop or business system, plus a grid to compare up to 3 quotes on the same basis.", "3 working days", "from €390"),
        ("Supplier sourcing", "Shortlist of 5–10 Italian or European suppliers for a product or component, with public sources and comparison criteria.", "5 working days", "from €490"),
        ("Foreign distributor and partner research", "Reasoned list of 10–15 potential distributors or partners in a target country, with verifiable sources.", "5 working days", "from €590"),
        ("Small AI automations", "For example sorting incoming requests, draft replies or extracting data from PDFs and orders, using the tools the company already has.", "from 5 working days", "from €490"),
        ("B2B content for LinkedIn", "8 posts in Italian and English and 2 short videos per month on the company's industry topics.", "monthly", "from €450/month"),
        ("Technical documentation and supplier review", "Material certificates, dimensional reports, technical quotes and supplier documents checked remotely against the drawing. Not an official inspection or certification.", "3 working days", "from €190"),
    ],
    "pkg_cta": "Ask for a proposal",
    "partner_t": "Delivered by independent partners", "partner_n": "Professionals and agencies chosen for each project.",
    "partner": [
        ("Websites and e-commerce", "Design, development and maintenance."),
        ("Digital marketing and SEO", "Search visibility, campaigns and content."),
        ("Software and automation", "Custom tools and system integrations."),
        ("Other specialist services", "As each project requires."),
    ],
    "disclosure": "The partner makes its own offer, signs the contract directly with the client and is responsible for its work.",
    "proc_h": "How I work", "proc_lede": "Four steps from the first message to the start of work.",
    "steps": [
        ("First contact", "Describe your need using the form or by email. You get a reply with the questions needed to understand the case."),
        ("Analysis", "Goals, constraints and priorities are clarified. Where useful, the website, tools or target market are reviewed."),
        ("Proposal", "You receive a proposal for direct work, or an introduction to one or more suitable partners, with each party's role clearly stated."),
        ("Start", "If you wish, Shaya-Tech remains your point of contact while the work starts. Specialist work remains the responsibility of whoever delivers it."),
    ],
    "who_h": "Who this is for",
    "who": ["Small and mid-sized companies, especially in industry and manufacturing",
            "Companies that need to renew their website or digital tools and don't know where to start",
            "Companies looking for new customers, suppliers or partners, including abroad",
            "Foreign companies interested in Italian suppliers or partners"],
    "about_h": "About Shaya-Tech",
    "about": ["Shaya-Tech is the professional practice of Shaya Ahmadi, a consultant in technical and digital services registered for VAT in Italy. The practice was set up recently.",
              "I am a mechanical engineer with 8 years in manufacturing: quality control and inspection, mechanical design and, for three years, production management. That is the experience I bring to finding and comparing suppliers.",
              "I work as an independent consultant. I don't represent a single supplier: for each project I look for the most suitable solution or partner, and my role is clearly stated."],
    "about_link": "LinkedIn profile",
    "ins_h": "Insights", "ins_lede": "Practical notes on technology, digital and business development for companies.", "ins_all": "All articles",
    "ins_title": "Insights | Shaya-Tech", "ins_desc": "Practical articles from Shaya-Tech on technology, digital and business development for companies.",
    "ins_empty": "New articles are in preparation.",
    "con_h": "Describe your project",
    "con_lede": "A few lines are enough: what you want to achieve, by when, and what you already have. The first conversation (20 minutes, by call or email) is free and without obligation.",
    "k_email": "Email", "k_phone": "Phone", "k_li": "LinkedIn",
    "f": {"name": "Full name", "company": "Company", "email": "Email", "phone": "Phone", "opt": "(optional)",
          "topic": "Topic", "topics": ["Free first conversation (20 minutes)", "Supplier sourcing or quote comparison", "Technical or digital consulting", "Website or digital project", "New customers or markets", "International suppliers or sourcing", "Other"],
          "message": "Message", "consent": "I have read the <a href=\"/en/privacy.html\">privacy notice</a>.", "submit": "Send request",
          "subject": "Website enquiry", "ok": "Request sent. You will receive a reply at the address you gave.",
          "mail": "Your email app has opened with the message filled in: press Send to finish.",
          "err": "Sending failed. Please write to info@shaya-tech.com.", "sending": "Sending…",
          "hp": "Leave this field empty",
          "note_mail": "Pressing the button opens your email app with the message already filled in. If it does not open, write directly to info@shaya-tech.com."},
    "foot_tag": "Technical and digital consulting for businesses.",
    "foot_nav": "Site", "foot_con": "Contact",
    "legal": "Shaya-Tech by Shaya Ahmadi, self-employed professional (libero professionista). Consultant in technical and digital services. VAT no. {vat_eu}.",
    "privacy_label": "Privacy",
    "privacy_title": "Privacy notice | Shaya-Tech", "privacy_desc": "How Shaya-Tech processes personal data collected through this website.",
    "nf_title": "Page not found | Shaya-Tech", "nf_h": "This page doesn't exist.", "nf_p": "The link may be out of date or contain a typo.", "nf_home": "Go to the home page",
    "read": "Read", "back": "Insights", "published": "Published",
}
ANCHORS = {"it": {"svc": "servizi", "proc": "metodo", "con": "contatti"}, "en": {"svc": "services", "proc": "process", "con": "contact"}}

POSTS = [
    {
        "it": {"slug": "valutare-fornitore-industriale-rfq", "date": "2026-12-16", "date_h": "16 dicembre 2026",
               "title": "Come valutare un fornitore industriale e confrontare le offerte tecniche",
               "seo_title": "Valutare un fornitore industriale e confrontare le offerte",
               "desc": "Una richiesta d'offerta tecnica chiara, cinque controlli sul fornitore e una griglia di confronto: come scegliere un fornitore di componenti prima del primo ordine.",
               "body": """
<p>Trovare un fornitore di componenti o lavorazioni in Italia è relativamente facile. Capire quale offerta è davvero migliore è più difficile: prezzi diversi spesso nascondono tolleranze, materiali, controlli o tempi diversi. Questa nota raccoglie i passaggi che, nella pratica di produzione e controllo qualità, evitano la maggior parte delle sorprese.</p>
<h2>1. Una richiesta d'offerta che tutti leggono allo stesso modo</h2>
<p>Prima di cercare fornitori, prepara una richiesta d'offerta (RFQ) completa. Deve contenere:</p>
<ul>
<li>disegno con revisione, tolleranze e quote critiche indicate chiaramente;</li>
<li>materiale e norma di riferimento (per esempio EN 10025, EN 573), trattamenti termici e superficiali;</li>
<li>quantità per lotto, quantità annua stimata e frequenza degli ordini;</li>
<li>documenti richiesti alla consegna: certificato materiale 3.1 secondo EN 10204, rapporto dimensionale, eventuale primo campione;</li>
<li>imballo, resa (Incoterms) e data entro cui serve il primo lotto.</li>
</ul>
<p>Se un'informazione non è ancora decisa, scrivilo. Un fornitore serio preferisce una domanda aperta a un'ipotesi sbagliata.</p>
<h2>2. Cinque controlli sul fornitore</h2>
<p><strong>Processo e macchine.</strong> Il fornitore fa internamente la lavorazione principale o la affida a terzi? Chiedilo esplicitamente: cambia tempi, costi e responsabilità.</p>
<p><strong>Controllo qualità.</strong> Quali strumenti di misura usa, chi firma i rapporti, come gestisce una non conformità. Una certificazione ISO 9001 è utile, ma non sostituisce queste risposte.</p>
<p><strong>Capacità.</strong> Il volume che chiedi è una parte ragionevole della sua produzione? Un fornitore troppo piccolo o troppo grande rispetto all'ordine è un rischio per i tempi.</p>
<p><strong>Dati aziendali.</strong> Verifica ragione sociale, sede e attività su fonti pubbliche, per esempio la visura camerale. Bastano pochi minuti.</p>
<p><strong>Comunicazione.</strong> Tempi e qualità delle risposte durante l'offerta sono un buon indicatore di come andrà la fornitura.</p>
<h2>3. Una griglia di confronto, non solo il prezzo</h2>
<p>Metti le offerte in una tabella con le stesse righe per tutti: prezzo unitario per lotto, costo di attrezzature o programmazione, tempi del primo lotto e dei successivi, materiale e trattamenti offerti, documenti inclusi, resa e pagamento, eccezioni rispetto al disegno. Le eccezioni sono spesso la riga più importante.</p>
<h2>4. Prima dell'ordine di serie</h2>
<p>Per un componente nuovo conviene un primo lotto o un campione misurato rispetto alle quote critiche. Concorda prima i criteri di accettazione: chi misura, con quali strumenti, cosa succede se un pezzo è fuori tolleranza.</p>
<p>La ricerca e il confronto dei fornitori sono uno dei servizi che Shaya-Tech svolge direttamente: <a href="/servizi/ricerca-fornitori.html">ricerca fornitori</a>, oppure <a href="/#contatti">descrivi la tua esigenza</a>.</p>
"""},
        "en": {"slug": "evaluate-industrial-supplier-rfq", "date": "2026-12-16", "date_h": "16 December 2026",
               "title": "How to evaluate an industrial supplier and compare technical quotes",
               "seo_title": "Evaluate an industrial supplier and compare quotes",
               "desc": "A clear technical RFQ, five checks on the supplier and a comparison grid: how to choose a parts supplier in Italy before the first order.",
               "body": """
<p>Finding a supplier for parts or machining in Italy is relatively easy. Knowing which quote is actually better is harder: different prices often hide different tolerances, materials, inspection or lead times. This note collects the steps that, in production and quality-control practice, prevent most surprises.</p>
<h2>1. An RFQ everyone reads the same way</h2>
<p>Before looking for suppliers, prepare a complete request for quotation (RFQ). It should include:</p>
<ul>
<li>a drawing with its revision, tolerances and critical dimensions clearly marked;</li>
<li>material and reference standard (for example EN 10025, EN 573), heat and surface treatments;</li>
<li>batch quantity, estimated annual volume and order frequency;</li>
<li>documents required on delivery: EN 10204 3.1 material certificate, dimensional report, first article if needed;</li>
<li>packaging, delivery terms (Incoterms) and the date you need the first batch.</li>
</ul>
<p>If something is not decided yet, say so. A serious supplier prefers an open question to a wrong assumption.</p>
<h2>2. Five checks on the supplier</h2>
<p><strong>Process and machines.</strong> Does the supplier do the main operation in-house or subcontract it? Ask explicitly: it changes lead time, cost and responsibility.</p>
<p><strong>Quality control.</strong> Which measuring equipment they use, who signs the reports, how they handle a non-conformity. ISO 9001 helps, but does not replace these answers.</p>
<p><strong>Capacity.</strong> Is your volume a reasonable share of their output? A supplier much too small or too large for the order is a delivery risk.</p>
<p><strong>Company data.</strong> Check the legal name, address and activity on public sources, such as the Italian business register. It takes a few minutes.</p>
<p><strong>Communication.</strong> How quickly and clearly they answer during the quote is a good indicator of how supply will go.</p>
<h2>3. A comparison grid, not just price</h2>
<p>Put the quotes in a table with the same rows for everyone: unit price per batch, tooling or programming cost, lead time for the first and later batches, material and treatments offered, documents included, delivery and payment terms, exceptions to the drawing. Exceptions are often the most important row.</p>
<h2>4. Before series orders</h2>
<p>For a new part, a first batch or sample measured against the critical dimensions is worth it. Agree acceptance criteria first: who measures, with which equipment, and what happens if a part is out of tolerance.</p>
<p>Finding and comparing suppliers is one of the services Shaya-Tech delivers directly: <a href="/en/services/supplier-sourcing.html">supplier sourcing</a>, or <a href="/en/#contact">describe your need</a>.</p>
"""},
    },
    {
        "it": {"slug": "brief-sito-aziendale-preventivi", "date": "2026-12-12", "date_h": "12 dicembre 2026",
               "title": "Come scrivere un brief per il sito aziendale e confrontare i preventivi",
               "seo_title": "Brief del sito aziendale: confrontare i preventivi",
               "desc": "Una pagina, sei sezioni: come preparare un brief chiaro per il nuovo sito aziendale e confrontare offerte diverse sulla stessa base.",
               "body": """
<p>Chiedere tre preventivi per un nuovo sito e ricevere tre proposte impossibili da confrontare è un'esperienza comune. Una propone un sito di cinque pagine, un'altra un e-commerce, la terza un progetto di marketing. Spesso il motivo è semplice: la richiesta iniziale era troppo vaga.</p>
<p>Un brief è un documento breve che descrive cosa serve, prima di parlare di come farlo. Non serve essere tecnici: basta una pagina, divisa in sei sezioni.</p>
<h2>1. Obiettivo</h2>
<p>Una frase su cosa deve ottenere il sito. Per esempio: ricevere richieste di preventivo da aziende del settore, oppure presentare il catalogo ai distributori esteri. Un obiettivo chiaro orienta tutte le altre scelte.</p>
<h2>2. A chi si rivolge</h2>
<p>Chi deve trovare il sito e cosa cerca: clienti diretti, rivenditori, candidati, fornitori. Indica anche le lingue necessarie.</p>
<h2>3. Contenuti e pagine</h2>
<p>Elenca le pagine che immagini e chi fornirà testi e foto. Se i contenuti devono essere scritti da zero, dillo: cambia molto l'offerta.</p>
<h2>4. Funzioni</h2>
<p>Modulo di contatto, area riservata, catalogo, prenotazioni, integrazione con il gestionale. Separa ciò che è indispensabile da ciò che sarebbe utile.</p>
<h2>5. Vincoli</h2>
<p>Budget indicativo, data entro cui il sito deve essere online, sistemi già in uso, dominio e hosting esistenti. Un budget indicativo non è una debolezza: permette ai fornitori di proporre la soluzione adatta.</p>
<h2>6. Cosa chiedi nell'offerta</h2>
<p>Chiedi a tutti le stesse voci: costo di realizzazione, costi annuali (hosting, licenze, manutenzione), tempi, chi aggiorna i contenuti dopo la consegna, a chi appartengono dominio e accessi. Così le offerte diventano confrontabili.</p>
<h2>Prima di inviarlo</h2>
<p>Rileggi il brief come se fossi il fornitore: si capisce cosa va fatto? Se una sezione è incerta, scrivilo esplicitamente. Un'incertezza dichiarata è meglio di un'ipotesi sbagliata.</p>
<p>La definizione del progetto è uno dei servizi che Shaya-Tech svolge direttamente. Se vuoi preparare il brief insieme, <a href="/#contatti">descrivi la tua esigenza</a>.</p>
"""},
        "en": {"slug": "website-brief-compare-quotes", "date": "2026-12-12", "date_h": "12 December 2026",
               "title": "How to write a brief for your company website and compare quotes",
               "seo_title": "Company website brief: how to compare quotes",
               "desc": "One page, six sections: how to prepare a clear brief for a new company website and compare different offers on the same basis.",
               "body": """
<p>Asking for three quotes for a new website and getting back three proposals you can't compare is a common experience. One offers a five-page site, another an online shop, the third a marketing project. The reason is often simple: the original request was too vague.</p>
<p>A brief is a short document that describes what is needed before discussing how to build it. You don't need to be technical: one page, in six sections, is enough.</p>
<h2>1. Goal</h2>
<p>One sentence on what the site must achieve. For example: receive quote requests from companies in your sector, or present your catalogue to foreign distributors. A clear goal guides every other choice.</p>
<h2>2. Audience</h2>
<p>Who needs to find the site and what they are looking for: direct customers, resellers, job candidates, suppliers. Include the languages you need.</p>
<h2>3. Content and pages</h2>
<p>List the pages you have in mind and who will provide the text and photos. If content must be written from scratch, say so: it changes the offer a lot.</p>
<h2>4. Features</h2>
<p>Contact form, private area, catalogue, bookings, integration with your management software. Separate what is essential from what would be nice to have.</p>
<h2>5. Constraints</h2>
<p>An indicative budget, the date the site must be live, systems already in use, existing domain and hosting. An indicative budget is not a weakness: it lets suppliers propose the right solution.</p>
<h2>6. What to ask for in the offer</h2>
<p>Ask everyone for the same items: build cost, yearly costs (hosting, licences, maintenance), timing, who updates content after delivery, and who owns the domain and access credentials. That makes offers comparable.</p>
<h2>Before you send it</h2>
<p>Read the brief as if you were the supplier: is it clear what must be done? If a section is uncertain, say so explicitly. A stated uncertainty is better than a wrong assumption.</p>
<p>Project definition is one of the services Shaya-Tech delivers directly. If you'd like to prepare the brief together, <a href="/en/#contact">describe your project</a>.</p>
"""},
    },
    {
        "it": {"slug": "tre-segnali-sito-aziendale", "date": "2026-12-12", "date_h": "12 dicembre 2026",
               "title": "Tre segnali che il sito aziendale non porta contatti",
               "desc": "Tre controlli pratici, da fare in mezz'ora, per capire perché un sito aziendale riceve poche richieste.",
               "body": """
<p>Molte aziende hanno un sito curato ma ricevono poche richieste. Spesso il problema non è la grafica: sono tre aspetti pratici che si possono verificare in mezz'ora, senza strumenti a pagamento.</p>
<h2>1. Non è chiaro cosa fare</h2>
<p>Chi arriva sul sito deve capire in pochi secondi cosa offre l'azienda, a chi si rivolge e come chiedere informazioni. Se il contatto è solo un indirizzo email in fondo alla pagina, molti visitatori rinunciano.</p>
<p><strong>Verifica:</strong> apri la pagina iniziale dallo smartphone. Vedi un modo per contattare l'azienda senza scorrere? Un modulo breve, con pochi campi, è spesso più semplice di un indirizzo da copiare.</p>
<h2>2. Da smartphone è difficile da usare</h2>
<p>Testi troppo piccoli, menu che non si aprono, numeri di telefono che non si possono toccare per chiamare: sono ostacoli frequenti e facili da correggere.</p>
<p><strong>Verifica:</strong> prova a inviare una richiesta dal tuo telefono, dall'inizio alla fine, come farebbe un cliente.</p>
<h2>3. Nessuno misura cosa succede</h2>
<p>Senza dati non sai quante persone visitano il sito, da dove arrivano e quali pagine leggono. Google Search Console, gratuito, mostra per quali ricerche il sito compare. Esistono anche strumenti di statistica gratuiti che non usano cookie di profilazione.</p>
<p><strong>Verifica:</strong> chiedi a chi gestisce il sito se questi strumenti sono attivi e chi controlla i dati.</p>
<h2>Cosa fare adesso</h2>
<p>Annota cosa non funziona nei tre punti. Spesso le correzioni sono piccole. Se serve un intervento più ampio, un brief chiaro aiuta a confrontare i preventivi sulla stessa base.</p>
<p>Se vuoi, Shaya-Tech può fare questa verifica con te e, quando serve, presentarti professionisti adatti per l'intervento. <a href="/#contatti">Descrivi la tua esigenza</a>.</p>
"""},
        "en": {"slug": "three-signs-company-website", "date": "2026-12-12", "date_h": "12 December 2026",
               "title": "Three signs your company website isn't bringing in enquiries", "seo_title": "3 signs your website isn't bringing in enquiries",
               "desc": "Three practical checks, done in half an hour, to see why a company website gets few enquiries.",
               "body": """
<p>Many companies have a well-designed website but receive few enquiries. The problem is often not the design: it is three practical points you can check in half an hour, without paid tools.</p>
<h2>1. It isn't clear what to do</h2>
<p>Visitors need to understand within seconds what the company offers, who it is for and how to ask for information. If the only contact is an email address at the bottom of the page, many visitors give up.</p>
<p><strong>Check:</strong> open the home page on a smartphone. Can you see a way to contact the company without scrolling? A short form with a few fields is often easier than an address to copy.</p>
<h2>2. It is hard to use on a phone</h2>
<p>Tiny text, menus that don't open, phone numbers you can't tap to call: these are common obstacles and easy to fix.</p>
<p><strong>Check:</strong> try sending an enquiry from your own phone, start to finish, as a customer would.</p>
<h2>3. Nobody measures what happens</h2>
<p>Without data you don't know how many people visit, where they come from or which pages they read. Google Search Console, which is free, shows which searches the site appears in. There are also free statistics tools that don't use tracking cookies.</p>
<p><strong>Check:</strong> ask whoever manages the site whether these tools are active and who looks at the data.</p>
<h2>What to do now</h2>
<p>Write down what doesn't work on the three points. The fixes are often small. If a bigger project is needed, a clear brief helps you compare quotes on the same basis.</p>
<p>If you like, Shaya-Tech can run this check with you and, where needed, introduce suitable professionals to do the work. <a href="/en/#contact">Describe your project</a>.</p>
"""},
    },
]

PRIVACY = {
"it": """
<h1>Informativa privacy</h1>
<p class="muted">Ultimo aggiornamento: {updated_h}</p>
<p>Questa informativa spiega, ai sensi dell'art. 13 del Regolamento (UE) 2016/679 (GDPR), come vengono trattati i dati personali raccolti tramite il sito shaya-tech.com.</p>
<h2>Titolare del trattamento</h2>
<p>Shaya Ahmadi, titolare di Shaya-Tech, partita IVA {vat}. Contatto: <a href="mailto:{email}">{email}</a>.</p>
<h2>Quali dati</h2>
<table>
<tr><th>Dati</th><th>Finalità</th><th>Base giuridica</th></tr>
<tr><td>Nome, azienda, email, telefono e contenuto del messaggio inviati con il modulo o via email</td><td>Rispondere alla richiesta e svolgere attività precontrattuali</td><td>Esecuzione di misure precontrattuali su richiesta dell'interessato (art. 6.1.b GDPR)</td></tr>
<tr><td>Dati tecnici di navigazione (indirizzo IP, data e ora, browser) registrati dal servizio di hosting</td><td>Funzionamento e sicurezza del sito</td><td>Legittimo interesse (art. 6.1.f GDPR)</td></tr>
</table>
<p>Il conferimento dei dati è facoltativo, ma senza di essi non è possibile rispondere alla richiesta.</p>
<h2>A chi vengono comunicati</h2>
<p>I dati non vengono venduti né usati per pubblicità. Possono essere trattati dai fornitori tecnici necessari al funzionamento del sito:</p>
<ul>
<li>GitHub, Inc. (hosting del sito tramite GitHub Pages), con sede negli Stati Uniti;</li>
{form_processor}
{analytics_processor}
<li>il fornitore del servizio di posta elettronica di Shaya-Tech (Aruba S.p.A., Italia), per i messaggi ricevuti via email.</li>
</ul>
<p>Per i fornitori con sede fuori dall'Unione europea il trasferimento avviene sulla base delle garanzie previste dal GDPR, come l'EU-US Data Privacy Framework o le clausole contrattuali standard.</p>
<p>Se una richiesta riguarda un servizio svolto da un partner indipendente, i dati vengono condivisi con quel partner solo dopo averlo concordato con te.</p>
<h2>Per quanto tempo</h2>
<p>I dati delle richieste sono conservati per il tempo necessario a gestirle e all'eventuale rapporto professionale che ne deriva. Se non nasce un rapporto, sono cancellati entro 24 mesi dall'ultimo contatto, salvo obblighi di legge.</p>
<h2>Cookie e statistiche</h2>
<p>Il sito non usa cookie di profilazione né cookie pubblicitari. I caratteri tipografici sono ospitati sul sito stesso. {analytics_note}</p>
<h2>I tuoi diritti</h2>
<p>Puoi chiedere in ogni momento l'accesso ai tuoi dati, la rettifica, la cancellazione, la limitazione del trattamento, la portabilità e opporti al trattamento (artt. 15–22 GDPR), scrivendo a <a href="mailto:{email}">{email}</a>. Hai anche il diritto di proporre reclamo al Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it">garanteprivacy.it</a>).</p>
""",
"en": """
<h1>Privacy notice</h1>
<p class="muted">Last updated: {updated_h}</p>
<p>This notice explains, under Article 13 of Regulation (EU) 2016/679 (GDPR), how personal data collected through shaya-tech.com is processed.</p>
<h2>Data controller</h2>
<p>Shaya Ahmadi, owner of Shaya-Tech, VAT no. {vat_eu}. Contact: <a href="mailto:{email}">{email}</a>.</p>
<h2>What data</h2>
<table>
<tr><th>Data</th><th>Purpose</th><th>Legal basis</th></tr>
<tr><td>Name, company, email, phone and message content sent with the form or by email</td><td>Replying to the request and pre-contractual steps</td><td>Pre-contractual measures taken at the data subject's request (Art. 6(1)(b) GDPR)</td></tr>
<tr><td>Technical browsing data (IP address, date and time, browser) logged by the hosting provider</td><td>Operation and security of the site</td><td>Legitimate interest (Art. 6(1)(f) GDPR)</td></tr>
</table>
<p>Providing data is optional, but without it the request cannot be answered.</p>
<h2>Who receives it</h2>
<p>Data is not sold or used for advertising. It may be processed by the technical providers needed to run the site:</p>
<ul>
<li>GitHub, Inc. (site hosting via GitHub Pages), based in the United States;</li>
{form_processor}
{analytics_processor}
<li>Shaya-Tech's email provider (Aruba S.p.A., Italy), for messages received by email.</li>
</ul>
<p>For providers based outside the European Union, transfers rely on the safeguards provided by the GDPR, such as the EU-US Data Privacy Framework or standard contractual clauses.</p>
<p>If a request concerns a service delivered by an independent partner, your data is shared with that partner only after agreeing it with you.</p>
<h2>How long</h2>
<p>Request data is kept for as long as needed to handle the request and any professional relationship that follows. If no relationship follows, it is deleted within 24 months of the last contact, unless the law requires otherwise.</p>
<h2>Cookies and statistics</h2>
<p>The site uses no profiling or advertising cookies. Fonts are hosted on the site itself. {analytics_note}</p>
<h2>Your rights</h2>
<p>You can ask at any time for access to your data, rectification, erasure, restriction, portability, or object to processing (Articles 15–22 GDPR) by writing to <a href="mailto:{email}">{email}</a>. You also have the right to lodge a complaint with the Italian data protection authority, the Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it">garanteprivacy.it</a>).</p>
""",
}
PRIV_EXTRA = {
    "it": {"form": "<li>Formspree, Inc. (Stati Uniti), che riceve i messaggi del modulo di contatto e li inoltra all'email di Shaya-Tech. L'archivio dei messaggi presso Formspree è disattivato; il servizio può conservare registri tecnici (per esempio l'indirizzo IP) per sicurezza e prevenzione dello spam;</li>",
           "form_off": "<li>il tuo fornitore di posta elettronica, perché il modulo prepara un messaggio che invii dal tuo programma di posta;</li>",
           "an_proc": "<li>Cloudflare, Inc. (Stati Uniti), per le statistiche di visita aggregate, senza cookie;</li>",
           "an_on": "Le statistiche di visita sono raccolte con Cloudflare Web Analytics, che non usa cookie e non identifica i singoli visitatori.",
           "an_off": "Il sito non usa strumenti di statistica.", "upd": "12 dicembre 2026"},
    "en": {"form": "<li>Formspree, Inc. (United States), which receives contact form messages and forwards them to Shaya-Tech's email. Message archiving at Formspree is switched off; the service may keep technical logs (for example the IP address) for security and spam prevention;</li>",
           "form_off": "<li>your own email provider, because the form prepares a message that you send from your email app;</li>",
           "an_proc": "<li>Cloudflare, Inc. (United States), for aggregate visit statistics, without cookies;</li>",
           "an_on": "Visit statistics are collected with Cloudflare Web Analytics, which uses no cookies and does not identify individual visitors.",
           "an_off": "The site uses no statistics tools.", "upd": "12 December 2026"},
}

# ---------------------------------------------------------------- templates
def schematic(L):
    s = L["schem"]
    m = MARK.format(route="#0B7A6E", ink="#13243A").replace('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false">', '').replace('</svg>', '')
    h = f'''<svg class="h-only" viewBox="-30 50 590 280" role="img" aria-label="{E(s['aria'])}">
<path class="route draw" style="--len:170" d="M58 190H218"/>
<path class="route draw d2" style="--len:330" d="M296 190H312a22 22 0 0 0 22-22V112a22 22 0 0 1 22-22H526"/>
<path class="route ext pop p2" d="M296 190H526"/>
<path class="route draw d4" style="--len:330" d="M296 190H312a22 22 0 0 1 22 22V268a22 22 0 0 0 22 22H526"/>
<rect x="32" y="177" width="26" height="26" rx="3" fill="#13243A"/>
<text class="lbl" x="45" y="232" text-anchor="middle">{E(s['you'])}</text><text class="sub" x="45" y="250" text-anchor="middle">{E(s['you_s'])}</text>
<g transform="translate(222 160) scale(.95)">{m}</g>
<text class="lbl" x="252" y="246" text-anchor="middle">Shaya-Tech</text><text class="sub" x="252" y="264" text-anchor="middle">{E(s['me_s'])}</text>
<circle class="pop p1" cx="532" cy="90" r="8" fill="#E9B92E"/><circle class="pop p2" cx="532" cy="190" r="8" fill="#E9B92E"/><circle class="pop p3" cx="532" cy="290" r="8" fill="#E9B92E"/>
<text class="lbl pop p1" x="540" y="72" text-anchor="end">{E(s['a'])}</text>
<text class="lbl pop p2" x="540" y="172" text-anchor="end">{E(s['b'])}</text>
<text class="lbl pop p3" x="540" y="272" text-anchor="end">{E(s['c'])}</text>
</svg>'''
    def two(t, x, y):
        w = t.split(' ')
        if len(t) <= 14: return f'<text class="lbl" x="{x}" y="{y}" text-anchor="middle">{E(t)}</text>'
        k = (len(w) + 1) // 2
        return f'<text class="lbl" x="{x}" y="{y}" text-anchor="middle"><tspan x="{x}">{E(" ".join(w[:k]))}</tspan><tspan x="{x}" dy="18">{E(" ".join(w[k:]))}</tspan></text>'
    v = f'''<svg class="v-only" viewBox="0 0 340 440" role="img" aria-label="{E(s['aria'])}">
<path class="route" d="M170 58V118"/>
<path class="route" d="M170 196V250a20 20 0 0 1-20 20H76a20 20 0 0 0-20 20V340"/>
<path class="route ext" d="M170 196V340"/>
<path class="route" d="M170 196V250a20 20 0 0 0 20 20H264a20 20 0 0 1 20 20V340"/>
<rect x="157" y="20" width="26" height="26" rx="3" fill="#13243A"/>
<text class="lbl" x="196" y="32">{E(s['you'])}</text><text class="sub" x="196" y="48">{E(s['you_s'])}</text>
<g transform="translate(140 122) scale(.9)">{m}</g>
<text class="lbl" x="206" y="152">Shaya-Tech</text><text class="sub" x="206" y="170">{E(s['me_s'])}</text>
<circle cx="56" cy="348" r="8" fill="#E9B92E"/><circle cx="170" cy="348" r="8" fill="#E9B92E"/><circle cx="284" cy="348" r="8" fill="#E9B92E"/>
{two(s['a'],56,382)}{two(s['b'],170,382)}{two(s['c'],284,382)}
</svg>'''
    return f'<figure class="schematic" style="margin:0">{h}{v}</figure>'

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
        '<meta name="theme-color" content="#13243A">',
        '<link rel="preload" href="/assets/fonts/archivo-wdth.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="/assets/css/site.css">',
        f'<meta property="og:type" content="website"><meta property="og:site_name" content="Shaya-Tech"><meta property="og:locale" content="{L["locale"]}">',
        f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{c["domain"]}/assets/img/og-image.png"><meta name="twitter:card" content="summary_large_image">',
    ]
    if c["gsc_verification"]:
        tags.append(f'<meta name="google-site-verification" content="{E(c["gsc_verification"])}">')
    return "\n".join(tags) + extra

def header(L, current=None, alt_path="/"):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if current == h else ""}>{E(t)}</a>' for t, h in L["nav"])
    home = L["prefix"] + "/"
    return f'''<a class="skip" href="#main">{E(L["skip"])}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{home}" aria-label="Shaya-Tech">{MARK.format(route="#0B7A6E", ink="#13243A")}<span>Shaya-Tech</span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">{E(L["menu"])}</button>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="lang" href="{alt_path}" hreflang="{L["other_lang"]}" lang="{L["other_lang"]}">{E(L["other_label"])}</a><a class="btn" href="{L["prefix"]}/#{ANCHORS[L["lang"]]["con"]}">{E(L["cta"])}</a></nav>
</div></header>'''

def cf_beacon():
    # Cloudflare Web Analytics: cookieless, no DNS change (JS snippet). Empty token = nothing loaded.
    t = CONFIG["cf_analytics_token"]
    return (f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{E(t)}"}}\'></script>') if t else ""

def footer(L):
    c = CONFIG
    nav = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for t, h in L["nav"])
    legal = L["legal"].format(vat=c["vat"], vat_eu=c["vat_eu"])
    phone = f'<li><a href="tel:{c["phone_href"]}">{c["phone"]}</a></li>' if c["show_phone"] else ""
    return f'''<footer class="site-foot"><div class="wrap">
<div class="foot-grid">
<div><a class="brand" href="{L["prefix"]}/">{MARK.format(route="#3FB8A8", ink="#F4F6F5")}<span>Shaya-Tech</span></a><p>{E(L["foot_tag"])}</p></div>
<div><p><strong>{E(L["foot_nav"])}</strong></p><ul class="foot-list">{nav}<li><a href="{L["prefix"]}/privacy.html">{E(L["privacy_label"])}</a></li></ul></div>
<div><p><strong>{E(L["foot_con"])}</strong></p><ul class="foot-list"><li><a href="mailto:{c["email"]}">{c["email"]}</a></li>{phone}<li><a href="{c["linkedin"]}" rel="me noopener">LinkedIn</a></li><li><a href="{c["linkedin_company"]}" rel="me noopener">LinkedIn (Shaya-Tech)</a></li><li><a href="{c["youtube"]}" rel="me noopener">YouTube</a></li><li><a href="{c["x"]}" rel="me noopener">X</a></li><li><a href="{c["tiktok"]}" rel="me noopener">TikTok</a></li></ul></div>
</div>
<div class="legal"><p>{E(legal)}</p><p>© {c["year"]} Shaya-Tech</p></div>
</div></footer>
<script src="/assets/js/site.js" defer></script>
{cf_beacon()}'''

def page(L, title, desc, path, alt_path, body, current=None, extra_head=""):
    return f'''<!doctype html>
<html lang="{L["lang"]}">
<head>
{head(L, title, desc, path, alt_path, extra_head)}
</head>
<body>
{header(L, current, alt_path)}
<main id="main">
{body}
</main>
{footer(L)}
</body>
</html>
'''

def jsonld(L):
    c = CONFIG
    d = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Shaya-Tech",
         "url": c["domain"] + L["prefix"] + "/", "email": c["email"], **({"telephone": c["phone"]} if c["show_phone"] else {}), "vatID": c["vat_eu"],
         "logo": c["domain"] + "/assets/img/apple-touch-icon.png", "image": c["domain"] + "/assets/img/og-image.png",
         "description": L["home_desc"], "areaServed": ["IT", "EU"],
         "founder": {"@type": "Person", "name": c["owner"], "sameAs": [c["linkedin"]]}, "sameAs": [c["linkedin_company"], c["youtube"], c["x"], c["tiktok"]]}
    return f'\n<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'

def home(L):
    a = ANCHORS[L["lang"]]; c = CONFIG; f = L["f"]
    direct = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in L["direct"])
    U = SVC_UI[L["lang"]]
    pkgs = "".join(f'<li class="pkg"><h3><a href="{L["prefix"]}/{U["dir"]}/{S[L["lang"]]["slug"]}.html">{E(t)}</a></h3><p>{E(d)}</p><p class="pkg-meta"><span>{E(tm)}</span><strong>{E(pr)}</strong></p></li>' for (t, d, tm, pr), S in zip(L["pkgs"], SERVICES))
    partner = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in L["partner"])
    steps = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in L["steps"])
    who = "".join(f"<li>{E(x)}</li>" for x in L["who"])
    about = "".join(f"<p>{E(x)}</p>" for x in L["about"])
    p = POSTS[0][L["lang"]]
    post_link = f'{L["prefix"]}/insights/{p["slug"]}.html'
    topics = "".join(f"<option>{E(t)}</option>" for t in f["topics"])
    phone_li = f'<li><span class="k">{E(L["k_phone"])}</span><a href="tel:{c["phone_href"]}">{c["phone"]}</a></li>' if c["show_phone"] else ""
    body = f'''
<section class="hero" aria-labelledby="h1" style="padding:0"><div class="wrap">
<div><h1 id="h1">{E(L["h1"])}</h1><p class="lede">{E(L["lede"])}</p>
<div class="actions"><a class="btn" href="#{a["con"]}">{E(L["cta"])}</a><a class="btn ghost" href="#{a["proc"]}">{E(L["cta2"])}</a></div></div>
{schematic(L)}
</div></section>

<section id="{a["svc"]}" aria-labelledby="svc-h"><div class="wrap">
<div class="section-head"><h2 id="svc-h">{E(L["svc_h"])}</h2><p class="lede">{E(L["svc_lede"])}</p></div>
<div class="services">
<div class="panel direct"><p class="panel-title">{E(L["direct_t"])}</p><p class="panel-note">{E(L["direct_n"])}</p><ul class="svc">{direct}</ul></div>
<div class="panel partner"><p class="panel-title">{E(L["partner_t"])}</p><p class="panel-note">{E(L["partner_n"])}</p><ul class="svc">{partner}</ul><p class="disclosure">{E(L["disclosure"])}</p></div>
</div></div></section>
<section class="pkgs-sec" aria-labelledby="pkg-h"><div class="wrap">
<div class="section-head"><h2 id="pkg-h">{E(L["pkg_h"])}</h2><p class="lede">{E(L["pkg_lede"])}</p></div>
<ul class="pkgs">{pkgs}</ul>
<p><a class="btn" href="#{a["con"]}">{E(L["pkg_cta"])}</a> <a class="btn ghost" href="{L["prefix"]}/{U["dir"]}/">{E(U["all"])}</a></p>
</div></section>

<section id="{a["proc"]}" aria-labelledby="proc-h"><div class="wrap">
<div class="section-head"><h2 id="proc-h">{E(L["proc_h"])}</h2><p class="lede">{E(L["proc_lede"])}</p></div>
<ol class="steps">{steps}</ol>
</div></section>

<section aria-labelledby="who-h"><div class="wrap two">
<div><h2 id="who-h">{E(L["who_h"])}</h2><ul class="ticks">{who}</ul></div>
<div><h2>{E(L["about_h"])}</h2>{about}<p><a href="{c["linkedin"]}" rel="me noopener">{E(L["about_link"])}</a></p></div>
</div></section>

<section aria-labelledby="ins-h"><div class="wrap">
<div class="section-head"><h2 id="ins-h">{E(L["ins_h"])}</h2><p class="lede">{E(L["ins_lede"])}</p></div>
<ul class="posts">{"".join(f'<li><a href="{L["prefix"]}/insights/{q[L["lang"]]["slug"]}.html">{E(q[L["lang"]]["title"])}</a><span class="meta">{E(q[L["lang"]]["date_h"])}</span></li>' for q in POSTS[:3])}</ul>
<p style="margin-top:20px"><a href="{L["prefix"]}/insights/">{E(L["ins_all"])}</a></p>
</div></section>

<section id="{a["con"]}" aria-labelledby="con-h"><div class="wrap contact">
<div><h2 id="con-h">{E(L["con_h"])}</h2><p class="lede">{E(L["con_lede"])}</p>
<ul class="direct-lines">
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
<div class="field"><label for="f-email">{E(f["email"])}</label><input id="f-email" name="email" data-label="{E(f["email"])}" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-phone">{E(f["phone"])} <span class="opt">{E(f["opt"])}</span></label><input id="f-phone" name="phone" data-label="{E(f["phone"])}" type="tel" autocomplete="tel"></div>
</div>
<div class="field"><label for="f-topic">{E(f["topic"])}</label><select id="f-topic" name="topic" data-label="{E(f["topic"])}">{topics}</select></div>
<div class="field"><label for="f-msg">{E(f["message"])}</label><textarea id="f-msg" name="message" required></textarea></div>
<div class="hp" aria-hidden="true"><label>{E(f["hp"])}<input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
<label class="check"><input type="checkbox" name="privacy" required><span>{f["consent"]}</span></label>
<button class="btn" type="submit">{E(f["submit"])}</button>
{"" if c["formspree_id"] else f'<p class="muted" style="font-size:.95rem;margin:10px 0 0">{E(f["note_mail"])}</p>'}
<p class="form-status" role="status" aria-live="polite"></p>
</form>
</div></section>'''
    return body

def insights_index(L):
    items = "".join(f'<li><a href="{L["prefix"]}/insights/{p[L["lang"]]["slug"]}.html">{E(p[L["lang"]]["title"])}</a><span class="meta">{E(p[L["lang"]]["date_h"])}</span></li>' for p in POSTS)
    return f'<section><div class="wrap"><div class="section-head"><h1>{E(L["ins_h"])}</h1><p class="lede">{E(L["ins_lede"])}</p></div><ul class="posts">{items}</ul></div></section>'

def post_page(L, p):
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "datePublished": p["date"], "inLanguage": L["lang"],
          "author": {"@type": "Person", "name": CONFIG["owner"]}, "publisher": {"@type": "Organization", "name": "Shaya-Tech"}}
    body = f'''<section><div class="wrap"><article class="post">
<p class="crumbs"><a href="{L["prefix"]}/insights/">{E(L["back"])}</a></p>
<h1>{E(p["title"])}</h1><p class="muted">{E(L["published"])} {E(p["date_h"])} · Shaya Ahmadi</p>
{p["body"]}
</article></div></section>'''
    return body, f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'

def privacy(L):
    c = CONFIG; x = PRIV_EXTRA[L["lang"]]
    txt = PRIVACY[L["lang"]].format(vat=c["vat"], vat_eu=c["vat_eu"], email=c["email"], updated_h=x["upd"],
                                    form_processor=x["form"] if c["formspree_id"] else x["form_off"],
                                    analytics_note=x["an_on"] if c["cf_analytics_token"] else x["an_off"],
                                    analytics_processor=x["an_proc"] if c["cf_analytics_token"] else "")
    return f'<section><div class="wrap doc">{txt}</div></section>'

def svc_index(L):
    U = SVC_UI[L["lang"]]
    items = "".join(f'<li class="pkg"><h2 style="font-size:1.15rem;margin:0 0 8px"><a href="{L["prefix"]}/{U["dir"]}/{S[L["lang"]]["slug"]}.html">{E(S[L["lang"]]["title"])}</a></h2><p>{E(S[L["lang"]]["desc"])}</p><p class="pkg-meta"><span>{E(S[L["lang"]]["time"])}</span><strong>{E(S[L["lang"]]["price"])}</strong></p></li>' for S in SERVICES)
    return f'<section><div class="wrap"><div class="section-head"><h1>{E(U["idx_h"])}</h1><p class="lede">{E(L["pkg_lede"])}</p></div><ul class="pkgs">{items}</ul><p><a class="btn" href="{L["prefix"]}/#{ANCHORS[L["lang"]]["con"]}">{E(U["cta"])}</a></p></div></section>'

def svc_page(L, S):
    U = SVC_UI[L["lang"]]; s = S[L["lang"]]; c = CONFIG
    url = c["domain"] + f'{L["prefix"]}/{U["dir"]}/{s["slug"]}.html'
    lst = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    faq = "".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in s["faq"])
    others = "".join(f'<li><a href="{L["prefix"]}/{U["dir"]}/{o[L["lang"]]["slug"]}.html">{E(o[L["lang"]]["title"])}</a></li>' for o in SERVICES if o is not S)
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["desc"], "url": url, "inLanguage": L["lang"],
           "serviceType": s["title"], "areaServed": ["IT", "EU"],
           "provider": {"@type": "ProfessionalService", "name": "Shaya-Tech", "url": c["domain"] + L["prefix"] + "/"},
           "offers": {"@type": "Offer", "priceCurrency": "EUR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": S["offer"], "priceCurrency": "EUR", "valueAddedTaxIncluded": False}}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Shaya-Tech", "item": c["domain"] + L["prefix"] + "/"},
              {"@type": "ListItem", "position": 2, "name": U["idx_h"], "item": c["domain"] + f'{L["prefix"]}/{U["dir"]}/'},
              {"@type": "ListItem", "position": 3, "name": s["title"], "item": url}]}]
    ex = s.get("example")
    ex_html = ""
    if ex:
        th = "".join(f"<th scope=\"col\">{E(h)}</th>" for h in ex["cols"])
        trs = "".join("<tr>" + "".join(f"<td>{E(v)}</td>" for v in r) + "</tr>" for r in ex["rows"])
        ex_html = f'<h2>{E(ex["h"])}</h2><p class="muted">{E(ex["note"])}</p><div class="table-wrap"><table class="example"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
    body = f'''<section><div class="wrap"><article class="post">
<p class="crumbs"><a href="{L["prefix"]}/{U["dir"]}/">{E(U["all"])}</a></p>
<h1>{E(s["title"])}</h1>
<p class="lede">{E(s["intro"])}</p>
<p class="pkg-meta"><span>{E(U["time"])}: {E(s["time"])}</span><strong>{E(U["price"])}: {E(s["price"])}</strong></p>
<h2>{E(U["who"])}</h2><ul class="ticks">{lst(s["who"])}</ul>
<h2>{E(U["gets"])}</h2><ul class="ticks">{lst(s["gets"])}</ul>
{ex_html}<h2>{E(U["steps"])}</h2><ol>{lst(s["steps"])}</ol>
<h2>{E(U["need"])}</h2><ul>{lst(s["need"])}</ul>
<p class="muted">{E(U["note"])}</p>
<p><a class="btn" href="{L["prefix"]}/#{ANCHORS[L["lang"]]["con"]}">{E(U["cta"])}</a></p>
<h2>{E(U["faq"])}</h2>{faq}
<h2>{E(U["other"])}</h2><ul>{others}</ul>
</article></div></section>'''
    return body, "".join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)

def write(rel, s):
    p = os.path.join(ROOT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

def build():
    urls = []
    for L, O in ((IT, EN), (EN, IT)):
        pre, opre = L["prefix"], O["prefix"]
        write(f"{pre}/index.html", page(L, L["home_title"], L["home_desc"], f"{pre}/", f"{opre}/", home(L), extra_head=jsonld(L)))
        write(f"{pre}/privacy.html", page(L, L["privacy_title"], L["privacy_desc"], f"{pre}/privacy.html", f"{opre}/privacy.html", privacy(L)))
        write(f"{pre}/insights/index.html", page(L, L["ins_title"], L["ins_desc"], f"{pre}/insights/", f"{opre}/insights/", insights_index(L), current=f"{pre}/insights/"))
        urls += [f"{pre}/", f"{pre}/privacy.html", f"{pre}/insights/"]
        U, OU = SVC_UI[L["lang"]], SVC_UI[O["lang"]]
        write(f"{pre}/{U['dir']}/index.html", page(L, U["idx_title"], U["idx_desc"], f"{pre}/{U['dir']}/", f"{opre}/{OU['dir']}/", svc_index(L)))
        urls.append(f"{pre}/{U['dir']}/")
        for S in SERVICES:
            path = f"{pre}/{U['dir']}/{S[L['lang']]['slug']}.html"
            body, ld = svc_page(L, S)
            write(path, page(L, S[L["lang"]]["seo"] + " | Shaya-Tech", S[L["lang"]]["desc"], path, f"{opre}/{OU['dir']}/{S[O['lang']]['slug']}.html", body, extra_head=ld))
            urls.append(path)
        for p in POSTS:
            me, other = p[L["lang"]], p[O["lang"]]
            body, ld = post_page(L, me)
            path = f"{pre}/insights/{me['slug']}.html"
            write(path, page(L, me.get("seo_title", me["title"]) + " | Shaya-Tech", me["desc"], path, f"{opre}/insights/{other['slug']}.html", body, current=f"{pre}/insights/", extra_head=ld))
            urls.append(path)
    nf = f'<section><div class="wrap"><h1>{E(IT["nf_h"])}</h1><p>{E(IT["nf_p"])}</p><p><a class="btn" href="/">{E(IT["nf_home"])}</a></p><p lang="en"><a href="/en/">{E(EN["nf_home"])} (English)</a></p></div></section>'
    write("/404.html", page(IT, IT["nf_title"], IT["nf_p"], "/404.html", "/en/", nf).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"'))
    write("/portfolio.html", '<!doctype html><html lang="it"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=/"><link rel="canonical" href="https://shaya-tech.com/"><meta name="robots" content="noindex"><title>Shaya-Tech</title></head><body><a href="/">Shaya-Tech</a></body></html>\n')
    sm = "".join(f"<url><loc>{CONFIG['domain']}{u}</loc><lastmod>{CONFIG['updated']}</lastmod></url>" for u in urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n")
    print("built", len(urls), "pages")

if __name__ == "__main__":
    build()
