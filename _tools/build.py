#!/usr/bin/env python3
"""Static site generator for shaya-tech.com (no dependencies).

Edit CONFIG and the content dicts below, then run:  python3 _tools/build.py
Pages are written next to this file (GitHub Pages serves the repo root).
"""
import sys, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from services_content import SERVICES, SVC_UI
import pilot_report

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

# ---------------------------------------------------------------- templates (Website 2.0, see _docs/DESIGN.md)
ICO = {
    "ok": '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.2 5 8.6l4.5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "chk": '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 2.6v4.2M6 9.1v.1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "no": '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.2 3.2l5.6 5.6M8.8 3.2 3.2 8.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "arrow": '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11m-4-4.5L15.5 10 11 14.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "tick": '<svg viewBox="0 0 18 18" aria-hidden="true"><circle cx="9" cy="9" r="8" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M5.5 9.2 8 11.6l4.5-5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

H = {
"it": {
    "home_title": "Shaya-Tech | Ricerca fornitori industriali e valutazione tecnica",
    "home_desc": "Ricerca e valutazione di fornitori industriali, revisione di documentazione tecnica e sviluppo commerciale B2B in Italia, in Europa e all'estero. Ingegnere meccanico con 8 anni in controllo qualità e produzione.",
    "h1": "Fornitori industriali scelti con il metodo del controllo qualità.",
    "lede": "Shaya-Tech trova, confronta e verifica fornitori e partner per imprese manifatturiere, in Italia, in Europa e sui mercati esteri. Lavoro su disegni, certificati e offerte reali e consegno documenti che l'ufficio acquisti può usare subito.",
    "cta2": "Esempi di consegna",
    "proof": ["Ingegnere meccanico", "8 anni tra qualità, ispezione e produzione", "Italiano, inglese"],
    "sheet": {"doc": "Valutazione fornitori", "rev": "Revisione", "rev_v": "B", "scope": "Pezzo", "scope_v": "Flangia S355, lotto 500",
              "cols": ["Fornitore", "Disegno rev. C", "Materiale", "Cert. 3.1", "Rapporto dim.", "Eccezioni"],
              "rows": [("A", ["ok", "ok", "chk", "ok", "chk"], ["confermato", "S355JR", "da chiedere", "6/6 quote", "1 tolleranza"]),
                       ("B", ["ok", "ok", "ok", "ok", "ok"], ["confermato", "S355JR", "incluso", "6/6 quote", "nessuna"]),
                       ("C", ["chk", "no", "no", "chk", "no"], ["rev. B", "S275", "non incluso", "4/6 quote", "3 tolleranze"])],
              "sum_k": "Indicazione", "sum": "B per l'ordine di prova; A dopo conferma del certificato.",
              "note": "Esempio con dati inventati, per mostrare il formato di lavoro.",
              "lbl": {"ok": "conforme", "chk": "da verificare", "no": "non conforme"}},
    "bg_h": "Otto anni in fabbrica, prima della consulenza.",
    "bg_p": "Ho imparato a leggere un fornitore dal lato di chi riceve i pezzi: misure, certificati, non conformità, tempi di consegna. Oggi uso la stessa disciplina per scegliere fornitori e partner per altre aziende.",
    "bg_more": "Profilo LinkedIn",
    "tl": [("2011–2016", "Laurea in ingegneria meccanica", "Formazione di base in progettazione, materiali e processi produttivi."),
           ("2016–2019", "Ingegnere meccanico, controllo qualità", "Controllo qualità, ispezione dei pezzi in ingresso e progettazione meccanica in un'azienda manifatturiera."),
           ("2019–2022", "Responsabile di produzione", "Promozione interna: pianificazione, fornitori, consegne e qualità del reparto."),
           ("2022–2023", "Ispettore controllo qualità", "Ispezione e documentazione di qualità per componenti meccanici."),
           ("Oggi", "Shaya-Tech, Cassino", "Consulente indipendente con partita IVA in Italia, attività avviata di recente.")],
    "svc_h": "Servizi con contenuto, tempi e prezzo chiari.",
    "svc_lede": "Svolti direttamente da Shaya-Tech. I prezzi sono «a partire da», IVA esclusa se dovuta, e vengono confermati in una proposta scritta dopo aver capito il caso.",
    "groups": [("Acquisti e qualità", "Per uffici acquisti, qualità e tecnici.", [2, 6, 1]),
               ("Mercati esteri", "Per produttori che cercano distributori, buyer o partner.", [3]),
               ("Digitale", "Per il sito e il lavoro d'ufficio, come supporto alle vendite.", [0, 4, 5])],
    "intro_h": "Presentazioni commerciali per produttori",
    "intro_p": "Presento buyer e distributori qualificati con un accordo scritto, non esclusivo: compenso solo sulle vendite effettivamente incassate, nessun costo fisso. Prezzi, contratto e consegne restano al produttore.",
    "intro_cta": "Parliamone",
    "partner_note": "Per lavori specialistici (siti, marketing, software) presento professionisti indipendenti: firmano il contratto con il cliente e sono responsabili del proprio lavoro.",
    "all": "Tutti i servizi",
    "smp_h": "Il lavoro consegnato, prima di comprarlo.",
    "smp_lede": "Quattro formati reali di consegna. I dati sono inventati; struttura, colonne e livello di dettaglio sono quelli che ricevi.",
    "smp_flag": "Dati inventati",
    "smp_more": "Dettagli del servizio",
    "tool_h": "Confronto offerte: lo strumento gratuito.",
    "tool_lede": "Inserisci fino a tre offerte per lo stesso pezzo. Lo strumento mette in evidenza le righe mancanti e il costo reale del lotto. Funziona nel browser: nessun dato viene inviato.",
    "steps_h": "Come si lavora insieme.",
    "steps": [("Descrivi il caso", "Poche righe, un disegno o un'offerta. Rispondo con le domande utili, entro un giorno lavorativo."),
              ("Proposta scritta", "Contenuto, tempi e prezzo confermati per iscritto prima di iniziare."),
              ("Consegna", "Report, tabella o shortlist nei tempi indicati, con le fonti verificabili."),
              ("Revisione", "Una chiamata per discutere i risultati e i passi successivi.")],
    "mk_h": "Italia ed Europa come base, i mercati esteri come obiettivo.",
    "mk_lede": "Fornitori e partner in Italia e in Europa; buyer, distributori e partner anche fuori dall'Europa.",
    "mk": [("Italia", "Ricerca e verifica di fornitori, documentazione in italiano."),
           ("Europa", "Fornitori alternativi, distributori e partner nei paesi UE."),
           ("Golfo e Turchia", "Buyer e distributori per macchinari e prodotti italiani."),
           ("Altri mercati", "Su richiesta, quando il caso è concreto e le fonti sono verificabili.")],
    "ins_h": "Note dal lavoro",
    "con_h": "Descrivi la tua esigenza.",
    "con_lede": "Cosa ti serve, entro quando e cosa hai già (disegno, offerta, elenco fornitori). Il primo confronto, 20 minuti in call o via email, è gratuito e senza impegno.",
    "foot_tag": "Ricerca fornitori industriali, valutazione tecnica e sviluppo commerciale B2B. Cassino, Italia.",
    "svc_idx_lede": "Sette servizi svolti direttamente da Shaya-Tech, con contenuto e tempi definiti.",
    "spec_k": {"time": "Consegna", "price": "Prezzo", "lang": "Lingue", "how": "Modalità"},
    "spec_v": {"lang": "Italiano, inglese", "how": "A distanza"},
    "spec_note": "Prezzo indicativo, IVA esclusa se dovuta; confermato in proposta scritta.",
    "read_time": "min di lettura",
    "tool": {"q": "Offerta", "name": "Fornitore", "price": "Prezzo unitario (€)", "qty": "Quantità del lotto", "tooling": "Attrezzature / programmazione (€)",
             "lead": "Consegna primo lotto (settimane)", "mat": "Materiale come da disegno", "cert": "Certificato 3.1 incluso", "dim": "Rapporto dimensionale incluso",
             "exc": "Eccezioni al disegno (numero)", "inc": "Resa (Incoterms)", "pay": "Pagamento",
             "yes": "Sì", "no": "No", "unk": "Non indicato", "inc_ph": "es. EXW, FCA, DAP…", "pay_ph": "es. 30 gg fine mese…",
             "h_row": "Riga", "total": "Costo del lotto", "per": "Costo reale al pezzo", "gaps": "Righe da chiarire", "none": "Nessuna riga mancante.",
             "sum_h": "Cosa chiedere prima di scegliere", "empty": "Compila almeno il prezzo di due offerte per vedere il confronto.",
             "print": "Stampa o salva in PDF", "demo": "Valori di esempio: sostituiscili con le tue offerte.", "reset": "Azzera", "help": "Vuoi un confronto completo, con la verifica dei documenti?",
             "gap_msg": {"mat": "conferma scritta del materiale", "cert": "il certificato 3.1", "dim": "il rapporto dimensionale", "exc": "le eccezioni al disegno", "inc": "la resa (Incoterms)", "pay": "le condizioni di pagamento", "lead": "i tempi del primo lotto"}},
},
"en": {
    "home_title": "Shaya-Tech | Industrial supplier sourcing and technical evaluation",
    "home_desc": "Industrial supplier sourcing and evaluation, technical document review and B2B business development in Italy, Europe and international markets. Mechanical engineer with 8 years in quality control and production.",
    "h1": "Industrial suppliers, checked the way a quality engineer would.",
    "lede": "Shaya-Tech finds, compares and checks suppliers and partners for manufacturers in Italy, across Europe and in international markets. I work from real drawings, certificates and quotes, and deliver documents your purchasing team can use straight away.",
    "cta2": "See a sample report",
    "proof": ["Mechanical engineer", "8 years in quality, inspection and production", "Italian, English"],
    "sheet": {"doc": "Supplier evaluation", "rev": "Revision", "rev_v": "B", "scope": "Part", "scope_v": "S355 flange, batch 500",
              "cols": ["Supplier", "Drawing rev. C", "Material", "3.1 cert.", "Dim. report", "Exceptions"],
              "rows": [("A", ["ok", "ok", "chk", "ok", "chk"], ["confirmed", "S355JR", "to request", "6/6 dims", "1 tolerance"]),
                       ("B", ["ok", "ok", "ok", "ok", "ok"], ["confirmed", "S355JR", "included", "6/6 dims", "none"]),
                       ("C", ["chk", "no", "no", "chk", "no"], ["rev. B", "S275", "not included", "4/6 dims", "3 tolerances"])],
              "sum_k": "Recommendation", "sum": "B for the trial order; A once the certificate is confirmed.",
              "note": "Example with invented data, to show the working format.",
              "lbl": {"ok": "compliant", "chk": "to check", "no": "non-compliant"}},
    "bg_h": "Eight years on the factory floor before consulting.",
    "bg_p": "I learned to read a supplier from the side of the person receiving the parts: measurements, certificates, non-conformities, lead times. Today I apply the same discipline to choosing suppliers and partners for other companies.",
    "bg_more": "LinkedIn profile",
    "tl": [("2011–2016", "Degree in mechanical engineering", "Grounding in design, materials and production processes."),
           ("2016–2019", "Mechanical engineer, quality control", "Quality control, incoming inspection and mechanical design at a manufacturer."),
           ("2019–2022", "Production manager", "Internal promotion: planning, suppliers, deliveries and quality for the department."),
           ("2022–2023", "Quality control inspector", "Inspection and quality documentation for mechanical components."),
           ("Today", "Shaya-Tech, Cassino", "Independent consultant registered for VAT in Italy; a recently started practice.")],
    "svc_h": "Services with clear scope, timing and price.",
    "svc_lede": "Delivered directly by Shaya-Tech. Prices are starting prices, VAT excluded where applicable, and are confirmed in a written proposal once the case is clear.",
    "groups": [("Purchasing and quality", "For purchasing, quality and engineering teams.", [2, 6, 1]),
               ("International markets", "For manufacturers looking for distributors, buyers or partners.", [3]),
               ("Digital", "For your website and office work, in support of sales.", [0, 4, 5])],
    "intro_h": "Business introductions for manufacturers",
    "intro_p": "I introduce qualified buyers and distributors under a written, non-exclusive agreement: commission only on sales actually collected, no fixed fee. Pricing, contracts and delivery stay with the manufacturer.",
    "intro_cta": "Let's talk",
    "partner_note": "For specialist work (websites, marketing, software) I introduce independent professionals: they sign the contract with the client and are responsible for their own work.",
    "all": "All services",
    "smp_h": "See the deliverable before you buy it.",
    "smp_lede": "Four real delivery formats. The data is invented; the structure, columns and level of detail are what you receive.",
    "smp_flag": "Invented data",
    "smp_more": "Service details",
    "tool_h": "Quote comparison: the free tool.",
    "tool_lede": "Enter up to three quotes for the same part. The tool highlights missing rows and the real cost of the batch. It runs in your browser: nothing is sent.",
    "steps_h": "How we work together.",
    "steps": [("Describe the case", "A few lines, a drawing or a quote. I reply with the questions that matter within one working day."),
              ("Written proposal", "Scope, timing and price confirmed in writing before work starts."),
              ("Delivery", "Report, table or shortlist on time, with verifiable sources."),
              ("Review", "A call to discuss the results and the next steps.")],
    "mk_h": "Italy and Europe as the base, international markets as the goal.",
    "mk_lede": "Suppliers and partners in Italy and Europe; buyers, distributors and partners beyond Europe too.",
    "mk": [("Italy", "Supplier search and checks, documents in Italian."),
           ("Europe", "Alternative suppliers, distributors and partners across the EU."),
           ("Gulf and Turkey", "Buyers and distributors for Italian machinery and products."),
           ("Other markets", "On request, when the case is concrete and sources are verifiable.")],
    "ins_h": "Notes from the work",
    "con_h": "Describe your need.",
    "con_lede": "What you need, by when, and what you already have (drawing, quote, supplier list). The first conversation, 20 minutes by call or email, is free and without obligation.",
    "foot_tag": "Industrial supplier sourcing, technical evaluation and B2B business development. Cassino, Italy.",
    "svc_idx_lede": "Seven services delivered directly by Shaya-Tech, with defined scope and timing.",
    "spec_k": {"time": "Delivery", "price": "Price", "lang": "Languages", "how": "Format"},
    "spec_v": {"lang": "English, Italian", "how": "Remote"},
    "spec_note": "Indicative price, VAT excluded where applicable; confirmed in a written proposal.",
    "read_time": "min read",
    "tool": {"q": "Quote", "name": "Supplier", "price": "Unit price (€)", "qty": "Batch quantity", "tooling": "Tooling / programming (€)",
             "lead": "First batch lead time (weeks)", "mat": "Material as per drawing", "cert": "3.1 certificate included", "dim": "Dimensional report included",
             "exc": "Exceptions to the drawing (number)", "inc": "Delivery terms (Incoterms)", "pay": "Payment terms",
             "yes": "Yes", "no": "No", "unk": "Not stated", "inc_ph": "e.g. EXW, FCA, DAP…", "pay_ph": "e.g. 30 days end of month…",
             "h_row": "Row", "total": "Batch cost", "per": "Real cost per part", "gaps": "Rows to clarify", "none": "No missing rows.",
             "sum_h": "What to ask before choosing", "empty": "Fill in the price of at least two quotes to see the comparison.",
             "print": "Print or save as PDF", "demo": "Example values: replace them with your own quotes.", "reset": "Reset", "help": "Want a full comparison, with the documents checked?",
             "gap_msg": {"mat": "written confirmation of the material", "cert": "the 3.1 certificate", "dim": "the dimensional report", "exc": "the exceptions to the drawing", "inc": "the delivery terms (Incoterms)", "pay": "the payment terms", "lead": "the first-batch lead time"}},
},
}
ANCHORS = {"it": {"svc": "servizi", "proc": "metodo", "con": "contatti", "smp": "esempi", "tool": "confronto-offerte", "bg": "profilo"},
           "en": {"svc": "services", "proc": "process", "con": "contact", "smp": "samples", "tool": "quote-comparison", "bg": "background"}}

# sample deliverables (S3, S7, S2, S4) — invented data, labelled as such
SAMPLES = {
"it": [
    ("s3", "Shortlist fornitori", 2, "Ricerca fornitori · formato della consegna", ["Fornitore", "Lavorazione interna", "Certificazioni dichiarate", "Lotto minimo", "Fonte", "Note per la RFQ"],
     [["Fornitore A", "Stampaggio e mescole interne", "ISO 9001", "1.000 pz", "Catalogo fiera", "Chiedere certificato 3.1 e tempi campionatura"],
      ["Fornitore B", "Lavorazione principale affidata a terzi", "ISO 9001, IATF 16949", "5.000 pz", "Sito ufficiale", "Verificare chi esegue il trattamento superficiale"],
      ["Fornitore C", "Tornitura e fresatura CNC interne", "ISO 9001, ISO 14001", "200 pz", "Registro imprese, sito", "Capacità adatta a lotti piccoli; chiedere strumenti di misura"]],
     "5–10 fornitori per shortlist, con fonti verificabili."),
    ("s7", "Report di revisione documenti", 6, "Revisione documentazione tecnica · formato del report", ["Documento", "Controllo", "Esito", "Azione suggerita"],
     [["Certificato materiale", "Norma e grado rispetto al disegno", "no|Grado diverso dal disegno", "Chiedere conferma scritta o certificato corretto"],
      ["Rapporto dimensionale", "Quote critiche misurate", "chk|2 di 6 quote critiche mancanti", "Richiedere le misure mancanti prima della spedizione"],
      ["Offerta tecnica", "Eccezioni al disegno", "chk|Planarità più ampia proposta", "Valutare con l'ufficio tecnico prima di accettare"],
      ["Dichiarazione di conformità", "Riferimenti e firma", "ok|Completa", "Nessuna"]],
     "Non è un'ispezione ufficiale né una certificazione."),
    ("s2", "Confronto preventivi", 1, "Brief e confronto preventivi · formato della griglia", ["Voce", "Offerta 1", "Offerta 2", "Offerta 3"],
     [["Ambito (pagine, funzioni)", "12 pagine, 2 lingue", "8 pagine, 1 lingua", "12 pagine, 2 lingue + catalogo"],
      ["Costo di realizzazione", "4.800 €", "2.900 €", "7.200 €"],
      ["Costi annuali", "360 €", "non indicati", "540 €"],
      ["Tempi", "8 settimane", "5 settimane", "12 settimane"],
      ["Proprietà di dominio e accessi", "cliente", "non indicata", "cliente"]],
     "Le righe sono le stesse per tutti: così i prezzi diventano confrontabili."),
    ("s4", "Distributori esteri", 3, "Ricerca distributori · formato dell'elenco", ["Azienda", "Paese", "Linee trattate", "Clienti tipo", "Assistenza tecnica", "Fonte"],
     [["Distributore 1", "Germania", "Pompe e valvole, marchi complementari", "Impianti industriali", "Sì, 4 tecnici", "Sito, registro imprese"],
      ["Distributore 2", "Spagna", "Componenti oleodinamici", "Costruttori di macchine", "Solo vendita", "Catalogo fiera"],
      ["Distributore 3", "Emirati Arabi", "Macchine per l'alimentare", "Industria alimentare", "Sì, officina propria", "Sito, elenco camera di commercio"]],
     "10–15 aziende per paese, con le ragioni della scelta.")],
"en": [
    ("s3", "Supplier shortlist", 2, "Supplier sourcing · delivery format", ["Supplier", "In-house process", "Stated certifications", "Minimum batch", "Source", "Notes for the RFQ"],
     [["Supplier A", "In-house moulding and compounds", "ISO 9001", "1,000 pcs", "Trade-fair catalogue", "Ask for 3.1 certificate and sampling lead time"],
      ["Supplier B", "Main operation subcontracted", "ISO 9001, IATF 16949", "5,000 pcs", "Official website", "Check who does the surface treatment"],
      ["Supplier C", "In-house CNC turning and milling", "ISO 9001, ISO 14001", "200 pcs", "Business register, website", "Capacity suits small batches; ask about measuring equipment"]],
     "5–10 suppliers per shortlist, with verifiable sources."),
    ("s7", "Document review report", 6, "Technical document review · report format", ["Document", "Check", "Finding", "Suggested action"],
     [["Material certificate", "Standard and grade vs drawing", "no|Grade differs from the drawing", "Ask for written confirmation or a corrected certificate"],
      ["Dimensional report", "Critical dimensions measured", "chk|2 of 6 critical dimensions missing", "Request the missing measurements before shipment"],
      ["Technical quote", "Exceptions to the drawing", "chk|Wider flatness tolerance proposed", "Review with engineering before accepting"],
      ["Declaration of conformity", "References and signature", "ok|Complete", "None"]],
     "Not an official inspection or certification."),
    ("s2", "Quote comparison", 1, "Brief and quote comparison · grid format", ["Item", "Quote 1", "Quote 2", "Quote 3"],
     [["Scope (pages, features)", "12 pages, 2 languages", "8 pages, 1 language", "12 pages, 2 languages + catalogue"],
      ["Build cost", "€4,800", "€2,900", "€7,200"],
      ["Yearly costs", "€360", "not stated", "€540"],
      ["Timing", "8 weeks", "5 weeks", "12 weeks"],
      ["Domain and access ownership", "client", "not stated", "client"]],
     "The same rows for everyone: that is what makes prices comparable."),
    ("s4", "Foreign distributors", 3, "Distributor research · list format", ["Company", "Country", "Lines carried", "Typical customers", "Technical service", "Source"],
     [["Distributor 1", "Germany", "Pumps and valves, complementary brands", "Process plants", "Yes, 4 technicians", "Website, business register"],
      ["Distributor 2", "Spain", "Hydraulic components", "Machine builders", "Sales only", "Trade-fair catalogue"],
      ["Distributor 3", "United Arab Emirates", "Food-processing machinery", "Food industry", "Yes, own workshop", "Website, chamber of commerce list"]],
     "10–15 companies per country, with the reasons for each choice.")],
}

def svc_url(L, S):
    U = SVC_UI[L["lang"]]
    return f'{L["prefix"]}/{U["dir"]}/{S[L["lang"]]["slug"]}.html'

def mk(kind, text, lbl):
    return f'<span class="mk {kind}"><i>{ICO[kind]}</i><span><span class="sr">{E(lbl[kind])}: </span>{E(text)}</span></span>'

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
        '<meta name="theme-color" content="#F2F4F5">',
        '<link rel="preload" href="/assets/fonts/archivo-wdth.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="/assets/css/site.css?v=2">',
        '<script>document.documentElement.classList.add("js")</script>',
        f'<meta property="og:type" content="website"><meta property="og:site_name" content="Shaya-Tech"><meta property="og:locale" content="{L["locale"]}">',
        f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{c["domain"]}/assets/img/og-image.png"><meta name="twitter:card" content="summary_large_image">',
    ]
    if c["gsc_verification"]:
        tags.append(f'<meta name="google-site-verification" content="{E(c["gsc_verification"])}">')
    return "\n".join(tags) + extra

