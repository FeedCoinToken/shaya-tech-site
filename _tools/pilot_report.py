# Monthly marketing report pilot (EUR 390): one page in Italian and one in English.
# Source of every claim, price and limit: R&D sales package C (phase 7, 23 Dec 2026).
# Separate from service S5: fixed scope, own price. Used by build.py; nothing here changes the other services.
import html, json

E = html.escape
IMG = "/assets/img/monthly-report/"
CSS = '\n<link rel="stylesheet" href="/assets/css/monthly-report.css?v=1">'
PRICE = 390
UPDATED = "2026-12-25"

P = {
"en": {
    "slug": "monthly-marketing-report-pilot",
    "seo": "Monthly marketing report from CSV files, €390 pilot",
    "desc": "Four CSV files become one monthly marketing report in Excel and PDF. Figures that fail a check are held back or flagged, and a person approves. Paid pilot, €390.",
    "name": "Monthly marketing report pilot",
    "tag": "Paid pilot, new service",
    "h1": "Monthly marketing report from your CSV files",
    "lede": "We set up a small tool that reads four CSV files and builds your report in Excel and PDF. When a check finds a contradiction, it holds the figure back or asks a question. A person on your side approves every report.",
    "honest": "This is a new service. So far it has been tested with invented data only.",
    "cta": "Request the pilot", "cta2": "See the sample report",
    "spec": [("Price", "€390"), ("First version", "7 working days"), ("In total", "2 to 3 weeks"), ("You provide", "4 CSV files"), ("You receive", "Excel and PDF"), ("Runs on", "Your Windows PC")],
    "spec_note": "One project, before any tax that applies. The 7 working days start when we have the signed agreement, the first payment, all examples and all answers. Scope, price and dates are confirmed in writing for each request.",

    "prob_h": "The same figures, copied by hand every month.",
    "prob_lede": "For small marketing agencies, and for companies that pay for ads and count leads and meetings every month.",
    "prob_a": "What happens today", "prob_b": "What the pilot changes",
    "pairs": [
        ("Figures are copied from several exports into one report.", "The report is built from your four files. You enter only four check totals."),
        ("A typing error is noticed only when the client reads the report.", "When a check finds a difference, the report shows a question before anyone sends it."),
        ("Nobody can say which file a figure came from.", "The Excel report states how each figure is made and includes the data of the four files."),
    ],

    "smp_h": "A sample from our lab.",
    "smp_lede": "Bar Trentalume does not exist. We invented its data, then the tool built these reports from four CSV files. You see the actual output.",
    "flag": "DEMO · invented data",
    "tabs": ["PDF report", "A figure held back", "Excel: figures", "Excel: channels"],
    "t1_h": "The report for November 2026", "t1_img": "en-report.png",
    "t1_alt": "PDF report of the invented company Bar Trentalume for November 2026: ad spend 8,400 euros, 120 leads, 70 euros per lead, 18 meetings, one point to check.",
    "t1": ["€8,400.00 spent, 120 leads, €70.00 per lead, 18 meetings.", "Lead L-087 has no date. The tool names the row and keeps the lead out of the daily chart.", "The report stays a draft until a person signs it."],
    "t2_h": "210 typed, 120 in the file", "t2_img": "en-figure-held-back.png",
    "t2_alt": "The same report with a contradiction: leads and cost per lead are marked as withheld, because 210 leads were typed and the file gives 120.",
    "t2": ["Someone typed 210 leads. The file contains 120.", "The tool does not choose. It withholds the leads and every figure that depends on them.", "Both numbers are shown, so a person can find the cause and run the report again."],
    "x1_h": "Sheet “Report”", "x1_p": "The November figures are formulas linked to the data sheets.",
    "x1_cols": ["Figure", "November 2026", "Last month", "Change", "How it is made"],
    "x1_rows": [("Ad spend", "8,400.00", "7,910.00", "6.2%", "sum of ad-spend.csv"), ("Budget", "10,000.00", "10,000.00", "0.0%", "sum of budget.csv"), ("Budget left", "1,600.00", "2,090.00", "", "budget minus ad spend"),
                ("Leads", "120", "113", "6.2%", "rows in leads.csv, copies counted once"), ("Cost per lead", "70.00", "70.00", "0.0%", "ad spend divided by leads"), ("Meetings", "18", "16", "12.5%", "rows in meetings.csv, copies counted once"),
                ("Cost per meeting", "466.67", "494.38", "-5.6%", "ad spend divided by meetings"), ("Leads that became a meeting", "15.0%", "14.2%", "5.9%", "meetings divided by leads")],
    "x2_h": "Sheet “By channel”", "x2_p": "The Excel file also draws two charts from this table.",
    "x2_cols": ["Channel", "Budget", "Ad spend", "Leads", "Cost per lead", "Meetings"],
    "x2_rows": [("Search", "5,000.00", "4,200.00", "61", "68.85", "9"), ("Social", "3,300.00", "2,700.00", "38", "71.05", "6"), ("Newsletter", "1,700.00", "1,500.00", "21", "71.43", "3")],
    "pdf": "/assets/demo/monthly-report-demo-en.pdf", "xlsx": "/assets/demo/monthly-report-demo-en.xlsx",
    "pdf_l": "Open the demo PDF (44 KB)", "xlsx_l": "Download the demo Excel file (18 KB)", "img_l": "Open the full-size image",

    "in_h": "Four CSV files in, one report out.",
    "in_lede": "These are the columns the tool needs, each with one invented row. Your own file and column names can be mapped.",
    "files": [
        ("ad-spend.csv", "What you spent", ["date", "channel", "amount", "currency"], ["02/11/2026", "Search", "797.84", "EUR"]),
        ("leads.csv", "Who asked", ["lead_id", "date", "channel"], ["L-001", "01/11/2026", "Search"]),
        ("meetings.csv", "Who met you", ["meeting_id", "date", "lead_id"], ["M-01", "02/11/2026", "L-006"]),
        ("budget.csv", "What you planned", ["month", "channel", "budget", "currency"], ["2026-11", "Search", "5000.00", "EUR"]),
    ],
    "in_notes": ["Data in Excel? Save it as CSV first. The tool does not open .xlsx files.", "No names, e-mail addresses or phone numbers. An ID, a date and a channel are enough."],
    "out": [("Excel", "Report, channels with two charts, list of questions and the data of the four files. Labels in English."),
            ("PDF", "Usually one or two A4 pages. Labels in English or Italian. The texts of the questions are in English.")],

    "ctl_h": "It asks instead of guessing.",
    "ctl_lede": "Each check ends in one of three ways. After that, a person decides.",
    "ctl": [("It stops", "A file is missing, empty or from another month. No report is made, and the tool names the file."),
            ("It holds a figure back", "An amount is empty, the Total row of the ad spend file does not match its rows, or a typed figure differs from the file. If two spend rows are identical, it holds the figure back and asks whether both are real. The figure is withheld, never replaced by a guess."),
            ("It asks", "A channel is unknown, a lead or meeting row appears twice, or ad spend, leads or meetings change by more than 50% compared with last month. The report lists the question."),
            ("A person approves", "One person in your team answers the questions and approves the report. The tool never sends it.")],

    "sc_h": "Exactly what €390 covers.",
    "sc": [("Report", "One monthly layout, for one company or one end client, in one currency"),
           ("Input", "Four CSV files: ad spend, leads, meetings, budget"),
           ("Size", "Up to 8 channels and 5,000 leads per month (checked with invented data)"),
           ("Figures", "Ad spend, budget left, leads, cost per lead, meetings, cost per meeting, share of leads with a meeting (in the Excel file only)"),
           ("Output", "One Excel file and one PDF per month"),
           ("Setup", "On one Windows computer of yours, with a one-page guide and a short call. Python and two add-on packages are needed, all free"),
           ("Corrections", "One round inside this scope. Errors in the agreed scope are fixed free of charge for 14 days after acceptance")],
    "no_h": "Not included",
    "no": ["Access to ad accounts, automatic download, or sending the report", "Weekly reports, a second client or layout, other file types, other figures", "Tax, accounting or legal advice"],
    "sep": "This pilot is a separate service with a fixed scope. For other repetitive tasks see", "sep_l": "small AI automations",

    "lim_h": "What the tool cannot do.",
    "lim": [("It cannot find every error.", "A wrong number goes unnoticed when no check contradicts it."),
            ("It cannot always check the period of an export without daily rows.", "Export ad spend day by day."),
            ("It cannot recognise a cancelled meeting", "if the file does not say so."),
            ("It cannot tell that a file was cut short", "unless you give it the expected number of rows."),
            ("It knows one subject.", "Monthly marketing figures only. Sales, stock and accounting reports are not part of it."),
            ("It has no customer history yet.", "All tests so far used invented data. That is why this is a pilot, with checks on two of your past months.")],

    "run_h": "How the pilot runs.",
    "run": [("You describe the report", "We ask a few questions about your files. File examples with invented rows are enough."),
            ("Scope in writing", "Scope, price and dates are confirmed in writing. 50% is due at the start."),
            ("First version", "Within 7 working days after we have the signed agreement, the first payment, all examples and all answers."),
            ("You check two past months", "One round of corrections, within 3 working days after your comments."),
            ("Acceptance", "The other 50% is due after you accept the pilot.")],
    "run_note": "Plan two to three weeks in total, including your own checks.",
    "acc_h": "The pilot is accepted when",
    "acc": ["For two past months, the figures in the report equal the figures you confirmed by hand. If only the share of leads with a meeting and the meetings per channel are on hold, because a lead is not in the same month's file, the criterion is still met.", "In a test, figures with an empty amount or, in the ad spend file, a total that does not match its rows are put on hold. With a file from another month, with a date in every row, the tool stops and makes no report.", "One person in your team makes a report alone with the guide."],
    "you_h": "Your part",
    "you": ["Export the four files every month, with that month's data only, and keep the file and column names the same. One file for ad spend: if you use several platforms, for example Google and Meta, you join their rows.", "In the budget file, write one row per channel.", "In the meetings file, keep only meetings that took place, not cancelled ones.", "Remove names, e-mail addresses, phone numbers and message texts.", "Each month, read four totals in your own programs, not in the files (ad spend, budget, leads, meetings that took place), and enter them as a check. Without the four totals the tool makes no report.", "Give two past months with figures you have checked, and use only data you are allowed to use.", "Name one person who answers the questions and approves each report."],
    "care_h": "Optional care, €90 per month",
    "care": "After acceptance, for the one layout from the pilot. Up to 1 hour of small changes per month, for example a renamed column or a new channel. First answer within 2 working days. Month by month: you can stop at the end of any month. New layouts, new clients, new figures and making the report for you are not included.",

    "req_h": "Request the pilot.",
    "req_lede": "Tell us which report you make today and which programs your files come from. We reply with a few questions to see whether the pilot fits.",
    "req_warn": "Please do not send real customer data yet.",
    "msg_l": "Which report do you make today, and which files do you use?",
    "subject": "Request: monthly report pilot", "topic": "Monthly marketing report pilot (€390)",
    "crumb": "All services",
    "idx_h": "Paid pilot", "idx_p": "A separate service with a fixed scope and price. It is new, and so far it has been tested with invented data only.",
    "idx_ds": "Four CSV files become one monthly marketing report in Excel and PDF. Figures that fail a check are held back or flagged, and a person approves.",
    "idx_time": "first version in 7 working days", "idx_price": "€390",
},
"it": {
    "slug": "report-marketing-mensile",
    "seo": "Report marketing mensile da file CSV, pilota 390 €",
    "desc": "Quattro file CSV diventano un report marketing mensile in Excel e PDF. I dati che non superano un controllo vengono sospesi o segnalati e una persona approva. Pilota a 390 €.",
    "name": "Progetto pilota: report marketing mensile",
    "tag": "Progetto pilota a pagamento, servizio nuovo",
    "h1": "Report marketing mensile dai vostri file CSV",
    "lede": "Configuriamo un piccolo strumento che legge quattro file CSV e prepara il report in Excel e PDF. Quando un controllo trova una contraddizione, sospende il dato o fa una domanda. Una persona della vostra azienda approva ogni report.",
    "honest": "È un servizio nuovo. Finora è stato provato solo con dati inventati.",
    "cta": "Richiedete il progetto pilota", "cta2": "Guardate il report di esempio",
    "spec": [("Prezzo", "390 €"), ("Prima versione", "7 giorni lavorativi"), ("In totale", "2-3 settimane"), ("Voi fornite", "4 file CSV"), ("Voi ricevete", "Excel e PDF"), ("Funziona su", "Vostro PC Windows")],
    "spec_note": "Un progetto, prima delle eventuali imposte dovute. I 7 giorni lavorativi partono da quando abbiamo l'accordo firmato, il primo pagamento, tutti gli esempi e tutte le risposte. Contenuto, prezzo e tempi si confermano per iscritto per ogni richiesta.",

    "prob_h": "Gli stessi dati, copiati a mano ogni mese.",
    "prob_lede": "Per piccole agenzie di marketing e per aziende che investono in pubblicità e contano contatti e appuntamenti ogni mese.",
    "prob_a": "Cosa succede oggi", "prob_b": "Cosa cambia con il pilota",
    "pairs": [
        ("I dati si copiano da più esportazioni in un unico report.", "Il report nasce dai vostri quattro file. Voi inserite solo quattro totali di controllo."),
        ("Un errore di battitura si nota solo quando il cliente legge il report.", "Se un controllo trova una differenza, il report mostra una domanda prima che qualcuno lo invii."),
        ("Nessuno sa dire da quale file arriva un dato.", "Il file Excel indica come si ottiene ogni dato e contiene i dati dei quattro file."),
    ],

    "smp_h": "Un esempio dal nostro laboratorio.",
    "smp_lede": "Caffè Ondachiara non esiste. Abbiamo inventato i suoi dati, poi lo strumento ha preparato questi report da quattro file CSV. Quello che vedete è il risultato effettivo.",
    "flag": "DEMO · dati inventati",
    "tabs": ["Report PDF", "Un dato sospeso", "Excel: indicatori", "Excel: canali"],
    "t1_h": "Il report di novembre 2026", "t1_img": "it-report.png",
    "t1_alt": "Report PDF dell'azienda inventata Caffè Ondachiara, novembre 2026: spesa 6.108,75 euro, 102 contatti, 59,89 euro per contatto, 19 appuntamenti, nessun punto da verificare.",
    "t1": ["6.108,75 € di spesa, 102 contatti, 59,89 € per contatto, 19 appuntamenti.", "I controlli non hanno trovato punti da verificare. Il report ricorda che i file di origine possono comunque contenere errori.", "Resta una bozza finché una persona non lo firma."],
    "t2_h": "210 scritti a mano, 102 nel file", "t2_img": "it-figure-held-back.png",
    "t2_alt": "Lo stesso report con una contraddizione: contatti e costo per contatto risultano sospesi, perché sono stati scritti 210 contatti e il file ne contiene 102.",
    "t2": ["Qualcuno ha scritto 210 contatti. Il file ne contiene 102.", "Lo strumento non sceglie. Sospende i contatti e tutti i dati che ne dipendono.", "Mostra entrambi i numeri, così una persona può trovare la causa e rifare il report."],
    "x1_h": "Foglio «Report»", "x1_p": "I dati di novembre sono formule collegate ai fogli con i dati. Nel file Excel le etichette sono in inglese.",
    "x1_cols": ["Figure", "November 2026", "Last month", "Change", "How it is made"],
    "x1_rows": [("Ad spend", "6.108,75", "6.001,15", "1,8%", "sum of ad-spend.csv"), ("Budget", "6.800,00", "6.800,00", "0,0%", "sum of budget.csv"), ("Budget left", "691,25", "798,85", "", "budget minus ad spend"),
                ("Leads", "102", "95", "7,4%", "rows in leads.csv, copies counted once"), ("Cost per lead", "59,89", "63,17", "-5,2%", "ad spend divided by leads"), ("Meetings", "19", "14", "35,7%", "rows in meetings.csv, copies counted once"),
                ("Cost per meeting", "321,51", "428,65", "-25,0%", "ad spend divided by meetings"), ("Leads that became a meeting", "18,6%", "14,7%", "26,4%", "meetings divided by leads")],
    "x2_h": "Foglio «By channel»", "x2_p": "Il file Excel disegna anche due grafici da questa tabella.",
    "x2_cols": ["Channel", "Budget", "Ad spend", "Leads", "Cost per lead", "Meetings"],
    "x2_rows": [("Ricerca", "3.500,00", "3.420,90", "52", "65,79", "6"), ("Social", "2.500,00", "1.985,35", "33", "60,16", "8"), ("Email", "800,00", "702,50", "17", "41,32", "5")],
    "pdf": "/assets/demo/report-mensile-demo-it.pdf", "xlsx": "/assets/demo/report-mensile-demo-it.xlsx",
    "pdf_l": "Apri il PDF dimostrativo (44 KB)", "xlsx_l": "Scarica il file Excel dimostrativo (18 KB)", "img_l": "Apri l'immagine intera",

    "in_h": "Quattro file CSV, un solo report.",
    "in_lede": "Queste sono le colonne dell'esempio, ciascuna con una riga inventata. I vostri nomi di file e colonne si possono abbinare.",
    "files": [
        ("spesa.csv", "Quanto avete speso", ["Canale", "Data", "Importo", "Valuta"], ["Ricerca", "09/11/2026", "1.625,73", "EUR"]),
        ("contatti.csv", "Chi vi ha contattato", ["ID contatto", "Canale", "Data"], ["11004", "Ricerca", "25/11/2026"]),
        ("appuntamenti.csv", "Chi avete incontrato", ["ID", "ID contatto", "Data"], ["A1", "11039", "27/11/2026"]),
        ("budget.csv", "Quanto avevate previsto", ["Mese", "Canale", "Budget", "Valuta"], ["2026-11", "Ricerca", "3.500,00", "EUR"]),
    ],
    "in_notes": ["Avete i dati in Excel? Salvateli prima in CSV. Lo strumento non apre i file .xlsx.", "Niente nomi, indirizzi e-mail o numeri di telefono. Bastano un codice, una data e un canale."],
    "out": [("Excel", "Report, canali con due grafici, elenco delle domande e dati dei quattro file. Etichette in inglese."),
            ("PDF", "Di solito una o due pagine A4. Etichette in italiano o inglese. Il testo delle domande è in inglese.")],

    "ctl_h": "Chiede, invece di indovinare.",
    "ctl_lede": "Ogni controllo può finire in tre modi. Poi decide una persona.",
    "ctl": [("Si ferma", "Un file manca, è vuoto o è di un altro mese. Il report non viene creato e lo strumento indica il file."),
            ("Sospende un dato", "Un importo è vuoto, la riga Totale del file della spesa non corrisponde alle altre righe o un numero scritto a mano è diverso dal file. Se due righe di spesa sono identiche, sospende il dato e chiede se sono due spese vere. Il dato resta sospeso, mai sostituito da una stima."),
            ("Fa una domanda", "Un canale è sconosciuto, una riga di contatti o appuntamenti compare due volte, oppure la spesa, i contatti o gli appuntamenti cambiano di oltre il 50% rispetto al mese precedente. Il report elenca la domanda."),
            ("Una persona approva", "Una persona del vostro team risponde alle domande e approva il report. Lo strumento non lo invia mai.")],

    "sc_h": "Cosa comprendono i 390 euro.",
    "sc": [("Report", "Un modello mensile, per una sola azienda o un solo cliente finale, in una valuta"),
           ("Dati in ingresso", "Quattro file CSV: spesa pubblicitaria, contatti, appuntamenti, budget"),
           ("Dimensioni", "Fino a 8 canali e 5.000 contatti al mese (verificato con dati inventati)"),
           ("Indicatori", "Spesa, budget residuo, contatti, costo per contatto, appuntamenti, costo per appuntamento, quota di contatti con appuntamento (solo nel file Excel)"),
           ("Risultato", "Un file Excel e un PDF al mese"),
           ("Installazione", "Su un vostro computer Windows, con una guida di una pagina e una breve chiamata. Servono Python e due pacchetti aggiuntivi, tutti gratuiti"),
           ("Correzioni", "Un giro di correzioni entro questo contenuto. Gli errori nel contenuto concordato si correggono gratis per 14 giorni dopo l'accettazione")],
    "no_h": "Non compreso",
    "no": ["Accesso agli account pubblicitari, scaricamento automatico o invio del report", "Report settimanali, un secondo cliente o modello, altri tipi di file, altri indicatori", "Consulenza fiscale, contabile o legale"],
    "sep": "Questo pilota è un servizio separato, con un contenuto fisso. Per altre attività ripetitive ci sono le", "sep_l": "piccole automazioni con l'IA",

    "lim_h": "Cosa lo strumento non può fare.",
    "lim": [("Non trova tutti gli errori.", "Un numero sbagliato passa inosservato se nessun controllo lo contraddice."),
            ("Non può sempre verificare il periodo di un'esportazione senza righe giornaliere.", "Esportate la spesa giorno per giorno."),
            ("Non riconosce un appuntamento annullato", "se il file non lo indica."),
            ("Non si accorge di un file incompleto,", "a meno che non gli indichiate il numero di righe atteso."),
            ("Conosce un solo argomento.", "Solo dati mensili di marketing. Report di vendite, magazzino e contabilità non ne fanno parte."),
            ("Non ha ancora uno storico di clienti.", "Tutte le prove finora hanno usato dati inventati. Per questo è un progetto pilota, con verifiche su due vostri mesi passati.")],

    "run_h": "Come si svolge il pilota.",
    "run": [("Descrivete il report", "Vi facciamo alcune domande sui file. Bastano esempi con righe inventate."),
            ("Accordo scritto", "Contenuto, prezzo e tempi si confermano per iscritto. Il 50% si paga all'inizio."),
            ("Prima versione", "Entro 7 giorni lavorativi da quando abbiamo l'accordo firmato, il primo pagamento, tutti gli esempi e tutte le risposte."),
            ("Verificate due mesi passati", "Un giro di correzioni, entro 3 giorni lavorativi dalle vostre osservazioni."),
            ("Accettazione", "L'altro 50% si paga dopo che avete accettato il pilota.")],
    "run_note": "In totale prevedete due o tre settimane, comprese le vostre verifiche.",
    "acc_h": "Il pilota è accettato quando",
    "acc": ["Per due mesi passati, i dati del report sono uguali a quelli che avete verificato a mano. Se restano in sospeso solo la quota di contatti con appuntamento e gli appuntamenti per canale, perché un contatto non è nel file dello stesso mese, il criterio è comunque soddisfatto.", "In una prova, i dati con un importo vuoto o, nel file della spesa, un totale che non corrisponde alle righe restano in sospeso. Con un file di un altro mese, con una data in ogni riga, lo strumento si ferma e non crea il report.", "Una persona del vostro team prepara un report da sola con la guida."],
    "you_h": "Cosa chiediamo a voi",
    "you": ["Esportare i quattro file ogni mese, solo con i dati di quel mese, e non cambiare i nomi dei file e delle colonne. Un solo file per la spesa: se usate più piattaforme, per esempio Google e Meta, unite voi le righe.", "Nel file del budget, scrivere una sola riga per canale.", "Nel file degli appuntamenti, lasciare solo quelli svolti, non quelli annullati.", "Togliere nomi, indirizzi e-mail, numeri di telefono e testi dei messaggi.", "Leggere ogni mese quattro totali nei vostri programmi, non nei file (spesa, budget, contatti, appuntamenti svolti), e inserirli come controllo. Senza i quattro totali lo strumento non crea il report.", "Fornire due mesi passati con dati già verificati, e usare solo dati che avete il diritto di usare.", "Indicare una persona che risponde alle domande e approva ogni report."],
    "care_h": "Assistenza facoltativa, 90 € al mese",
    "care": "Dopo l'accettazione, per il solo modello del pilota. Fino a 1 ora al mese di piccole modifiche, per esempio una colonna rinominata o un canale nuovo. Prima risposta entro 2 giorni lavorativi. Di mese in mese: potete interrompere alla fine di ogni mese. Non comprende nuovi modelli, nuovi clienti, nuovi indicatori o la preparazione del report al posto vostro.",

    "req_h": "Richiedete il progetto pilota.",
    "req_lede": "Diteci quale report preparate oggi e da quali programmi arrivano i file. Vi rispondiamo con alcune domande per capire se il pilota fa al caso vostro.",
    "req_warn": "Per ora non inviate dati reali di clienti.",
    "msg_l": "Quale report preparate oggi e quali file usate?",
    "subject": "Richiesta: pilota report mensile", "topic": "Progetto pilota report marketing mensile (390 €)",
    "crumb": "Tutti i servizi",
    "idx_h": "Progetto pilota a pagamento", "idx_p": "Un servizio separato, con contenuto e prezzo fissi. È nuovo e finora è stato provato solo con dati inventati.",
    "idx_ds": "Quattro file CSV diventano un report marketing mensile in Excel e PDF. I dati che non superano un controllo vengono sospesi o segnalati e una persona approva.",
    "idx_time": "prima versione in 7 giorni lavorativi", "idx_price": "390 €",
    "note_mail": "Premendo il pulsante si apre il vostro programma di posta con il messaggio già compilato. Se non si apre, scrivete direttamente a info@shaya-tech.com.",
    "mail": "Si è aperto il vostro programma di posta con il messaggio già compilato: premete Invia per completare.",
    "consent": "Ho letto l'<a href=\"/privacy.html\">informativa privacy</a>.",
}}


def path(lang, g):
    L = g["IT"] if lang == "it" else g["EN"]
    return f'{L["prefix"]}/{g["SVC_UI"][lang]["dir"]}/{P[lang]["slug"]}.html'


def table(cols, rows, label, lang):
    # numbers sit on the right; the first and the "how it is made" columns are text
    num = lambda i: ' class="n num"' if i and cols[i] != "How it is made" else ""
    th = "".join(f'<th scope="col"{num(i)}>{E(c)}</th>' for i, c in enumerate(cols))
    tr = "".join(f'<tr><th scope="row">{E(r[0])}</th>' + "".join(f"<td{num(i + 1)}>{E(v)}</td>" for i, v in enumerate(r[1:])) + "</tr>" for r in rows)
    la = ' lang="en"' if lang == "it" else ""
    return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{E(label)}"><table class="data mr-x"{la}><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def body(lang, g):
    p = P[lang]; L = g["IT"] if lang == "it" else g["EN"]; f = {**L["f"], **{k: p[k] for k in ("note_mail", "mail", "consent") if k in p}}; c = g["CONFIG"]; U = g["SVC_UI"][lang]
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    s5 = g["svc_url"](L, g["SERVICES"][4])
    req = "richiesta" if lang == "it" else "request"; smp = "esempio" if lang == "it" else "sample"
    spec = "".join(f'<div class="r"><dt>{E(k)}</dt><dd class="num">{E(v)}</dd></div>' for k, v in p["spec"])
    pairs = "".join(f'<li><p>{E(a)}</p><p>{E(b)}</p></li>' for a, b in p["pairs"])
    ids = ["pdf", "check", "excel", "channels"]
    tabs = "".join(f'<button role="tab" id="tab-{k}" aria-controls="pan-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" data-hash="{k}">{E(t)}</button>' for i, (k, t) in enumerate(zip(ids, p["tabs"])))
    dl = f'<div class="doc-foot"><a class="link" href="{p["pdf"]}">{E(p["pdf_l"])}</a><a class="link" href="{p["xlsx"]}" download>{E(p["xlsx_l"])}</a></div>'

    def shot(k, n, hidden):
        src = IMG + p[f"{n}_img"]
        return (f'<div class="panel-doc" role="tabpanel" id="pan-{k}" aria-labelledby="tab-{k}" tabindex="0"{hidden}>'
                f'<div class="mr-shot"><a href="{src}" aria-label="{E(p["img_l"])}: {E(p[n + "_h"])}"><img src="{src}" width="1075" height="1521" loading="lazy" decoding="async" alt="{E(p[n + "_alt"])}"></a>'
                f'<div><span class="pill">{E(p["flag"])}</span><h3>{E(p[n + "_h"])}</h3><ul class="mr-see">{li(p[n])}</ul></div></div>{dl}</div>')

    def sheet(k, n):
        return (f'<div class="panel-doc" role="tabpanel" id="pan-{k}" aria-labelledby="tab-{k}" tabindex="0" hidden>'
                f'<div class="doc-head"><div><h3>{E(p[n + "_h"])}</h3><p>{E(p[n + "_p"])}</p></div><span class="pill">{E(p["flag"])}</span></div>'
                f'{table(p[n + "_cols"], p[n + "_rows"], p[n + "_h"], lang)}{dl}</div>')

    files = "".join(
        f'<li><h3 translate="no">{E(fn)}</h3><p>{E(d)}</p><dl translate="no">' + "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in zip(cols, row)) + "</dl></li>"
        for fn, d, cols, row in p["files"])
    outs = "".join(f"<div><h3>{E(t)}</h3><p>{E(d)}</p></div>" for t, d in p["out"])
    ctl = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in p["ctl"])
    sc = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in p["sc"])
    lim = "".join(f"<li><p><strong>{E(a)}</strong> {E(b)}</p></li>" for a, b in p["lim"])
    run = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in p["run"])
    note = "" if c["formspree_id"] else f'<p class="form-note">{E(f["note_mail"])}</p>'
    return f'''<section class="page-head mr-head"><div class="wrap">
<p class="crumbs"><a href="{L["prefix"]}/{U["dir"]}/">{E(p["crumb"])}</a></p>
<div class="svc-page"><div class="doc mr-top">
<p class="svc-tag">{E(p["tag"])}</p>
<h1>{E(p["h1"])}</h1>
<p class="lede">{E(p["lede"])}</p>
<div class="actions"><a class="btn" href="#{req}">{E(p["cta"])}</a><a class="btn ghost" href="#{smp}">{E(p["cta2"])}</a></div>
<p class="mr-honest">{E(p["honest"])}</p>
</div>
<aside class="spec" aria-label="{E(p["name"])}"><dl>{spec}</dl><div class="cta"><p>{E(p["spec_note"])}</p></div></aside>
</div></div></section>

<section class="prices" aria-labelledby="prob-h"><div class="wrap">
<div class="sec-head"><h2 id="prob-h">{E(p["prob_h"])}</h2><p class="lede">{E(p["prob_lede"])}</p></div>
<div class="mr-pairs"><div class="mr-ph"><h3>{E(p["prob_a"])}</h3><h3>{E(p["prob_b"])}</h3></div><ul>{pairs}</ul></div>
</div></section>

<section id="{smp}" class="samples" aria-labelledby="smp-h"><div class="wrap">
<div class="sec-head"><h2 id="smp-h">{E(p["smp_h"])}</h2><p class="lede">{E(p["smp_lede"])}</p></div>
<div class="win" data-tabs><div class="win-bar"><span></span><span></span><span></span><div class="tabs" role="tablist" aria-label="{E(p["smp_h"])}">{tabs}</div></div>
{shot("pdf", "t1", "")}
{shot("check", "t2", " hidden")}
{sheet("excel", "x1")}
{sheet("channels", "x2")}
</div>
</div></section>

<section class="tools" aria-labelledby="in-h"><div class="wrap">
<div class="sec-head"><h2 id="in-h">{E(p["in_h"])}</h2><p class="lede">{E(p["in_lede"])}</p></div>
<ul class="mr-files">{files}</ul>
<ul class="ticks mr-notes">{li(p["in_notes"])}</ul>
<div class="mr-out">{outs}</div>
</div></section>

<section class="ai dark" aria-labelledby="ctl-h"><div class="wrap">
<div class="ai-top"><h2 id="ctl-h">{E(p["ctl_h"])}</h2><p class="lede">{E(p["ctl_lede"])}</p></div>
<ul class="mr-ctl">{ctl}</ul>
</div></section>

<section class="prices" aria-labelledby="sc-h"><div class="wrap">
<div class="sec-head"><h2 id="sc-h">{E(p["sc_h"])}</h2></div>
<div class="mr-scope"><dl>{sc}</dl><div class="mr-no"><h3>{E(p["no_h"])}</h3><ul>{li(p["no"])}</ul><p>{E(p["sep"])} <a href="{s5}">{E(p["sep_l"])}</a>.</p></div></div>
</div></section>

<section class="founder" aria-labelledby="lim-h"><div class="wrap">
<div class="mr-lim"><h2 id="lim-h">{E(p["lim_h"])}</h2><ul>{lim}</ul></div>
</div></section>

<section class="prices" aria-labelledby="run-h"><div class="wrap">
<div class="sec-head"><h2 id="run-h">{E(p["run_h"])}</h2><p class="lede">{E(p["run_note"])}</p></div>
<ol class="mr-run">{run}</ol>
<div class="mr-two"><div><h3>{E(p["acc_h"])}</h3><ol>{li(p["acc"])}</ol></div><div><h3>{E(p["you_h"])}</h3><ul>{li(p["you"])}</ul></div></div>
<div class="mr-care"><h3>{E(p["care_h"])}</h3><p>{E(p["care"])}</p></div>
</div></section>

<section id="{req}" class="contact-sec dark" aria-labelledby="req-h"><div class="wrap contact">
<div><h2 id="req-h">{E(p["req_h"])}</h2><p class="lede">{E(p["req_lede"])}</p><p class="mr-warn">{E(p["req_warn"])}</p>
<ul class="lines"><li><span class="k">{E(L["k_email"])}</span><a href="mailto:{c["email"]}">{c["email"]}</a></li></ul></div>
<form class="inquiry" novalidate data-fs="{E(c["formspree_id"])}" data-to="{c["email"]}" data-subject="{E(p["subject"])}" data-msg-ok="{E(f["ok"])}" data-msg-mail="{E(f["mail"])}" data-msg-err="{E(f["err"])}" data-msg-sending="{E(f["sending"])}">
<input type="hidden" name="topic" data-label="{E(f["topic"])}" value="{E(p["topic"])}">
<div class="row2">
<div class="field"><label for="f-name">{E(f["name"])}</label><input id="f-name" name="name" data-label="{E(f["name"])}" autocomplete="name" required></div>
<div class="field"><label for="f-company">{E(f["company"])}</label><input id="f-company" name="company" data-label="{E(f["company"])}" autocomplete="organization" required></div>
</div>
<div class="field"><label for="f-email">{E(f["email"])}</label><input id="f-email" name="email" data-label="{E(f["email"])}" type="email" autocomplete="email" spellcheck="false" required></div>
<div class="field"><label for="f-msg">{E(p["msg_l"])}</label><textarea id="f-msg" name="message" required></textarea></div>
<div class="hp" aria-hidden="true"><label>{E(f["hp"])}<input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
<label class="check"><input type="checkbox" name="privacy" required><span>{f["consent"]}</span></label>
<button class="btn" type="submit">{E(f["submit"])}</button>
{note}
<p class="form-status" role="status" aria-live="polite"></p>
</form>
</div></section>'''