def header(L, current=None, alt_path="/"):
    a = ANCHORS[L["lang"]]; pre = L["prefix"]
    U = SVC_UI[L["lang"]]
    nav = [(L["nav"][0][0], f"{pre}/{U['dir']}/"), (("Esempi" if L["lang"] == "it" else "Samples"), f"{pre}/#{a['smp']}"),
           (L["nav"][1][0], f"{pre}/#{a['proc']}"), (L["nav"][2][0], f"{pre}/insights/")]
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if current == h else ""}>{E(t)}</a>' for t, h in nav)
    return f'''<a class="skip" href="#main">{E(L["skip"])}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{pre}/" aria-label="Shaya-Tech, home">{MARK.format(route="#0B7A6E", ink="#10233F")}<span translate="no">Shaya-Tech</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{E(L["menu"])}</button>
<nav class="nav" id="nav" aria-label="{"Principale" if L["lang"] == "it" else "Main"}">{links}<a class="lang" href="{alt_path}" hreflang="{L["other_lang"]}" lang="{L["other_lang"]}">{E(L["other_label"])}</a><a class="btn" href="{pre}/#{a["con"]}">{E(L["cta"])}</a></nav>
</div></header>'''

def cf_beacon():
    t = CONFIG["cf_analytics_token"]
    return (f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{E(t)}"}}\'></script>') if t else ""

def footer(L):
    c = CONFIG; h = H[L["lang"]]; pre = L["prefix"]; U = SVC_UI[L["lang"]]
    legal = L["legal"].format(vat=c["vat"], vat_eu=c["vat_eu"])
    phone = f'<li><a href="tel:{c["phone_href"]}">{c["phone"]}</a></li>' if c["show_phone"] else ""
    svcs = "".join(f'<li><a href="{svc_url(L, SERVICES[i])}">{E(SERVICES[i][L["lang"]]["title"])}</a></li>' for i in (2, 6, 1, 3))
    it = L["lang"] == "it"
    return f'''<footer class="site-foot"><div class="wrap">
<div class="foot-top">
<div><a class="brand" href="{pre}/">{MARK.format(route="#3FB8A8", ink="#F2F4F5")}<span translate="no">Shaya-Tech</span></a><p>{E(h["foot_tag"])}</p></div>
<div><h2>{E(L["nav"][0][0])}</h2><ul>{svcs}<li><a href="{pre}/{U["dir"]}/">{E(h["all"])}</a></li></ul></div>
<div><h2>{"Sito" if it else "Site"}</h2><ul><li><a href="{pre}/#{ANCHORS[L["lang"]]["smp"]}">{"Esempi di consegna" if it else "Sample deliverables"}</a></li><li><a href="{pre}/#{ANCHORS[L["lang"]]["tool"]}">{"Confronto offerte" if it else "Quote comparison"}</a></li><li><a href="{pre}/insights/">Insights</a></li><li><a href="{pre}/privacy.html">{E(L["privacy_label"])}</a></li><li><a href="{L["other_prefix"]}/" lang="{L["other_lang"]}">{E(L["other_label"])}</a></li></ul></div>
<div><h2>{E(L["foot_con"])}</h2><ul><li><a href="mailto:{c["email"]}">{c["email"]}</a></li>{phone}<li><a href="{c["linkedin"]}" rel="me noopener">LinkedIn</a></li><li><a href="{c["youtube"]}" rel="me noopener">YouTube</a></li><li><a href="{c["x"]}" rel="me noopener">X</a></li><li><a href="{c["tiktok"]}" rel="me noopener">TikTok</a></li></ul></div>
</div>
<div class="legal"><p>{E(legal)}</p><p>© {c["year"]} Shaya-Tech</p></div>
</div></footer>
<script src="/assets/js/site.js?v=2" defer></script>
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
         "description": H[L["lang"]]["home_desc"], "areaServed": ["IT", "EU", "AE", "SA", "TR"],
         "address": {"@type": "PostalAddress", "addressLocality": "Cassino", "addressCountry": "IT"},
         "knowsLanguage": ["it", "en"],
         "slogan": "Tecnologia, automazione e crescita internazionale",
         "knowsAbout": ["Artificial intelligence", "Business process automation", "Technology and digital consulting", "Business development", "International trade and market research", "E-commerce solutions", "Strategic sourcing and technical consulting"],
         "founder": {"@type": "Person", "name": c["owner"], "jobTitle": "Mechanical engineer", "sameAs": [c["linkedin"]]},
         "sameAs": [c["linkedin_company"], c["youtube"], c["x"], c["tiktok"]]}
    return f'\n<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'

def eval_sheet(L):
    s = H[L["lang"]]["sheet"]; lbl = s["lbl"]
    th = "".join(f'<th scope="col"{" class=\"hide-s\"" if j in (3, 4) else (" class=\"hide-m\"" if j == 5 else "")}>{E(t)}</th>' for j, t in enumerate(s["cols"]))
    rows = ""; i = 0
    for name, kinds, vals in s["rows"]:
        cells = ""
        for j, (k, v) in enumerate(zip(kinds, vals)):
            i += 1
            cells += f'<td{" class=\"hide-s\"" if j + 1 in (3, 4) else (" class=\"hide-m\"" if j == 4 else "")}><span class="fill" style="--i:{i}">{mk(k, v, lbl)}</span></td>'
        rows += f'<tr><th scope="row">{E(name)}</th>{cells}</tr>'
    return f'''<figure style="margin:0">
<div class="sheet" data-sheet>
<div class="sheet-tb"><div><span class="k">{"Documento" if L["lang"] == "it" else "Document"}</span><span class="v">{E(s["doc"])}</span></div><div><span class="k">{E(s["scope"])}</span><span class="v">{E(s["scope_v"])}</span></div><div><span class="k">{E(s["rev"])}</span><span class="v num">{E(s["rev_v"])}</span></div></div>
<table><caption class="sr">{E(s["doc"])}: {E(s["note"])}</caption><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>
<div class="sheet-foot"><span class="muted">{E(s["sum_k"])}</span><strong class="fill" style="--i:{i + 2}">{E(s["sum"])}</strong></div>
</div>
<figcaption class="sheet-note">{E(s["note"])}</figcaption></figure>'''

def routes_svg(L):
    m = H[L["lang"]]["mk"]
    return f'''<div class="routes"><svg viewBox="0 0 560 300" role="img" aria-label="{E(", ".join(x[0] for x in m))}">
<path class="ln" d="M120 150 C 200 150, 220 70, 300 70"/><path class="ln" d="M120 150 C 220 150, 260 150, 420 150"/><path class="ln" d="M120 150 C 200 150, 230 230, 330 230"/><path class="ln d" d="M420 150 C 470 150, 480 90, 520 90"/>
<circle cx="120" cy="150" r="10" fill="#10233F"/><circle cx="300" cy="70" r="7" fill="#0B7A6E"/><circle cx="420" cy="150" r="7" fill="#0B7A6E"/><circle cx="330" cy="230" r="7" fill="#0B7A6E"/><circle cx="520" cy="90" r="6" fill="#E9B92E"/>
<text x="120" y="190" text-anchor="middle">{E(m[0][0])}</text><text class="sub" x="120" y="208" text-anchor="middle">Cassino</text>
<text x="300" y="50" text-anchor="middle">{E(m[1][0])}</text><text x="420" y="185" text-anchor="middle">{E(m[2][0])}</text><text x="330" y="266" text-anchor="middle">{E(m[3][0])}</text>
</svg></div>'''

def tool_html(L):
    t = H[L["lang"]]["tool"]; a = ANCHORS[L["lang"]]
    def yn(name):
        return f'<select name="{name}"><option value="u">{E(t["unk"])}</option><option value="y">{E(t["yes"])}</option><option value="n">{E(t["no"])}</option></select>'
    tabs = "".join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}" data-q="{k}">{E(t["q"])} {k + 1}</button>' for k in range(3))
    data = json.dumps(t, ensure_ascii=False)
    return f'''<div class="tool" data-tool>
<form class="tool-form" autocomplete="off" onsubmit="return false">
<div class="field"><label for="t-qty">{E(t["qty"])}</label><input id="t-qty" name="qty" type="number" inputmode="numeric" min="1" value="500"></div>
<div class="q-tabs" role="group" aria-label="{E(t["q"])}">{tabs}</div>
<fieldset><legend><span data-qlabel>{E(t["q"])} 1</span></legend>
<div class="field"><label for="t-name">{E(t["name"])}</label><input id="t-name" name="name" maxlength="40" placeholder="{"es. Fornitore A…" if L["lang"] == "it" else "e.g. Supplier A…"}"></div>
<div class="row2"><div class="field"><label for="t-price">{E(t["price"])}</label><input id="t-price" name="price" type="number" inputmode="decimal" min="0" step="0.01"></div>
<div class="field"><label for="t-tool">{E(t["tooling"])}</label><input id="t-tool" name="tooling" type="number" inputmode="decimal" min="0" step="1"></div></div>
<div class="row2"><div class="field"><label for="t-lead">{E(t["lead"])}</label><input id="t-lead" name="lead" type="number" inputmode="numeric" min="0"></div>
<div class="field"><label for="t-exc">{E(t["exc"])}</label><input id="t-exc" name="exc" type="number" inputmode="numeric" min="0" placeholder="0"></div></div>
<div class="row3"><div class="field"><label for="t-mat">{E(t["mat"])}</label>{yn("mat").replace('<select', '<select id="t-mat"')}</div>
<div class="field"><label for="t-cert">{E(t["cert"])}</label>{yn("cert").replace('<select', '<select id="t-cert"')}</div>
<div class="field"><label for="t-dim">{E(t["dim"])}</label>{yn("dim").replace('<select', '<select id="t-dim"')}</div></div>
<div class="row2"><div class="field"><label for="t-inc">{E(t["inc"])}</label><input id="t-inc" name="inc" maxlength="30" placeholder="{E(t["inc_ph"])}"></div>
<div class="field"><label for="t-pay">{E(t["pay"])}</label><input id="t-pay" name="pay" maxlength="40" placeholder="{E(t["pay_ph"])}"></div></div>
</fieldset>
<button type="button" class="btn ghost" data-reset>{E(t["reset"])}</button>
</form>
<div class="tool-out" aria-live="polite"><p class="demo-note" data-demo>{E(t["demo"])}</p><div data-out><p class="muted">{E(t["empty"])}</p></div>
<div class="actions" style="margin-top:16px"><button type="button" class="btn ghost" data-print>{E(t["print"])}</button><a class="btn" href="#{a["con"]}">{E(t["help"])}</a></div></div>
<script type="application/json" data-i18n>{data}</script>
</div>'''

def home(L):
    a = ANCHORS[L["lang"]]; c = CONFIG; f = L["f"]; h = H[L["lang"]]; lang = L["lang"]
    proof = "".join(f'<li>{ICO["tick"]}{E(x)}</li>' for x in h["proof"])
    tl = "".join(f'<li{" class=\"now\"" if k == len(h["tl"]) - 1 else ""}><span class="yr">{E(y)}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for k, (y, t, d) in enumerate(h["tl"]))
    groups = ""
    for gt, gd, idx in h["groups"]:
        items = ""
        for i in idx:
            s = SERVICES[i][lang]
            items += f'<li><a href="{svc_url(L, SERVICES[i])}"><span class="nm">{E(s["title"])}</span><span class="ds">{E(L["pkgs"][i][1])}</span><span class="tm">{E(s["time"])}</span><span class="pr num">{E(s["price"])}</span><span class="go">{ICO["arrow"]}</span></a></li>'
        groups += f'<div class="svc-group"><h3>{E(gt)}</h3><p>{E(gd)}</p><ul class="svc-list">{items}</ul></div>'
    U = SVC_UI[lang]
    # samples
    tabs = ""; panels = ""
    for k, (sid, nm, si, sub, cols, rows, foot) in enumerate(SAMPLES[lang]):
        sel = k == 0
        tabs += f'<button role="tab" id="tab-{sid}" aria-controls="pan-{sid}" aria-selected="{"true" if sel else "false"}" tabindex="{"0" if sel else "-1"}" data-hash="{sid}">{E(nm)}</button>'
        thr = "".join(f'<th scope="col">{E(x)}</th>' for x in cols)
        trs = ""
        for r in rows:
            cells = f'<th scope="row">{E(r[0])}</th>'
            for v in r[1:]:
                if "|" in v and v.split("|")[0] in ("ok", "chk", "no"):
                    kk, vv = v.split("|", 1); cells += f'<td>{mk(kk, vv, h["sheet"]["lbl"])}</td>'
                else:
                    cells += f'<td>{E(v)}</td>'
            trs += f"<tr>{cells}</tr>"
        panels += f'''<div class="panel-doc" role="tabpanel" id="pan-{sid}" aria-labelledby="tab-{sid}" tabindex="0"{"" if sel else " hidden"}>
<div class="doc-head"><div><h3>{E(nm)}</h3><p>{E(sub)}</p></div><span class="pill">{E(h["smp_flag"])}</span></div>
<div class="table-wrap" tabindex="0" role="region" aria-label="{E(nm)}"><table class="data"><thead><tr>{thr}</tr></thead><tbody>{trs}</tbody></table></div>
<div class="doc-foot"><p class="muted">{E(foot)}</p><a class="link" href="{svc_url(L, SERVICES[si])}">{E(h["smp_more"])}: {E(SERVICES[si][lang]["title"])}</a></div></div>'''
    steps = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in h["steps"])
    mlist = "".join(f"<li><strong>{E(t)}</strong><span class=\"muted\">{E(d)}</span></li>" for t, d in h["mk"])
    posts = "".join(f'<li><a href="{L["prefix"]}/insights/{q[lang]["slug"]}.html"><span>{E(q[lang]["title"])}</span><span class="meta">{E(q[lang]["date_h"])}</span></a></li>' for q in POSTS[:3])
    topics = "".join(f"<option>{E(t)}</option>" for t in f["topics"])
    phone_li = f'<li><span class="k">{E(L["k_phone"])}</span><a href="tel:{c["phone_href"]}">{c["phone"]}</a></li>' if c["show_phone"] else ""
    return f'''
<section class="hero" aria-labelledby="h1"><div class="wrap">
<h1 id="h1">{E(h["h1"])}</h1>
<div><p class="lede">{E(h["lede"])}</p>
<div class="actions"><a class="btn" href="#{a["con"]}">{E(L["cta"])}</a><a class="btn ghost" href="#{a["smp"]}">{E(h["cta2"])}</a></div>
<ul class="proofline">{proof}</ul></div>
{eval_sheet(L)}
</div></section>

<section id="{a["svc"]}" class="band" aria-labelledby="svc-h"><div class="wrap">
<div class="sec-head"><h2 id="svc-h">{E(h["svc_h"])}</h2><p class="lede">{E(h["svc_lede"])}</p></div>
<div class="svc-groups">{groups}</div>
<div class="intro-card"><div><h3>{E(h["intro_h"])}</h3><p>{E(h["intro_p"])}</p></div><a class="btn signal" href="#{a["con"]}">{E(h["intro_cta"])}</a></div>
<div class="svc-foot"><p>{E(h["partner_note"])}</p><a class="link" href="{L["prefix"]}/{U["dir"]}/">{E(h["all"])}</a></div>
</div></section>

<section id="{a["smp"]}" aria-labelledby="smp-h"><div class="wrap">
<div class="sec-head"><h2 id="smp-h">{E(h["smp_h"])}</h2><p class="lede">{E(h["smp_lede"])}</p></div>
<div data-tabs><div class="tabs" role="tablist" aria-label="{E(h["smp_h"])}">{tabs}</div>{panels}</div>
</div></section>

<section id="{a["bg"]}" class="band" aria-labelledby="bg-h"><div class="wrap bg-grid">
<div><h2 id="bg-h">{E(h["bg_h"])}</h2><p class="lede">{E(h["bg_p"])}</p><p><a class="link" href="{c["linkedin"]}" rel="me noopener">{E(h["bg_more"])}</a></p></div>
<ol class="timeline">{tl}</ol>
</div></section>

<section id="{a["tool"]}" aria-labelledby="tool-h"><div class="wrap">
<div class="sec-head"><h2 id="tool-h">{E(h["tool_h"])}</h2><p class="lede">{E(h["tool_lede"])}</p></div>
{tool_html(L)}
</div></section>

<section id="{a["proc"]}" class="band" aria-labelledby="proc-h"><div class="wrap">
<div class="sec-head"><h2 id="proc-h">{E(h["steps_h"])}</h2></div>
<ol class="steps">{steps}</ol>
</div></section>

<section aria-labelledby="mk-h"><div class="wrap markets">
<div><h2 id="mk-h">{E(h["mk_h"])}</h2><p class="lede">{E(h["mk_lede"])}</p><ul class="mlist">{mlist}</ul></div>
{routes_svg(L)}
</div></section>

<section class="band" aria-labelledby="ins-h"><div class="wrap">
<div class="sec-head"><h2 id="ins-h">{E(h["ins_h"])}</h2></div>
<ul class="posts">{posts}</ul>
<p style="margin-top:24px"><a class="link" href="{L["prefix"]}/insights/">{E(L["ins_all"])}</a></p>
</div></section>

<section id="{a["con"]}" aria-labelledby="con-h"><div class="wrap contact">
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
{"" if c["formspree_id"] else f'<p class="muted" style="font-size:.9rem;margin:12px 0 0">{E(f["note_mail"])}</p>'}
<p class="form-status" role="status" aria-live="polite"></p>
</form>
</div></section>'''

def insights_index(L):
    items = "".join(f'<li><a href="{L["prefix"]}/insights/{p[L["lang"]]["slug"]}.html"><span>{E(p[L["lang"]]["title"])}</span><span class="meta">{E(p[L["lang"]]["date_h"])}</span></a></li>' for p in POSTS)
    return f'<section class="page-head"><div class="wrap"><div class="sec-head" style="margin:0"><h1>{E(L["ins_h"])}</h1><p class="lede">{E(H[L["lang"]]["ins_h"])}.</p></div></div></section><section style="padding-top:0"><div class="wrap"><ul class="posts">{items}</ul></div></section>'

def post_page(L, p):
    words = len(p["body"].split()); mins = max(2, round(words / 200))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "datePublished": p["date"], "inLanguage": L["lang"],
          "author": {"@type": "Person", "name": CONFIG["owner"]}, "publisher": {"@type": "Organization", "name": "Shaya-Tech"}}
    body = f'''<section class="page-head"><div class="wrap"><article class="doc">
<p class="crumbs"><a href="{L["prefix"]}/insights/">{E(L["back"])}</a></p>
<h1>{E(p["title"])}</h1><p class="muted">{E(L["published"])} {E(p["date_h"])}, Shaya Ahmadi. {mins} {E(H[L["lang"]]["read_time"])}.</p>
{p["body"]}
</article></div></section>'''
    return body, f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'

def privacy(L):
    c = CONFIG; x = PRIV_EXTRA[L["lang"]]
    txt = PRIVACY[L["lang"]].format(vat=c["vat"], vat_eu=c["vat_eu"], email=c["email"], updated_h=x["upd"],
                                    form_processor=x["form"] if c["formspree_id"] else x["form_off"],
                                    analytics_note=x["an_on"] if c["cf_analytics_token"] else x["an_off"],
                                    analytics_processor=x["an_proc"] if c["cf_analytics_token"] else "")
    return f'<section class="page-head"><div class="wrap doc">{txt}</div></section>'

def svc_index(L):
    U = SVC_UI[L["lang"]]; h = H[L["lang"]]
    order = [i for _, _, idx in h["groups"] for i in idx]
    items = "".join(f'<li><a href="{svc_url(L, SERVICES[i])}"><span class="nm">{E(SERVICES[i][L["lang"]]["title"])}</span><span class="ds">{E(SERVICES[i][L["lang"]]["desc"])}</span><span class="mt"><span>{E(SERVICES[i][L["lang"]]["time"])}</span><strong class="num">{E(SERVICES[i][L["lang"]]["price"])}</strong></span></a></li>' for i in order)
    return f'''<section class="page-head"><div class="wrap"><div class="sec-head"><h1>{E(U["idx_h"])}</h1><p class="lede">{E(h["svc_idx_lede"])} {E(L["pkg_lede"].split(". ", 1)[-1])}</p></div>
<ul class="svc-cards">{items}</ul>
<div class="intro-card"><div><h2 class="h3">{E(h["intro_h"])}</h2><p>{E(h["intro_p"])}</p></div><a class="btn signal" href="{L["prefix"]}/#{ANCHORS[L["lang"]]["con"]}">{E(h["intro_cta"])}</a></div>
</div></section>'''

def svc_page(L, S):
    U = SVC_UI[L["lang"]]; s = S[L["lang"]]; c = CONFIG; h = H[L["lang"]]
    url = c["domain"] + svc_url(L, S)
    lst = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in s["faq"])
    others = "".join(f'<li><a href="{svc_url(L, o)}">{E(o[L["lang"]]["title"])}</a></li>' for o in SERVICES if o is not S)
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
        th = "".join(f'<th scope="col">{E(x)}</th>' for x in ex["cols"])
        trs = "".join("<tr>" + "".join(f"<td>{E(v)}</td>" for v in r) + "</tr>" for r in ex["rows"])
        ex_html = f'<h2>{E(ex["h"])}</h2><div class="panel-doc"><div class="doc-head"><p>{E(ex["note"])}</p><span class="pill">{E(h["smp_flag"])}</span></div><div class="table-wrap" tabindex="0" role="region" aria-label="{E(ex["h"])}"><table class="data"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div></div>'
    con = f'{L["prefix"]}/#{ANCHORS[L["lang"]]["con"]}'
    k = h["spec_k"]; v = h["spec_v"]
    body = f'''<section class="page-head"><div class="wrap">
<p class="crumbs"><a href="{L["prefix"]}/{U["dir"]}/">{E(U["all"])}</a></p>
<div class="svc-page"><article class="doc" style="max-width:none">
<h1>{E(s["title"])}</h1>
<p class="lede">{E(s["intro"])}</p>
<h2>{E(U["who"])}</h2><ul class="ticks">{lst(s["who"])}</ul>
<h2>{E(U["gets"])}</h2><ul class="ticks">{lst(s["gets"])}</ul>
{ex_html}<h2>{E(U["steps"])}</h2><ol class="steps" style="grid-template-columns:repeat(auto-fit,minmax(170px,1fr))">{"".join(f"<li><p>{E(x)}</p></li>" for x in s["steps"])}</ol>
<h2>{E(U["need"])}</h2><ul>{lst(s["need"])}</ul>
<p class="muted">{E(U["note"])}</p>
<h2>{E(U["faq"])}</h2><div class="faq">{faq}</div>
<h2>{E(U["other"])}</h2><ul class="chips">{others}</ul>
</article>
<aside class="spec" aria-label="{E(s["title"])}"><dl>
<div class="r"><dt>{E(k["time"])}</dt><dd>{E(s["time"])}</dd></div>
<div class="r"><dt>{E(k["price"])}</dt><dd class="num">{E(s["price"])}</dd></div>
<div class="r"><dt>{E(k["lang"])}</dt><dd>{E(v["lang"])}</dd></div>
<div class="r"><dt>{E(k["how"])}</dt><dd>{E(v["how"])}</dd></div>
</dl><div class="cta"><a class="btn" href="{con}">{E(U["cta"])}</a><p>{E(h["spec_note"])}</p></div></aside>
</div></div></section>'''
    return body, "".join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)


def write(rel, s):
    p = os.path.join(ROOT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

def build():
    urls = []
    for L, O in ((IT, EN), (EN, IT)):
        pre, opre = L["prefix"], O["prefix"]
        write(f"{pre}/index.html", page(L, H[L["lang"]]["home_title"], H[L["lang"]]["home_desc"], f"{pre}/", f"{opre}/", home(L), extra_head=jsonld(L)))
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
    pilot_urls = pilot_report.write_pages(globals())
    nf = f'<section class="page-head"><div class="wrap"><h1>{E(IT["nf_h"])}</h1><p>{E(IT["nf_p"])}</p><p><a class="btn" href="/">{E(IT["nf_home"])}</a></p><p lang="en"><a href="/en/">{E(EN["nf_home"])} (English)</a></p></div></section>'
    write("/404.html", page(IT, IT["nf_title"], IT["nf_p"], "/404.html", "/en/", nf).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"'))
    write("/portfolio.html", '<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Esempi di lavoro | Shaya-Tech</title><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url=https://shaya-tech.com/#esempi"><script>location.replace("/#esempi")</script></head><body><p>Questa pagina è stata spostata: <a href="/#esempi">esempi di lavoro di Shaya-Tech</a> · <a href="/en/#samples">work samples (EN)</a>.</p></body></html>\n')
    sm = "".join(f"<url><loc>{CONFIG['domain']}{u}</loc><lastmod>{CONFIG['updated']}</lastmod></url>" for u in urls)
    sm += "".join(f"<url><loc>{CONFIG['domain']}{u}</loc><lastmod>{pilot_report.UPDATED}</lastmod></url>" for u in pilot_urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n")
    print("built", len(urls) + len(pilot_urls), "pages")

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import v3
    v3.apply(globals())
    build()