def jsonld(lang, g):
    p = P[lang]; c = g["CONFIG"]; L = g["IT"] if lang == "it" else g["EN"]; U = g["SVC_UI"][lang]
    url = c["domain"] + path(lang, g)
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": p["name"], "description": p["desc"], "url": url, "inLanguage": lang, "areaServed": ["IT", "EU"],
           "provider": {"@type": "ProfessionalService", "name": "Shaya-Tech", "url": c["domain"] + L["prefix"] + "/"},
           "offers": {"@type": "Offer", "price": PRICE, "priceCurrency": "EUR"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Shaya-Tech", "item": c["domain"] + L["prefix"] + "/"},
              {"@type": "ListItem", "position": 2, "name": U["idx_h"], "item": c["domain"] + f'{L["prefix"]}/{U["dir"]}/'},
              {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]}]
    return CSS + "".join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)


def index_block(lang, g):
    """The pilot's own block at the end of the services list, apart from the seven services."""
    p = P[lang]
    return (f'<div class="idx-block"><div class="idx-head" style="grid-template-columns:minmax(0,1fr)"><div><h2>{E(p["idx_h"])}</h2><p>{E(p["idx_p"])}</p></div></div><ul class="svc-cards"><li><a href="{path(lang, g)}">'
            f'<span class="nm">{E(p["name"])}</span><span class="ds">{E(p["idx_ds"])}</span><span class="mt"><span>{E(p["idx_time"])}</span><strong class="num">{E(p["idx_price"])}</strong></span></a></li></ul></div>')


def write_pages(g):
    """Write both pages; return their paths for the sitemap."""
    out = []
    for lang, other in (("it", "en"), ("en", "it")):
        L = g["IT"] if lang == "it" else g["EN"]; p = P[lang]
        me = path(lang, g)
        g["write"](me, g["page"](L, p["seo"] + " | Shaya-Tech", p["desc"], me, path(other, g), body(lang, g), extra_head=jsonld(lang, g)))
        out.append(me)
    return out
