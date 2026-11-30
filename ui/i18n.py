"""Minimal dict-based i18n. No framework, just a lookup table."""

LANGUAGES = {"en": "English", "pl": "Polski", "no": "Norsk"}

NAV_ITEMS = ["today", "overview", "time", "clients", "receivables", "credit_notes", "liquidity", "balance", "profitability", "budget", "operations"]

TRANSLATIONS = {
    "app_title": {
        "en": "Norfingen Analytics",
        "pl": "Norfingen Analytics",
        "no": "Norfingen Analytics",
    },
    "measures": {"en": "Measures", "pl": "Miary", "no": "Målinger"},
    "measure_label": {"en": "Measure", "pl": "Miara", "no": "Mål"},
    "group_by": {"en": "Group by", "pl": "Grupuj wg", "no": "Grupper etter"},
    "granularity": {"en": "Granularity", "pl": "Ziarnistość", "no": "Granularitet"},
    "date_range": {"en": "Date range", "pl": "Zakres dat", "no": "Datoperiode"},
    "filters": {"en": "Filters", "pl": "Filtry", "no": "Filtre"},
    "company": {"en": "Company", "pl": "Firma", "no": "Selskap"},
    "location": {"en": "Location", "pl": "Lokalizacja", "no": "Sted"},
    "city": {"en": "City", "pl": "Miasto", "no": "By"},
    "segment": {"en": "Segment", "pl": "Segment", "no": "Segment"},
    "nace_name": {"en": "Industry", "pl": "Branża", "no": "Bransje"},
    "cost_bucket": {"en": "Cost type", "pl": "Typ kosztu", "no": "Kostnadstype"},
    "revenue": {"en": "Revenue", "pl": "Przychód", "no": "Inntekt"},
    "cost": {"en": "Cost", "pl": "Koszt", "no": "Kostnad"},
    "profit": {"en": "EBIT", "pl": "EBIT", "no": "EBIT"},
    "margin_pct": {"en": "EBIT margin %", "pl": "Marża EBIT %", "no": "EBIT-margin %"},
    "net_result": {"en": "Net result", "pl": "Wynik netto", "no": "Nettoresultat"},
    "net_margin_pct": {"en": "Net margin %", "pl": "Marża netto %", "no": "Netto margin %"},
    "ebitda": {"en": "EBITDA", "pl": "EBITDA", "no": "EBITDA"},
    "depreciation": {"en": "Depreciation", "pl": "Amortyzacja", "no": "Avskrivninger"},
    "financial_result": {"en": "Financial result", "pl": "Wynik finansowy", "no": "Finansresultat"},
    "tax": {"en": "Income tax", "pl": "Podatek dochodowy", "no": "Skattekostnad"},
    "extra_series": {"en": "Add to the chart", "pl": "Dodaj do wykresu", "no": "Legg til i diagrammet"},
    "order_count": {"en": "Orders", "pl": "Zamówienia", "no": "Ordrer"},
    "day": {"en": "Day", "pl": "Dzień", "no": "Dag"},
    "week": {"en": "Week", "pl": "Tydzień", "no": "Uke"},
    "month": {"en": "Month", "pl": "Miesiąc", "no": "Måned"},
    "quarter": {"en": "Quarter", "pl": "Kwartał", "no": "Kvartal"},
    "year": {"en": "Year", "pl": "Rok", "no": "År"},
    "map_view": {"en": "Map", "pl": "Mapa", "no": "Kart"},
    "breakdown": {"en": "Breakdown", "pl": "Podział", "no": "Fordeling"},
    "comparison": {"en": "Comparison", "pl": "Porównanie", "no": "Sammenligning"},
    "period_a": {"en": "Period A", "pl": "Okres A", "no": "Periode A"},
    "period_b": {"en": "Period B", "pl": "Okres B", "no": "Periode B"},
    "delta": {"en": "Delta", "pl": "Różnica", "no": "Endring"},
    "last_updated": {"en": "Last updated", "pl": "Ostatnia aktualizacja", "no": "Sist oppdatert"},
    "theme": {"en": "Theme", "pl": "Motyw", "no": "Tema"},
    "language": {"en": "Language", "pl": "Język", "no": "Språk"},
    "select_measure": {"en": "Select a measure", "pl": "Wybierz miarę", "no": "Velg en måling"},
    "top_companies": {"en": "Top companies", "pl": "Najlepsze firmy", "no": "Toppselskaper"},
    "over_time": {"en": "Over time", "pl": "W czasie", "no": "Over tid"},
    "partial_data": {"en": "partial", "pl": "częściowe", "no": "delvis"},
    # Nav
    "nav_today": {"en": "Today", "pl": "Dzisiaj", "no": "I dag"},
    "nav_overview": {"en": "Overview", "pl": "Przegląd", "no": "Oversikt"},
    "nav_time": {"en": "Time Analysis", "pl": "Analiza czasowa", "no": "Tidsanalyse"},
    "nav_clients": {"en": "Clients", "pl": "Klienci", "no": "Kunder"},
    "nav_operations": {"en": "Operations", "pl": "Operacje", "no": "Drift"},
    "nav_receivables": {"en": "Receivables", "pl": "Należności", "no": "Fordringer"},
    "nav_budget": {"en": "Budget", "pl": "Budżet", "no": "Budsjett"},
    "nav_credit_notes": {"en": "Credit notes", "pl": "Noty kredytowe", "no": "Kreditnotaer"},
    "nav_liquidity": {"en": "Liquidity", "pl": "Płynność", "no": "Likviditet"},
    "nav_balance": {"en": "Balance", "pl": "Bilans", "no": "Balanse"},
    "nav_profitability": {"en": "Profitability", "pl": "Rentowność", "no": "Lønnsomhet"},
    "bs_total_assets": {
        "en": 'Total assets',
        "pl": 'Suma aktywów',
        "no": 'Sum eiendeler',
    },
    "bs_total_equity": {
        "en": 'Total equity',
        "pl": 'Kapitał własny',
        "no": 'Sum egenkapital',
    },
    "bs_equity_ratio": {
        "en": 'Equity ratio',
        "pl": 'Wskaźnik kapitału własnego',
        "no": 'Egenkapitalandel',
    },
    "bs_net_debt": {
        "en": 'Net debt',
        "pl": 'Dług netto',
        "no": 'Netto gjeld',
    },
    "bs_net_debt_note": {
        "en": 'Owner loan minus cash; negative = more cash than debt',
        "pl": 'Pożyczka właściciela minus gotówka; wartość ujemna = więcej gotówki niż długu',
        "no": 'Eierlån minus kontanter; negativ = mer kontanter enn gjeld',
    },
    "bs_as_of": {
        "en": 'Balance at the end of {month} (latest full month)',
        "pl": 'Stan na koniec {month} (ostatni pełny miesiąc)',
        "no": 'Balanse ved utgangen av {month} (siste hele måned)',
    },
    "bs_assets_chart": {
        "en": 'Assets by type',
        "pl": 'Aktywa według rodzaju',
        "no": 'Eiendeler etter type',
    },
    "bs_liab_equity_chart": {
        "en": 'Liabilities and equity',
        "pl": 'Zobowiązania i kapitał własny',
        "no": 'Gjeld og egenkapital',
    },
    "bs_fixed_assets_chart": {
        "en": 'Fixed assets: cost and accumulated depreciation',
        "pl": 'Środki trwałe: wartość początkowa i umorzenie',
        "no": 'Anleggsmidler: kostpris og akkumulerte avskrivninger',
    },
    "bs_fixed_cost": {
        "en": 'Cost (1200)',
        "pl": 'Wartość początkowa (1200)',
        "no": 'Kostpris (1200)',
    },
    "bs_fixed_acc_dep": {
        "en": 'Accumulated depreciation (1209)',
        "pl": 'Umorzenie (1209)',
        "no": 'Akkumulerte avskrivninger (1209)',
    },
    "bs_fixed_net": {
        "en": 'Net book value',
        "pl": 'Wartość netto',
        "no": 'Bokført verdi',
    },
    "bs_fixed_assets_net": {
        "en": 'Fixed assets (net)',
        "pl": 'Środki trwałe (netto)',
        "no": 'Anleggsmidler (netto)',
    },
    "bs_receivables": {
        "en": 'Receivables',
        "pl": 'Należności',
        "no": 'Kundefordringer',
    },
    "bs_cash": {
        "en": 'Cash',
        "pl": 'Gotówka',
        "no": 'Kontanter',
    },
    "bs_other_assets": {
        "en": 'Other assets',
        "pl": 'Pozostałe aktywa',
        "no": 'Andre eiendeler',
    },
    "bs_long_term_debt": {
        "en": 'Owner loan',
        "pl": 'Pożyczka właściciela',
        "no": 'Eierlån',
    },
    "bs_trade_payables": {
        "en": 'Trade payables',
        "pl": 'Zobowiązania handlowe',
        "no": 'Leverandørgjeld',
    },
    "bs_tax_payable": {
        "en": 'Income tax payable',
        "pl": 'Podatek dochodowy do zapłaty',
        "no": 'Betalbar skatt',
    },
    "bs_vat_net": {
        "en": 'VAT (net)',
        "pl": 'VAT (netto)',
        "no": 'MVA (netto)',
    },
    "bs_payroll_and_pension": {
        "en": 'Payroll and pension',
        "pl": 'Wynagrodzenia i emerytury',
        "no": 'Lønn og pensjon',
    },
    "bs_other_liabilities": {
        "en": 'Other liabilities',
        "pl": 'Pozostałe zobowiązania',
        "no": 'Annen gjeld',
    },
    "bs_share_capital": {
        "en": 'Share capital',
        "pl": 'Kapitał zakładowy',
        "no": 'Aksjekapital',
    },
    "bs_retained_earnings": {
        "en": 'Retained earnings',
        "pl": 'Zyski zatrzymane',
        "no": 'Opptjent egenkapital',
    },
    "bs_result_ytd": {
        "en": 'Result year to date',
        "pl": 'Wynik od początku roku',
        "no": 'Resultat hittil i år',
    },
    "bs_check_ok": {
        "en": 'Balance check: max |assets − liabilities − equity| = {value} kr over {n} months — balanced.',
        "pl": 'Kontrola bilansu: maks. |aktywa − zobowiązania − kapitał| = {value} kr w {n} miesiącach — bilans zgodny.',
        "no": 'Balansekontroll: maks. |eiendeler − gjeld − egenkapital| = {value} kr over {n} måneder — i balanse.',
    },
    "bs_check_bad": {
        "en": 'Balance check FAILED: max |assets − liabilities − equity| = {value} kr over {n} months.',
        "pl": 'Kontrola bilansu NIEUDANA: maks. |aktywa − zobowiązania − kapitał| = {value} kr w {n} miesiącach.',
        "no": 'Balansekontroll FEILET: maks. |eiendeler − gjeld − egenkapital| = {value} kr over {n} måneder.',
    },
    "bs_open_note": {
        "en": 'The month in progress is shaded: its payroll and COGS are booked at month end, so its equity and cash are not final.',
        "pl": 'Miesiąc w toku jest zacieniony: wynagrodzenia i COGS są księgowane na koniec miesiąca, więc jego kapitał i gotówka nie są ostateczne.',
        "no": 'Måneden som pågår er skravert: lønn og COGS bokføres ved månedsslutt, så egenkapital og kontanter er ikke endelige.',
    },
    "bs_footnote": {
        "en": 'Equity is negative at the start because of the start-up loss, financed by the owner loan. Retained earnings are the results of earlier calendar years (the ledger is not closed); the current year sits in “Result year to date”. Balances are cumulative since the first voucher; the year selector only slices the view.',
        "pl": 'Kapitał własny jest ujemny na początku z powodu straty z okresu rozruchu, sfinansowanej pożyczką właściciela. Zyski zatrzymane to wyniki poprzednich lat kalendarzowych (księgi nie są zamykane); bieżący rok jest w pozycji „Wynik od początku roku”. Salda są narastające od pierwszego dokumentu; wybór roku tylko zawęża widok.',
        "no": 'Egenkapitalen er negativ i starten på grunn av oppstartstapet, finansiert av eierlånet. Opptjent egenkapital er resultatene fra tidligere kalenderår (regnskapet er ikke avsluttet); inneværende år ligger i «Resultat hittil i år». Saldoene er kumulative fra første bilag; årsvelgeren avgrenser bare visningen.',
    },
    "bs_no_full_month": {
        "en": 'No full month in the selected year yet.',
        "pl": 'W wybranym roku nie ma jeszcze pełnego miesiąca.',
        "no": 'Ingen hel måned i valgt år ennå.',
    },
    # Profitability page
    "prf_customers": {"en": "Customer profitability", "pl": "Rentowność klientów", "no": "Kundelønnsomhet"},
    "prf_method_note": {
        "en": "Contribution = revenue − pass-through COGS (4291/4292, allocated pro rata to revenue) − direct labor "
              "(billable hours × loaded hourly cost, tied to ledger labor). Cost postings carry no customer, so this is "
              "a model. Not included: equipment (4290), operating costs, internal hours. Full months only.",
        "pl": "Wkład = przychód − COGS przelotowy (4291/4292, rozdzielony proporcjonalnie do przychodu) − bezpośrednia "
              "praca (godziny fakturowalne × pełny koszt godziny, zgodny z księgą). Księgowania kosztów nie mają klienta, "
              "więc to model. Nie uwzględnia: sprzętu (4290), kosztów operacyjnych, godzin wewnętrznych. Tylko pełne miesiące.",
        "no": "Bidrag = inntekt − gjennomstrømmings-COGS (4291/4292, fordelt forholdsmessig etter inntekt) − direkte arbeid "
              "(fakturerbare timer × fullt timekostnad, avstemt mot hovedbok). Kostnadsposteringer har ingen kunde, så dette "
              "er en modell. Ikke med: utstyr (4290), driftskostnader, interne timer. Kun hele måneder.",
    },
    "prf_cogs_alloc": {"en": "COGS (allocated)", "pl": "COGS (rozdzielony)", "no": "COGS (fordelt)"},
    "prf_labor": {"en": "Direct labor", "pl": "Praca bezpośrednia", "no": "Direkte arbeid"},
    "prf_contribution": {"en": "Contribution", "pl": "Wkład", "no": "Bidrag"},
    "prf_contribution_pct": {"en": "Contribution %", "pl": "Wkład %", "no": "Bidrag %"},
    "prf_billable_hours": {"en": "Billable hours", "pl": "Godziny fakturowalne", "no": "Fakturerbare timer"},
    "prf_internal_hours": {"en": "Internal hours", "pl": "Godziny wewnętrzne", "no": "Interne timer"},
    "prf_revenue_per_hour": {"en": "Revenue / billable hour", "pl": "Przychód / godz. fakturowalna", "no": "Inntekt / fakturerbar time"},
    "prf_top_contribution": {"en": "Top 15 customers by contribution", "pl": "Top 15 klientów wg wkładu", "no": "Topp 15 kunder etter bidrag"},
    "prf_utilization": {"en": "Utilization per employee", "pl": "Wykorzystanie czasu per pracownik", "no": "Utnyttelse per ansatt"},
    "prf_utilization_pct": {"en": "Utilization %", "pl": "Wykorzystanie %", "no": "Utnyttelse %"},
    "prf_utilization_note": {
        "en": "Utilization = billable ÷ (billable + internal) hours. Invoices are fixed monthly lines, not hours, so there is no billed-hours figure per employee to compare against.",
        "pl": "Wykorzystanie = godziny fakturowalne ÷ (fakturowalne + wewnętrzne). Faktury to stałe miesięczne pozycje, nie godziny, więc nie ma fakturowanych godzin per pracownik do porównania.",
        "no": "Utnyttelse = fakturerbare ÷ (fakturerbare + interne) timer. Fakturaer er faste månedslinjer, ikke timer, så det finnes ingen fakturerte timer per ansatt å sammenligne med.",
    },
    "prf_cost_by_category": {"en": "Cost by category per month", "pl": "Koszty wg kategorii miesięcznie", "no": "Kostnad per kategori per måned"},
    "prf_cat_cogs": {"en": "Pass-through COGS (4291/4292)", "pl": "COGS przelotowy (4291/4292)", "no": "Gjennomstrømmings-COGS (4291/4292)"},
    "prf_cat_equipment": {"en": "Equipment, cash purchases (4290)", "pl": "Sprzęt, zakupy gotówkowe (4290)", "no": "Utstyr, kontantkjøp (4290)"},
    "prf_cat_labor": {"en": "Labor (5xxx)", "pl": "Wynagrodzenia (5xxx)", "no": "Lønn (5xxx)"},
    "prf_cat_operating": {"en": "Operating cost (6000–7999)", "pl": "Koszty operacyjne (6000–7999)", "no": "Driftskostnader (6000–7999)"},
    "prf_cost_note": {
        "en": "Payroll and COGS are booked at month end, so the month in progress shows only part of its costs.",
        "pl": "Wynagrodzenia i COGS są księgowane na koniec miesiąca, więc miesiąc w toku pokazuje tylko część kosztów.",
        "no": "Lønn og COGS bokføres ved månedsslutt, så måneden som pågår viser bare deler av kostnadene.",
    },
    # Liquidity & financing page
    "liq_bank_balance": {"en": "Bank balance", "pl": "Saldo bankowe", "no": "Banksaldo"},
    "liq_as_of": {"en": "as of {date}", "pl": "stan na {date}", "no": "per {date}"},
    "liq_bank_open_note": {
        "en": "payroll and COGS for the current month are not booked yet",
        "pl": "wynagrodzenia i COGS za bieżący miesiąc nie są jeszcze zaksięgowane",
        "no": "lønn og COGS for inneværende måned er ikke bokført ennå",
    },
    "liq_bank_hidden_note": {
        "en": "{month} (month in progress) is not plotted: payroll and COGS are booked at month end, so its balance is not comparable. The tile shows the current balance.",
        "pl": "{month} (miesiąc w toku) nie jest na wykresie: wynagrodzenia i COGS są księgowane na koniec miesiąca, więc jego saldo nie jest porównywalne. Kafelek pokazuje aktualne saldo.",
        "no": "{month} (måned pågår) er ikke tegnet: lønn og COGS bokføres ved månedsslutt, så saldoen er ikke sammenlignbar. Flisen viser gjeldende saldo.",
    },
    "liq_min_balance": {"en": "Lowest balance", "pl": "Najniższe saldo", "no": "Laveste saldo"},
    "liq_on": {"en": "on", "pl": "w dniu", "no": "den"},
    "liq_bank_title": {"en": "Bank balance (month end)", "pl": "Saldo bankowe (koniec miesiąca)", "no": "Banksaldo (månedsslutt)"},
    "liq_min_marker": {"en": "Lowest day", "pl": "Najniższy dzień", "no": "Laveste dag"},
    "liq_loan_outstanding": {"en": "Owner loan outstanding", "pl": "Pożyczka od właściciela — saldo", "no": "Eierlån — utestående"},
    "liq_loan_section": {"en": "Owner loan", "pl": "Pożyczka od właściciela", "no": "Eierlån"},
    "liq_repaid": {"en": "Repaid", "pl": "Spłacona", "no": "Nedbetalt"},
    "liq_last_instalment": {
        "en": "last instalment {month}", "pl": "ostatnia rata {month}", "no": "siste avdrag {month}",
    },
    "liq_principal_repaid": {"en": "Principal repaid", "pl": "Spłacony kapitał", "no": "Betalt avdrag"},
    "liq_interest": {"en": "Interest", "pl": "Odsetki", "no": "Renter"},
    "liq_principal_vs_interest": {"en": "Principal vs interest per month", "pl": "Kapitał vs odsetki miesięcznie", "no": "Avdrag og renter per måned"},
    "liq_financing_structure": {"en": "Financing structure at start", "pl": "Struktura finansowania na starcie", "no": "Finansieringsstruktur ved oppstart"},
    "liq_share_capital": {"en": "Share capital", "pl": "Kapitał zakładowy", "no": "Aksjekapital"},
    "liq_owner_loan": {"en": "Owner loan", "pl": "Pożyczka od właściciela", "no": "Eierlån"},
    "liq_loan_share": {"en": "Loan share of financing", "pl": "Udział pożyczki w finansowaniu", "no": "Lånets andel av finansiering"},
    "liq_loan_repaid_note": {
        "en": "The owner loan is fully repaid (60 instalments, last in 2025-12).",
        "pl": "Pożyczka od właściciela jest w całości spłacona (60 rat, ostatnia w 2025-12).",
        "no": "Eierlånet er fullt tilbakebetalt (60 avdrag, siste 2025-12).",
    },
    "liq_vat_section": {"en": "VAT", "pl": "VAT", "no": "MVA"},
    "liq_output_vat": {"en": "Output VAT (2700)", "pl": "VAT należny (2700)", "no": "Utgående MVA (2700)"},
    "liq_input_vat": {"en": "Input VAT (2710)", "pl": "VAT naliczony (2710)", "no": "Inngående MVA (2710)"},
    "liq_vat_to_pay": {"en": "VAT to pay", "pl": "VAT do zapłaty", "no": "MVA til betaling"},
    "liq_due": {"en": "due", "pl": "termin", "no": "forfall"},
    "liq_vat_accruing": {"en": "VAT accruing, term in progress", "pl": "VAT narastający, termin w toku", "no": "MVA påløpt, termin pågår"},
    "liq_vat_accruing_note": {
        "en": "Estimate: input VAT on COGS is booked at month end, so the final amount will be lower.",
        "pl": "Szacunek: VAT naliczony od COGS jest księgowany na koniec miesiąca, więc kwota końcowa będzie niższa.",
        "no": "Estimat: inngående MVA på COGS bokføres ved månedsslutt, så endelig beløp blir lavere.",
    },
    "liq_vat_settlements": {"en": "VAT settlements", "pl": "Rozliczenia VAT", "no": "MVA-oppgjør"},
    "liq_vat_partial_note": {
        "en": "Month in progress: input VAT on COGS is booked at month end, so the last month's input VAT is incomplete.",
        "pl": "Miesiąc w toku: VAT naliczony od COGS jest księgowany na koniec miesiąca, więc VAT naliczony za ostatni miesiąc jest niepełny.",
        "no": "Måned pågår: inngående MVA på COGS bokføres ved månedsslutt, så siste måneds inngående MVA er ufullstendig.",
    },
    "liq_term": {"en": "Term", "pl": "Termin", "no": "Termin"},
    "liq_period": {"en": "Period", "pl": "Okres", "no": "Periode"},
    "liq_balance": {"en": "To pay / refund", "pl": "Do zapłaty / zwrot", "no": "Å betale / refusjon"},
    "liq_payment_date": {"en": "Payment date", "pl": "Data płatności", "no": "Betalingsdato"},
    "liq_cogs_section": {"en": "COGS payables", "pl": "Zobowiązania COGS", "no": "COGS-forpliktelser"},
    "liq_cogs_unpaid": {"en": "Unpaid COGS payables", "pl": "Niezapłacone zobowiązania COGS", "no": "Ubetalte COGS-forpliktelser"},
    "liq_accrual_date": {"en": "Accrued", "pl": "Zaksięgowano", "no": "Påløpt"},
    "liq_due_date": {"en": "Due date", "pl": "Termin płatności", "no": "Forfallsdato"},
    "liq_paid_date": {"en": "Paid on", "pl": "Zapłacono", "no": "Betalt"},
    "liq_description": {"en": "Description", "pl": "Opis", "no": "Beskrivelse"},
    "liq_net": {"en": "Net", "pl": "Netto", "no": "Netto"},
    "liq_vat": {"en": "VAT", "pl": "VAT", "no": "MVA"},
    "liq_gross": {"en": "Gross", "pl": "Brutto", "no": "Brutto"},
    # Receivables page
    "rcv_outstanding": {"en": "Outstanding", "pl": "Do zapłaty", "no": "Utestående"},
    "rcv_overdue_amount": {"en": "Overdue", "pl": "Po terminie", "no": "Forfalt"},
    "rcv_written_off_net": {"en": "Written off (net)", "pl": "Spisane (netto)", "no": "Tapsført (netto)"},
    "rcv_written_off_gross": {"en": "Written off (gross)", "pl": "Spisane (brutto)", "no": "Tapsført (brutto)"},
    "rcv_paid_late_count": {"en": "Paid late", "pl": "Zapłacone z opóźnieniem", "no": "Betalt for sent"},
    "rcv_inv_short": {"en": "inv.", "pl": "fakt.", "no": "fakt."},
    "rcv_status_split2": {
        "en": "Unpaid, credited and written-off invoices (paid not shown)",
        "pl": "Faktury niezapłacone, skorygowane i spisane (bez zapłaconych)",
        "no": "Ubetalte, kreditterte og avskrevne fakturaer (betalte vises ikke)",
    },
    "rcv_invoice_value": {
        "en": "Invoice value (kr)",
        "pl": "Wartość faktur (kr)",
        "no": "Fakturaverdi (kr)",
    },
    "rcv_paid_not_shown": {
        "en": "Paid: {n} invoices · {amount} (about 96 % of the value, left out so the other statuses stay readable).",
        "pl": "Zapłacone: {n} faktur · {amount} (ok. 96 % wartości, pominięte, żeby pozostałe statusy były czytelne).",
        "no": "Betalt: {n} fakturaer · {amount} (omtrent 96 % av verdien, utelatt for at de andre statusene skal være lesbare).",
    },
    "rcv_status_help": {
        "en": "Open = issued, not yet due. Overdue = past the due date and unpaid. Credited = fully corrected by a credit note. Written off = unpaid and booked as a loss (account 7830).",
        "pl": "Otwarte = wystawione, przed terminem. Przeterminowane = po terminie i niezapłacone. Skorygowane = w całości skorygowane notą kredytową. Spisane = niezapłacone i zaksięgowane jako strata (konto 7830).",
        "no": "Åpen = utstedt, ikke forfalt. Forfalt = over forfall og ubetalt. Kreditert = fullt korrigert med kreditnota. Avskrevet = ubetalt og bokført som tap (konto 7830).",
    },
    "rcv_ageing2": {
        "en": "Overdue invoices by days past due (outstanding amount)",
        "pl": "Faktury przeterminowane wg dni po terminie (kwota do zapłaty)",
        "no": "Forfalte fakturaer etter dager over forfall (utestående beløp)",
    },
    "rcv_days": {
        "en": "days",
        "pl": "dni",
        "no": "dager",
    },
    "rcv_not_due_note": {
        "en": "Not yet due: {n} invoices · {amount} outstanding (not in the chart: it would dwarf the overdue buckets). Overdue buckets show the outstanding amount of invoices past their due date.",
        "pl": "Przed terminem: {n} faktur · {amount} do zapłaty (poza wykresem: przytłoczyłoby przeterminowane przedziały). Przedziały pokazują kwotę do zapłaty faktur po terminie.",
        "no": "Ikke forfalt: {n} fakturaer · {amount} utestående (ikke i diagrammet: det ville overskygget de forfalte intervallene). Intervallene viser utestående beløp for fakturaer over forfall.",
    },
    "rcv_status_split": {"en": "Invoices by status", "pl": "Faktury wg statusu", "no": "Fakturaer etter status"},
    "rcv_invoices": {"en": "invoices", "pl": "faktur", "no": "fakturaer"},
    "rcv_ageing": {"en": "Ageing of unpaid invoices", "pl": "Wiekowanie niezapłaconych faktur", "no": "Aldersfordeling av ubetalte fakturaer"},
    "rcv_not_due": {"en": "Not yet due", "pl": "Przed terminem", "no": "Ikke forfalt"},
    "rcv_days_past_due": {"en": "Days past due", "pl": "Dni po terminie", "no": "Dager over forfall"},
    "rcv_top_late": {"en": "Top customers by late payments", "pl": "Klienci wg opóźnionych płatności", "no": "Kunder etter sene betalinger"},
    "rcv_top_outstanding": {"en": "Top customers by outstanding amount", "pl": "Klienci wg kwoty do zapłaty", "no": "Kunder etter utestående beløp"},
    "rcv_late_payments": {"en": "Late payments", "pl": "Opóźnione płatności", "no": "Sene betalinger"},
    "rcv_paid_invoices": {"en": "Paid invoices", "pl": "Zapłacone faktury", "no": "Betalte fakturaer"},
    "rcv_unpaid_invoices": {"en": "Unpaid invoices", "pl": "Niezapłacone faktury", "no": "Ubetalte fakturaer"},
    "rcv_write_offs": {"en": "Write-offs per month", "pl": "Odpisy na straty w miesiącach", "no": "Tapsføringer per måned"},
    "rcv_monthly": {"en": "Per month", "pl": "W miesiącu", "no": "Per måned"},
    "rcv_running_total": {"en": "Running total", "pl": "Narastająco", "no": "Akkumulert"},
    "rcv_no_write_offs": {"en": "No write-offs in this period.", "pl": "Brak odpisów w tym okresie.", "no": "Ingen tapsføringer i denne perioden."},
    "rcv_pending_note": {
        "en": "Overdue includes {n} invoice(s) ({amount}) already flagged as bad debt: they stay Overdue until the write-off is booked, planned {date}.",
        "pl": "Po terminie obejmuje {n} fakt. ({amount}) już uznanych za nieściągalne: pozostają „po terminie” do zaksięgowania odpisu, planowanego na {date}.",
        "no": "Forfalt inkluderer {n} faktura(er) ({amount}) som allerede er vurdert som tap: de forblir Forfalt til tapsføringen er bokført, planlagt {date}.",
    },
    "rcv_pending_title": {"en": "Pending write-offs", "pl": "Odpisy oczekujące", "no": "Ventende tapsføringer"},
    "rcv_pending_amount": {"en": "Amount (gross)", "pl": "Kwota (brutto)", "no": "Beløp (brutto)"},
    "rcv_planned_writeoff": {"en": "Planned write-off", "pl": "Planowany odpis", "no": "Planlagt tapsføring"},
    "rcv_reconciled": {
        "en": "Reconciled: written off on the invoices (net {amount}) = ledger account 7830; outstanding = ledger account 1500 ({outstanding}).",
        "pl": "Zgodne: spisane na fakturach (netto {amount}) = konto 7830 w księdze; do zapłaty = konto 1500 w księdze ({outstanding}).",
        "no": "Avstemt: tapsført på fakturaene (netto {amount}) = hovedbokkonto 7830; utestående = hovedbokkonto 1500 ({outstanding}).",
    },
    "rcv_not_reconciled": {
        "en": "Written-off invoices (net {inv}) do not match ledger account 7830 ({gl}); difference {diff}.",
        "pl": "Spisane faktury (netto {inv}) nie zgadzają się z kontem 7830 w księdze ({gl}); różnica {diff}.",
        "no": "Tapsførte fakturaer (netto {inv}) stemmer ikke med hovedbokkonto 7830 ({gl}); differanse {diff}.",
    },
    "rcv_gross_note": {
        "en": "Outstanding and Overdue are what customers still owe (incl. VAT), after credit notes and instalments already paid. The status chart shows invoice face values. Written off (net) is account 7830 in the ledger and equals the end of the chart below; Written off (gross) adds the VAT reversed with it. Only booked write-offs count.",
        "pl": "Do zapłaty i Po terminie to kwoty, które klienci jeszcze winni (z VAT), po korektach i już wpłaconych ratach. Wykres statusów pokazuje wartości faktur. Spisane (netto) to konto 7830 w księdze i równa się końcowi wykresu poniżej; Spisane (brutto) dodaje korygowany z nim VAT. Liczą się tylko zaksięgowane odpisy.",
        "no": "Utestående og Forfalt er det kundene fortsatt skylder (inkl. MVA), etter kreditnotaer og innbetalte avdrag. Statusdiagrammet viser fakturaenes pålydende. Tapsført (netto) er konto 7830 i hovedboken og tilsvarer slutten av diagrammet under; Tapsført (brutto) legger til MVA som reverseres. Kun bokførte tapsføringer teller.",
    },
    "rcv_partial_title": {"en": "Partially paid invoices", "pl": "Faktury zapłacone częściowo", "no": "Delvis betalte fakturaer"},
    "rcv_partial_note": {
        "en": "{n} invoice(s) are partly paid: {paid} received, {open} still open. The second instalment follows 7–21 days after the first.",
        "pl": "{n} fakt. zapłacono częściowo: wpłynęło {paid}, nadal otwarte {open}. Druga rata przychodzi 7–21 dni po pierwszej.",
        "no": "{n} faktura(er) er delvis betalt: {paid} mottatt, {open} fortsatt åpent. Andre avdrag kommer 7–21 dager etter det første.",
    },
    "rcv_paid_so_far": {"en": "Paid so far", "pl": "Dotąd zapłacono", "no": "Betalt så langt"},
    "rcv_first_payment": {"en": "First payment", "pl": "Pierwsza wpłata", "no": "Første betaling"},
    "rcv_open_amount": {"en": "Still open", "pl": "Nadal otwarte", "no": "Fortsatt åpent"},
    "rcv_wo_invoices_title": {"en": "Written-off invoices", "pl": "Faktury spisane w straty", "no": "Tapsførte fakturaer"},
    "rcv_invoice_gross": {"en": "Invoice (gross)", "pl": "Faktura (brutto)", "no": "Faktura (brutto)"},
    "rcv_written_off_amt": {"en": "Written off (gross)", "pl": "Spisano (brutto)", "no": "Tapsført (brutto)"},
    "rcv_dividend": {"en": "Dividend from estate", "pl": "Dywidenda z masy upadłościowej", "no": "Utbytte fra boet"},
    "rcv_invoice_date": {"en": "Invoice date", "pl": "Data faktury", "no": "Fakturadato"},
    "rcv_wo_note": {
        "en": "Where a claim was lodged in a bankruptcy estate, only the lost part is written off; the dividend the estate paid later is shown separately and is not part of the write-off.",
        "pl": "Gdy zgłoszono wierzytelność do masy upadłościowej, spisywana jest tylko utracona część; dywidenda wypłacona później przez masę jest pokazana osobno i nie wchodzi do odpisu.",
        "no": "Der et krav er meldt i et konkursbo, tapsføres bare den tapte delen; utbyttet boet senere betalte vises separat og inngår ikke i tapsføringen.",
    },
    "cn_count": {"en": "Credit notes", "pl": "Liczba not", "no": "Antall kreditnotaer"},
    "cn_share_invoices": {"en": "Share of invoices", "pl": "Udział w fakturach", "no": "Andel av fakturaer"},
    "cn_share_note": {"en": "{n} invoices issued", "pl": "wystawiono {n} faktur", "no": "{n} fakturaer utstedt"},
    "cn_net_credited": {"en": "Net credited", "pl": "Skorygowano netto", "no": "Kreditert netto"},
    "cn_full_notes": {"en": "Full credit notes", "pl": "Noty całościowe", "no": "Hele kreditnotaer"},
    "cn_full_note": {"en": "{pct} of all notes", "pl": "{pct} wszystkich not", "no": "{pct} av alle kreditnotaer"},
    "cn_over_time_month": {"en": "Credited per month (net)", "pl": "Skorygowano w miesiącach (netto)", "no": "Kreditert per måned (netto)"},
    "cn_over_time_quarter": {"en": "Credited per quarter (net)", "pl": "Skorygowano w kwartałach (netto)", "no": "Kreditert per kvartal (netto)"},
    "cn_share_by_year": {"en": "Credited as a share of invoiced revenue, per year", "pl": "Korekty jako udział w zafakturowanym przychodzie, wg lat", "no": "Kreditert som andel av fakturert inntekt, per år"},
    "cn_share_by_year_note": {"en": "Full months only; invoiced revenue = net revenue + credit notes.", "pl": "Tylko pełne miesiące; przychód zafakturowany = przychód netto + noty kredytowe.", "no": "Kun hele måneder; fakturert inntekt = nettoinntekt + kreditnotaer."},
    "cn_by_reason": {"en": "Credited by reason (net)", "pl": "Skorygowano wg powodu (netto)", "no": "Kreditert etter årsak (netto)"},
    "cn_top_customers": {"en": "Top customers by credited amount (net)", "pl": "Klienci wg skorygowanej kwoty (netto)", "no": "Kunder etter kreditert beløp (netto)"},
    "cn_table_title": {"en": "Credit notes", "pl": "Noty kredytowe", "no": "Kreditnotaer"},
    "cn_credit_date": {"en": "Credit date", "pl": "Data noty", "no": "Kreditdato"},
    "cn_invoice_date": {"en": "Invoice date", "pl": "Data faktury", "no": "Fakturadato"},
    "cn_net": {"en": "Net", "pl": "Netto", "no": "Netto"},
    "cn_gross": {"en": "Gross", "pl": "Brutto", "no": "Brutto"},
    "cn_type": {"en": "Type", "pl": "Rodzaj", "no": "Type"},
    "cn_full": {"en": "Full", "pl": "Całość", "no": "Hel"},
    "cn_partial": {"en": "Partial", "pl": "Część", "no": "Delvis"},
    "cn_reason": {"en": "Reason", "pl": "Powód", "no": "Årsak"},
    "cn_notes_total": {"en": "Notes", "pl": "Noty", "no": "Kreditnotaer"},
    "cn_none": {"en": "No credit notes in this period.", "pl": "Brak not kredytowych w tym okresie.", "no": "Ingen kreditnotaer i denne perioden."},
    "cn_footnote": {
        "en": "A credit note is issued after the invoice and before the customer pays, so the customer pays the reduced amount. Revenue is net of credit notes (booked in the month of the credit date); a full note cancels the invoice (status Credited).",
        "pl": "Nota kredytowa jest wystawiana po fakturze i przed zapłatą klienta, więc klient płaci kwotę pomniejszoną. Przychód jest netto po notach (księgowanych w miesiącu daty noty); nota całościowa anuluje fakturę (status Skorygowana).",
        "no": "En kreditnota utstedes etter fakturaen og før kunden betaler, så kunden betaler det reduserte beløpet. Inntekt er netto etter kreditnotaer (bokført i måneden for kreditdatoen); en hel kreditnota annullerer fakturaen (status Kreditert).",
    },
    "pb_title": {"en": "Payment behaviour", "pl": "Zachowania płatnicze", "no": "Betalingsatferd"},
    "pb_late_share": {"en": "Paid late", "pl": "Zapłacone po terminie", "no": "Betalt etter forfall"},
    "pb_late_share_note": {"en": "{n} of {total} paid invoices", "pl": "{n} z {total} zapłaconych faktur", "no": "{n} av {total} betalte fakturaer"},
    "pb_avg_delay": {"en": "Average delay", "pl": "Średnie opóźnienie", "no": "Gjennomsnittlig forsinkelse"},
    "pb_avg_delay_note": {"en": "late invoices, median {median} days", "pl": "faktury po terminie, mediana {median} dni", "no": "forsinkede fakturaer, median {median} dager"},
    "pb_days": {"en": "{n} days", "pl": "{n} dni", "no": "{n} dager"},
    "pb_instalments": {"en": "Paid in instalments", "pl": "Płacone w ratach", "no": "Betalt i avdrag"},
    "pb_instalments_note": {"en": "invoices with two payments", "pl": "faktur z dwiema wpłatami", "no": "fakturaer med to innbetalinger"},
    "pb_interest": {"en": "Default interest received", "pl": "Odsetki za zwłokę otrzymane", "no": "Mottatte forsinkelsesrenter"},
    "pb_interest_note": {"en": "{n} payments", "pl": "{n} wpłat", "no": "{n} innbetalinger"},
    "pb_distribution": {"en": "Days from due date to payment", "pl": "Dni od terminu do zapłaty", "no": "Dager fra forfall til betaling"},
    "pb_on_time": {"en": "On time", "pl": "W terminie", "no": "I tide"},
    "pb_1_7": {"en": "1–7 days", "pl": "1–7 dni", "no": "1–7 dager"},
    "pb_8_14": {"en": "8–14 days", "pl": "8–14 dni", "no": "8–14 dager"},
    "pb_15_plus": {"en": "15+ days", "pl": "15+ dni", "no": "15+ dager"},
    "pb_invoices": {"en": "Invoices", "pl": "Faktury", "no": "Fakturaer"},
    "pb_late_by_year": {"en": "Share paid late, per year of payment", "pl": "Udział zapłat po terminie, wg roku płatności", "no": "Andel betalt etter forfall, per betalingsår"},
    "pb_chronic": {"en": "Customers that pay late most often", "pl": "Klienci najczęściej płacący po terminie", "no": "Kunder som oftest betaler sent"},
    "pb_late_pct": {"en": "Late, %", "pl": "Po terminie, %", "no": "Sent, %"},
    "pb_late_n": {"en": "Late invoices", "pl": "Faktury po terminie", "no": "Forsinkede fakturaer"},
    "pb_paid_n": {"en": "Paid invoices", "pl": "Zapłacone faktury", "no": "Betalte fakturaer"},
    "pb_avg_days": {"en": "Avg delay (days)", "pl": "Śr. opóźnienie (dni)", "no": "Snitt forsinkelse (dager)"},
    "pb_instalments_title": {"en": "Invoices paid in two instalments", "pl": "Faktury zapłacone w dwóch ratach", "no": "Fakturaer betalt i to avdrag"},
    "pb_first": {"en": "1st payment", "pl": "1. wpłata", "no": "1. betaling"},
    "pb_second": {"en": "2nd payment", "pl": "2. wpłata", "no": "2. betaling"},
    "pb_gap_days": {"en": "Days between", "pl": "Dni między", "no": "Dager mellom"},
    "pb_invoice_gross": {"en": "Invoice (gross)", "pl": "Faktura (brutto)", "no": "Faktura (brutto)"},
    "pb_interest_title": {"en": "Default interest received per year", "pl": "Odsetki za zwłokę otrzymane wg lat", "no": "Mottatte forsinkelsesrenter per år"},
    "pb_interest_note_fin": {
        "en": "Default interest is charged on payments 15 or more days after the due date. It is a financial income (account 8050), below EBIT, and is part of the receipt (principal + interest).",
        "pl": "Odsetki za zwłokę nalicza się od wpłat spóźnionych o 15 i więcej dni. To przychód finansowy (konto 8050), poniżej EBIT, wchodzi w skład wpłaty (należność główna + odsetki).",
        "no": "Forsinkelsesrenter belastes på betalinger 15 dager eller mer etter forfall. Det er en finansinntekt (konto 8050), under EBIT, og inngår i innbetalingen (hovedstol + renter).",
    },
    "pb_basis_note": {
        "en": "Late = the last payment came after the due date moved off a weekend (the date the ageing uses). The delay is measured on the last payment of each paid invoice.",
        "pl": "Po terminie = ostatnia wpłata po terminie przesuniętym z weekendu (ta sama data co w wiekowaniu). Opóźnienie liczone jest od ostatniej wpłaty na każdej zapłaconej fakturze.",
        "no": "Sent = siste innbetaling kom etter forfallsdatoen flyttet bort fra helg (samme dato som aldersfordelingen bruker). Forsinkelsen måles på siste innbetaling på hver betalt faktura.",
    },
    # Overview
    "all_years": {"en": "All years", "pl": "Wszystkie lata", "no": "Alle år"},
    "client_count": {"en": "Clients", "pl": "Klienci", "no": "Kunder"},
    "history": {"en": "History", "pl": "Historia", "no": "Historikk"},
    "coverage": {"en": "Coverage", "pl": "Zasięg", "no": "Dekning"},
    "by_revenue": {"en": "By revenue", "pl": "Wg przychodu", "no": "Etter inntekt"},
    "by_profit": {"en": "By profit", "pl": "Wg zysku", "no": "Etter fortjeneste"},
    "by_orders": {"en": "By orders", "pl": "Wg zamówień", "no": "Etter ordrer"},
    "client_map": {"en": "Client map", "pl": "Mapa klientów", "no": "Kundekart"},
    # Time analysis
    "period_type": {"en": "Period type", "pl": "Typ okresu", "no": "Periodetype"},
    "custom": {"en": "Custom", "pl": "Niestandardowy", "no": "Egendefinert"},
    "compare_periods": {"en": "Compare periods", "pl": "Porównaj okresy", "no": "Sammenlign perioder"},
    # Clients
    "search_clients": {"en": "Search clients", "pl": "Szukaj klientów", "no": "Søk kunder"},
    "sector": {"en": "Sector", "pl": "Sektor", "no": "Sektor"},
    "size_band": {"en": "Size (by revenue)", "pl": "Wielkość (wg przychodu)", "no": "Størrelse (etter inntekt)"},
    "add_to_compare": {"en": "Compare", "pl": "Porównaj", "no": "Sammenlign"},
    "compare_selected": {"en": "Compare selected", "pl": "Porównaj wybrane", "no": "Sammenlign valgte"},
    "compare_limit": {
        "en": "Up to 3 clients", "pl": "Maksymalnie 3 klientów", "no": "Opptil 3 kunder",
    },
    "client_profile": {"en": "Client profile", "pl": "Profil klienta", "no": "Kundeprofil"},
    "back_to_list": {"en": "Back", "pl": "Wróć", "no": "Tilbake"},
    "lifetime_revenue": {"en": "Lifetime revenue", "pl": "Przychód całkowity", "no": "Total inntekt"},
    "clear_compare": {"en": "Clear", "pl": "Wyczyść", "no": "Tøm"},
    "no_cost_note": {
        "en": "Cost data in this system isn't recorded per client — only company-wide totals are available (see Overview).",
        "pl": "Dane o kosztach w tym systemie nie są rejestrowane per klient — dostępne są tylko sumy dla całej firmy (patrz Przegląd).",
        "no": "Kostnadsdata i dette systemet registreres ikke per klient — kun selskapsomfattende totaler er tilgjengelig (se Oversikt).",
    },
    "cost_by_dimension_note": {
        "en": "Cost/Profit/Margin aren't available broken down by company, location, segment, or industry — cost isn't tracked at that level.",
        "pl": "Koszt/Zysk/Marża nie są dostępne w podziale na firmę, lokalizację, segment lub branżę — koszty nie są śledzone na tym poziomie.",
        "no": "Kostnad/Fortjeneste/Margin er ikke tilgjengelig fordelt på selskap, sted, segment eller bransje — kostnad spores ikke på det nivået.",
    },
    "projects": {"en": "Projects", "pl": "Projekty", "no": "Prosjekter"},
    "project_number": {"en": "Project #", "pl": "Nr projektu", "no": "Prosjektnr"},
    "project_name": {"en": "Name", "pl": "Nazwa", "no": "Navn"},
    "status": {"en": "Status", "pl": "Status", "no": "Status"},
    "start_date": {"en": "Start date", "pl": "Data rozpoczęcia", "no": "Startdato"},
    "end_date": {"en": "End date", "pl": "Data zakończenia", "no": "Sluttdato"},
    "lifecycle_events": {"en": "Client lifecycle", "pl": "Cykl życia klienta", "no": "Kundens livssyklus"},
    "onboarded": {"en": "Acquired", "pl": "Pozyskany", "no": "Anskaffet"},
    "active_status": {"en": "Active", "pl": "Aktywny", "no": "Aktiv"},
    "churned": {"en": "Churned", "pl": "Utracony", "no": "Churnet"},
    "status_label": {"en": "Status", "pl": "Status", "no": "Status"},
    "event_date": {"en": "Date", "pl": "Data", "no": "Dato"},
    "event_type": {"en": "Event", "pl": "Zdarzenie", "no": "Hendelse"},
    # Today page
    "today_title": {"en": "Today", "pl": "Dzisiaj", "no": "I dag"},
    "most_recent_day": {
        "en": "No activity today yet — showing the most recent day with data:",
        "pl": "Brak aktywności dzisiaj — pokazuję najnowszy dzień z danymi:",
        "no": "Ingen aktivitet i dag ennå — viser siste dag med data:",
    },
    "todays_revenue": {"en": "Today's revenue", "pl": "Dzisiejszy przychód", "no": "Dagens inntekt"},
    "todays_orders": {"en": "Today's orders", "pl": "Dzisiejsze zamówienia", "no": "Dagens ordrer"},
    "active_clients_today": {"en": "Active clients", "pl": "Aktywni klienci", "no": "Aktive kunder"},
    "todays_activity": {"en": "Today's orders", "pl": "Dzisiejsze zamówienia", "no": "Dagens ordrer"},
    "no_activity": {"en": "No orders on this day.", "pl": "Brak zamówień tego dnia.", "no": "Ingen ordrer denne dagen."},
    "loading_data": {"en": "Loading…", "pl": "Wczytywanie…", "no": "Laster…"},
    "app_starting": {
        "en": "Starting up — first load after inactivity can take up to a minute…",
        "pl": "Uruchamianie — pierwsze wczytanie po okresie nieaktywności może potrwać do minuty…",
        "no": "Starter opp — første innlasting etter inaktivitet kan ta opptil et minutt…",
    },
    "recent_activity": {"en": "Recent activity", "pl": "Ostatnia aktywność", "no": "Nylig aktivitet"},
    "last_n_days": {"en": "Last {n} days", "pl": "Ostatnie {n} dni", "no": "Siste {n} dager"},
    "invoice_payment_status": {
        "en": "Invoice & payment status", "pl": "Status faktury i płatności", "no": "Faktura- og betalingsstatus",
    },
    "invoiced": {"en": "Invoiced", "pl": "Zafakturowane", "no": "Fakturert"},
    "paid": {"en": "Paid", "pl": "Zapłacone", "no": "Betalt"},
    "yes": {"en": "Yes", "pl": "Tak", "no": "Ja"},
    "no": {"en": "No", "pl": "Nie", "no": "Nei"},
    "invoice_status": {"en": "Invoice status", "pl": "Status faktury", "no": "Fakturastatus"},
    "inv_paid": {"en": "Paid", "pl": "Zapłacona", "no": "Betalt"},
    "inv_open": {"en": "Open", "pl": "Otwarta", "no": "Åpen"},
    "inv_overdue": {"en": "Overdue", "pl": "Po terminie", "no": "Forfalt"},
    "inv_written_off": {"en": "Written off", "pl": "Spisana w straty", "no": "Tapsført"},
    "inv_credited": {"en": "Credited", "pl": "Skorygowana", "no": "Kreditert"},
    "inv_not_invoiced": {"en": "Not invoiced yet", "pl": "Jeszcze nie zafakturowana", "no": "Ikke fakturert ennå"},
    "partial_month_label": {"en": "month in progress", "pl": "miesiąc w toku", "no": "måned pågår"},
    "partial_month_note": {
        "en": "{month}: month in progress, costs booked at month end — profit and margin for it are not final.",
        "pl": "{month}: miesiąc w toku, koszty księgowane na koniec miesiąca — zysk i marża za ten miesiąc nie są ostateczne.",
        "no": "{month}: måneden pågår, kostnader bokføres ved månedsslutt — resultat og margin for den er ikke endelige.",
    },
    "headcount_over_time": {
        "en": 'Headcount over time',
        "pl": 'Liczba pracowników w czasie',
        "no": 'Antall ansatte over tid',
    },
    "headcount_now": {
        "en": 'Current headcount by department',
        "pl": 'Obecna liczba pracowników według działów',
        "no": 'Nåværende antall ansatte per avdeling',
    },
    "hc_roster": {
        "en": 'On the roster',
        "pl": 'Na liście płac',
        "no": 'På lønnslisten',
    },
    "hc_logging_hours": {
        "en": 'Logging hours',
        "pl": 'Rejestrują godziny',
        "no": 'Registrerer timer',
    },
    "hc_joined": {
        "en": 'Joined',
        "pl": 'Dołączyli',
        "no": 'Startet',
    },
    "hc_left": {
        "en": 'Left',
        "pl": 'Odeszli',
        "no": 'Sluttet',
    },
    "hc_note": {
        "en": 'The roster counts everyone whose employment has started; “Logging hours” counts those with time entries in the month. The two normally differ by one: the System Architect never logs hours (a documented exception); in the first months of 2019 the gap is wider while time tracking was starting up. Markers show the months with a hire; hover for names.',
        "pl": 'Lista płac obejmuje wszystkich, których zatrudnienie się rozpoczęło; „Rejestrują godziny” to osoby z wpisami czasu w danym miesiącu. Zwykle różnią się o jeden: Architekt Systemowy nigdy nie rejestruje godzin (udokumentowany wyjątek); w pierwszych miesiącach 2019 r. różnica jest większa, bo rejestracja czasu dopiero ruszała. Znaczniki pokazują miesiące z zatrudnieniem; nazwiska w dymku.',
        "no": 'Lønnslisten teller alle med påbegynt ansettelse; «Registrerer timer» teller de med timeføring i måneden. De to skiller seg vanligvis med én: systemarkitekten fører aldri timer (et dokumentert unntak); de første månedene i 2019 er forskjellen større mens timeføringen startet opp. Markørene viser måneder med nyansettelse; hold musepekeren over for navn.',
    },
    "seasonality_note": {
        "en": 'July and December are structurally quieter (holidays), so a dip in those months is seasonality, not an anomaly.',
        "pl": 'Lipiec i grudzień są strukturalnie spokojniejsze (urlopy), więc spadek w tych miesiącach to sezonowość, a nie anomalia.',
        "no": 'Juli og desember er strukturelt roligere (ferie), så et fall i disse månedene er sesong, ikke et avvik.',
    },
    "prf_contribution_margin": {"en": "Contribution margin %", "pl": "Marża wkładu %", "no": "Bidragsmargin %"},
    "cash_ledger_note": {
        "en": "From the ledger (bank account 1910): includes income tax, pension and owner-loan payments, and the 2019 capital and loan injection. Inflow minus outflow adds up to the bank balance on the Liquidity page.",
        "pl": "Z księgi głównej (konto bankowe 1910): obejmuje płatności podatku dochodowego, emerytur i rat pożyczki właściciela oraz wpłatę kapitału i pożyczki z 2019 r. Wpływy minus wydatki dają saldo banku ze strony Płynność.",
        "no": "Fra hovedboken (bankkonto 1910): inkluderer betaling av skatt, pensjon og avdrag på eierlånet, samt kapital- og lånetilførselen i 2019. Innbetalinger minus utbetalinger summerer til banksaldoen på Likviditet-siden.",
    },
    "cash_partial_note": {
        "en": "{month}: month in progress, not final — payroll, supplier and VAT payments are booked later in the month.",
        "pl": "{month}: miesiąc w toku, dane nie są ostateczne — wynagrodzenia, płatności dla dostawców i VAT są księgowane później w miesiącu.",
        "no": "{month}: måneden pågår, ikke endelig — lønn, leverandør- og MVA-betalinger bokføres senere i måneden.",
    },
    "partial_month_not_plotted": {
        "en": "{month} (month in progress) is not plotted for cost, profit and margin: payroll and COGS are booked at month end.",
        "pl": "{month} (miesiąc w toku) nie jest na wykresach kosztu, zysku i marży: wynagrodzenia i COGS są księgowane na koniec miesiąca.",
        "no": "{month} (måned pågår) er ikke tegnet for kostnad, resultat og margin: lønn og COGS bokføres ved månedsslutt.",
    },
    "june_holiday_pay_note": {
        "en": "June has a seasonal holiday-pay (feriepenger) artefact: payroll cost drops to ~0.16M because holiday pay is paid out of the accrual, so operating profit in June is higher than in other months.",
        "pl": "Czerwiec ma sezonowy artefakt feriepenger: koszt płac spada do ok. 0,16 mln, bo feriepenger są wypłacane z rezerwy, więc zysk operacyjny w czerwcu jest wyższy niż w innych miesiącach.",
        "no": "Juni har en sesongeffekt fra feriepenger: lønnskostnaden faller til ca. 0,16 mill. fordi feriepenger utbetales fra avsetningen, så driftsresultatet i juni er høyere enn i andre måneder.",
    },
    "range_aligned": {
        "en": "Range aligned to full months: {start} … {end}.",
        "pl": "Zakres dopasowany do pełnych miesięcy: {start} … {end}.",
        "no": "Perioden er justert til hele måneder: {start} … {end}.",
    },
    "range_unaligned_warning": {
        "en": "The custom range does not start on the 1st or end on a month end: profit and margin for partial months are not meaningful. Revenue and orders use your exact dates; cost, profit and margin use {start} … {end}.",
        "pl": "Własny zakres nie zaczyna się 1. dnia ani nie kończy z końcem miesiąca: zysk i marża dla niepełnych miesięcy nie mają sensu. Przychód i zamówienia używają Twoich dokładnych dat; koszt, zysk i marża — {start} … {end}.",
        "no": "Egendefinert periode starter ikke den 1. eller slutter ikke ved månedsslutt: resultat og margin for delvise måneder er ikke meningsfulle. Inntekt og ordrer bruker eksakte datoer; kostnad, resultat og margin bruker {start} … {end}.",
    },
    "no_full_month": {
        "en": "The selected range contains no full month yet, so cost, profit and margin are not available.",
        "pl": "Wybrany zakres nie zawiera jeszcze pełnego miesiąca, więc koszt, zysk i margines są niedostępne.",
        "no": "Valgt periode inneholder ingen hel måned ennå, så kostnad, resultat og margin er utilgjengelig.",
    },
    "fin_items_note": {
        "en": "Between EBIT and the net result: financial result {fin} (owner-loan interest and exchange losses are costs, default interest from customers and exchange gains are income; accounts 8xxx) and income tax {tax}.",
        "pl": "Między EBIT a wynikiem netto: wynik finansowy {fin} (odsetki od pożyczki właściciela i straty kursowe to koszt, odsetki za zwłokę od klientów i zyski kursowe to przychód; konta 8xxx) i podatek dochodowy {tax}.",
        "no": "Mellom EBIT og nettoresultat: finansresultat {fin} (renter på eierlånet og valutatap er kostnader, forsinkelsesrenter fra kunder og valutagevinster er inntekter; konto 8xxx) og skattekostnad {tax}.",
    },
    "revenue_net_note": {
        "en": "Revenue is net of credit notes (booked in the month of the credit date); the margins use this net revenue. Credit notes shows the net amount credited in the period.",
        "pl": "Przychód jest po pomniejszeniu o noty kredytowe (księgowane w miesiącu daty noty); marże liczone są od tego przychodu netto. „Noty kredytowe” to kwota netto skorygowana w okresie.",
        "no": "Inntekt er netto etter kreditnotaer (bokført i måneden for kreditdatoen); marginene bruker denne nettoinntekten. Kreditnotaer viser nettobeløpet kreditert i perioden.",
    },
    "credit_notes": {"en": "Credit notes", "pl": "Noty kredytowe", "no": "Kreditnotaer"},
    "prod_gross_note": {
        "en": "Product revenue is the invoiced amount before credit notes: a credit note is not tied to a product, so the total here is higher than the Revenue on Overview by the credit notes.",
        "pl": "Przychód wg produktów to kwota zafakturowana przed notami kredytowymi: nota nie jest przypisana do produktu, więc suma jest wyższa niż Przychód na Przeglądzie o wartość not.",
        "no": "Produktinntekt er fakturert beløp før kreditnotaer: en kreditnota er ikke knyttet til et produkt, så summen her er høyere enn Inntekt på Oversikt med kreditnotaene.",
    },
    "profit_definition": {
        "en": "EBIT = operating result: revenue − COGS − payroll − operating costs including depreciation (accounts 4000–7999), before financial items and tax. Net result = EBIT + financial result − income tax.",
        "pl": "EBIT = wynik operacyjny: przychód − COGS − wynagrodzenia − koszty operacyjne łącznie z amortyzacją (konta 4000–7999), przed pozycjami finansowymi i podatkiem. Wynik netto = EBIT + wynik finansowy − podatek dochodowy.",
        "no": "EBIT = driftsresultat: inntekt − COGS − lønn − driftskostnader inkl. avskrivninger (konto 4000–7999), før finansposter og skatt. Nettoresultat = EBIT + finansresultat − skattekostnad.",
    },
    "tax_pending_note": {
        "en": "Income tax is booked on 31 December, so the net result for {year} is still before tax.",
        "pl": "Podatek dochodowy księgowany jest 31 grudnia, więc wynik netto za {year} jest na razie przed podatkiem.",
        "no": "Skattekostnaden bokføres 31. desember, så nettoresultatet for {year} er foreløpig før skatt.",
    },
    "partial_month_excluded": {
        "en": "Totals and margin cover full months only (up to {month}); the open month is excluded.",
        "pl": "Sumy i marża obejmują tylko pełne miesiące (do {month}); miesiąc w toku jest pominięty.",
        "no": "Summer og margin dekker kun hele måneder (til og med {month}); den pågående måneden er utelatt.",
    },
    # Operations page
    "products_services": {"en": "Products & services", "pl": "Produkty i usługi", "no": "Produkter og tjenester"},
    "suppliers": {"en": "Suppliers", "pl": "Dostawcy", "no": "Leverandører"},
    "staffing": {"en": "Staffing", "pl": "Kadra", "no": "Bemanning"},
    "utilization": {"en": "Utilization", "pl": "Wykorzystanie czasu", "no": "Utnyttelse"},
    "cost_by_account": {"en": "Cost by account", "pl": "Koszty wg konta", "no": "Kostnad per konto"},
    "payroll": {"en": "Payroll", "pl": "Wynagrodzenia", "no": "Lønn"},
    "cash_flow": {"en": "Cash flow", "pl": "Przepływy pieniężne", "no": "Kontantstrøm"},
    "product": {"en": "Product", "pl": "Produkt", "no": "Produkt"},
    "service": {"en": "Service", "pl": "Usługa", "no": "Tjeneste"},
    "supplier": {"en": "Supplier", "pl": "Dostawca", "no": "Leverandør"},
    "spend": {"en": "Spend", "pl": "Wydatki", "no": "Utgifter"},
    "unpaid": {"en": "Unpaid", "pl": "Niezapłacone", "no": "Ubetalt"},
    "department": {"en": "Department", "pl": "Dział", "no": "Avdeling"},
    "headcount": {"en": "Headcount", "pl": "Liczba pracowników", "no": "Antall ansatte"},
    "employment_type": {"en": "Employment type", "pl": "Typ zatrudnienia", "no": "Ansettelsestype"},
    "activity_type": {"en": "Activity type", "pl": "Typ aktywności", "no": "Aktivitetstype"},
    "billable": {"en": "Billable", "pl": "Fakturowalne", "no": "Fakturerbart"},
    "internal": {"en": "Internal", "pl": "Wewnętrzne", "no": "Internt"},
    "sick": {"en": "Sick", "pl": "Chorobowe", "no": "Sykt"},
    "vacation": {"en": "Vacation", "pl": "Urlop", "no": "Ferie"},
    "parental_leave": {"en": "Parental leave", "pl": "Urlop rodzicielski", "no": "Foreldrepermisjon"},
    "welfare_leave": {"en": "Other leave", "pl": "Inne nieobecności", "no": "Annen permisjon"},
    "child_care_leave": {"en": "Child-care leave", "pl": "Opieka nad dzieckiem", "no": "Omsorgspermisjon"},
    "flex_leave": {"en": "Flex leave", "pl": "Odbiór czasu (flex)", "no": "Avspasering"},
    "invoice_count": {"en": "Invoices", "pl": "Faktury", "no": "Fakturaer"},
    "suppliers_note": {
        "en": "Spend and Unpaid are net of VAT and include the pass-through COGS payables as well as purchase invoices. All amounts are in NOK; Currency is the currency the supplier invoices in.",
        "pl": "Wydatki i Niezapłacone są netto (bez VAT) i obejmują zarówno faktury zakupu, jak i przelotowe zobowiązania COGS. Wszystkie kwoty w NOK; Waluta to waluta, w której dostawca fakturuje.",
        "no": "Utgifter og Ubetalt er eksklusive MVA og omfatter både innkjøpsfakturaer og gjennomstrømmings-COGS. Alle beløp er i NOK; Valuta er valutaen leverandøren fakturerer i.",
    },
    "cogs_by_supplier": {
        "en": "COGS by supplier (share of net COGS)", "pl": "COGS wg dostawcy (udział w COGS netto)",
        "no": "COGS per leverandør (andel av netto COGS)",
    },
    "fx_section": {"en": "Exchange differences (USD / EUR suppliers)", "pl": "Różnice kursowe (dostawcy USD / EUR)", "no": "Kursdifferanser (leverandører i USD / EUR)"},
    "fx_loss": {"en": "Exchange loss (8160)", "pl": "Strata kursowa (8160)", "no": "Valutatap (8160)"},
    "fx_gain": {"en": "Exchange gain (8060)", "pl": "Zysk kursowy (8060)", "no": "Valutagevinst (8060)"},
    "fx_net": {"en": "Net (loss +)", "pl": "Netto (strata +)", "no": "Netto (tap +)"},
    "fx_footnote": {
        "en": "Realised and year-end revaluation differences on USD (Microsoft) and EUR (Crayon) invoices, below EBIT; the revaluation of 31 December is reversed in January. All years shown; the year filter does not apply.",
        "pl": "Różnice zrealizowane i z wyceny na koniec roku dla faktur w USD (Microsoft) i EUR (Crayon), poniżej EBIT; wycena z 31 grudnia jest storowana w styczniu. Pokazane wszystkie lata; filtr roku nie dotyczy.",
        "no": "Realiserte og årsslutt-omvurderte differanser på fakturaer i USD (Microsoft) og EUR (Crayon), under EBIT; omvurderingen 31. desember reverseres i januar. Alle år vises; årsfilteret gjelder ikke.",
    },
    "fxp_title": {"en": "Foreign currency", "pl": "Waluty obce", "no": "Utenlandsk valuta"},
    "fxp_docs": {"en": "{cur} documents", "pl": "Dokumenty {cur}", "no": "{cur}-dokumenter"},
    "fxp_docs_note": {"en": "{inv} invoices + {cogs} COGS payables", "pl": "{inv} faktur + {cogs} zobowiązań COGS", "no": "{inv} fakturaer + {cogs} COGS-forpliktelser"},
    "fxp_total": {"en": "Total {cur} amount (gross)", "pl": "Suma w {cur} (brutto)", "no": "Sum i {cur} (brutto)"},
    "fxp_net_diff": {"en": "Net exchange difference (loss +)", "pl": "Netto różnica kursowa (strata +)", "no": "Netto kursdifferanse (tap +)"},
    "fxp_net_diff_note": {"en": "ledger 8160 − 8060, incl. year-end revaluation", "pl": "księga 8160 − 8060, z wyceną na koniec roku", "no": "hovedbok 8160 − 8060, inkl. årsslutt-omvurdering"},
    "fxp_latest_rate": {"en": "Latest {cur}/NOK", "pl": "Ostatni kurs {cur}/NOK", "no": "Siste {cur}/NOK"},
    "fxp_rate_chart": {"en": "{cur}/NOK rate (Norges Bank) and purchases per month", "pl": "Kurs {cur}/NOK (Norges Bank) i zakupy miesięcznie", "no": "Kurs {cur}/NOK (Norges Bank) og innkjøp per måned"},
    "fxp_rate": {"en": "Rate", "pl": "Kurs", "no": "Kurs"},
    "fxp_purchases": {"en": "Purchases ({cur})", "pl": "Zakupy ({cur})", "no": "Innkjøp ({cur})"},
    "fxp_docs_table": {"en": "Documents in foreign currency", "pl": "Dokumenty w walucie obcej", "no": "Dokumenter i utenlandsk valuta"},
    "fxp_type": {"en": "Type", "pl": "Typ", "no": "Type"},
    "fxp_type_invoice": {"en": "Purchase invoice", "pl": "Faktura zakupu", "no": "Innkjøpsfaktura"},
    "fxp_type_cogs": {"en": "COGS payable", "pl": "Zobowiązanie COGS", "no": "COGS-forpliktelse"},
    "fxp_booked_nok": {"en": "Booked (NOK)", "pl": "Zaksięgowano (NOK)", "no": "Bokført (NOK)"},
    "fxp_footnote": {
        "en": "Prices stay in NOK: the foreign amount is only a description of the document, equal to the booked NOK divided by the previous business day's Norges Bank rate (\"rate date\"). Payment is made in the foreign amount at the previous day's rate of the payment day, so the NOK paid can differ from the booked amount; the difference is the realised exchange difference (loss positive). Foreign VAT / reverse charge is not modelled: input VAT is 25 % of the NOK net. Foreign amounts are never added across currencies. The year filter applies to the cards (except the latest rate), charts and table.",
        "pl": "Ceny pozostają w NOK: kwota w walucie jest tylko opisem dokumentu i równa się zaksięgowanym NOK podzielonym przez kurs Norges Bank z poprzedniego dnia roboczego („data kursu”). Płatność jest w kwocie obcej po kursie z dnia poprzedzającego dzień płatności, więc zapłacone NOK może różnić się od zaksięgowanych; różnica to zrealizowana różnica kursowa (strata dodatnia). Zagraniczny VAT / odwrotne obciążenie nie są modelowane: VAT naliczony to 25 % netto w NOK. Kwot w walutach obcych nigdy nie sumujemy między walutami. Filtr roku dotyczy kafelków (poza ostatnim kursem), wykresów i tabeli.",
        "no": "Prisene forblir i NOK: valutabeløpet er bare en beskrivelse av dokumentet, lik bokført NOK delt på forrige virkedags kurs fra Norges Bank («kursdato»). Betaling skjer i valutabeløpet til forrige dags kurs for betalingsdagen, så betalt NOK kan avvike fra bokført beløp; differansen er realisert kursdifferanse (tap positivt). Utenlandsk MVA / omvendt avgiftsplikt er ikke modellert: inngående MVA er 25 % av NOK-netto. Valutabeløp summeres aldri på tvers av valutaer. Årsfilteret gjelder kortene (unntatt siste kurs), diagrammene og tabellen.",
    },
    "dep_title": {"en": "Departments", "pl": "Działy", "no": "Avdelinger"},
    "dep_filter": {"en": "Departments", "pl": "Działy", "no": "Avdelinger"},
    "dep_revenue": {"en": "Revenue (Sales)", "pl": "Przychód (Sprzedaż)", "no": "Inntekt (Salg)"},
    "dep_delivery": {"en": "Delivery cost (4xxx)", "pl": "Koszt realizacji (4xxx)", "no": "Leveransekostnad (4xxx)"},
    "dep_labor": {"en": "Labour cost (5xxx)", "pl": "Koszt pracy (5xxx)", "no": "Lønnskostnad (5xxx)"},
    "dep_other": {"en": "Other cost (6xxx–7xxx)", "pl": "Pozostałe koszty (6xxx–7xxx)", "no": "Andre kostnader (6xxx–7xxx)"},
    "dep_result": {"en": "Result", "pl": "Wynik", "no": "Resultat"},
    "dep_result_by": {"en": "Result per department", "pl": "Wynik wg działu", "no": "Resultat per avdeling"},
    "dep_cost_by_dept": {"en": "Cost per department by account group", "pl": "Koszty wg działu i grupy kont", "no": "Kostnader per avdeling og kontogruppe"},
    "dep_cost_over_time": {"en": "Cost over time by account group (selected departments)", "pl": "Koszty w czasie wg grupy kont (wybrane działy)", "no": "Kostnader over tid per kontogruppe (valgte avdelinger)"},
    "dep_per_head": {"en": "Headcount and labour cost per head", "pl": "Zatrudnienie i koszt pracy na głowę", "no": "Bemanning og lønnskostnad per hode"},
    "dep_avg_headcount": {"en": "Avg headcount", "pl": "Śr. zatrudnienie", "no": "Gj.sn. bemanning"},
    "dep_labor_total": {"en": "Labour cost", "pl": "Koszt pracy", "no": "Lønnskostnad"},
    "dep_cost_per_head": {"en": "Per head per month", "pl": "Na głowę miesięcznie", "no": "Per hode per måned"},
    "dep_table": {"en": "Account × department (cost +, revenue −)", "pl": "Konto × dział (koszt +, przychód −)", "no": "Konto × avdeling (kostnad +, inntekt −)"},
    "dep_total": {"en": "Total", "pl": "Razem", "no": "Sum"},
    "dep_account": {"en": "Account", "pl": "Konto", "no": "Konto"},
    "dep_reconciled": {
        "en": "Reconciled: the sum over all departments (operating result {sum}) equals the EBIT of the P&L for the same full months.",
        "pl": "Zgodne: suma po wszystkich działach (wynik operacyjny {sum}) równa się EBIT z rachunku zysków i strat dla tych samych pełnych miesięcy.",
        "no": "Avstemt: summen over alle avdelinger (driftsresultat {sum}) tilsvarer EBIT i resultatregnskapet for de samme hele månedene.",
    },
    "dep_not_reconciled": {
        "en": "The sum over departments {sum} differs from the P&L EBIT {ebit} by {diff}.",
        "pl": "Suma po działach {sum} różni się od EBIT z P&L {ebit} o {diff}.",
        "no": "Summen over avdelinger {sum} avviker fra EBIT i resultatregnskapet {ebit} med {diff}.",
    },
    "dep_footnote": {
        "en": "Only Sales has revenue; Delivery, Technology and Finance are cost centres, so their result is negative by construction (overhead such as rent, depreciation and loss on receivables sits in Finance, the administration cost centre). The result of a department is −(sum of its operating lines); the sum over departments is the EBIT. Full months only; labour is booked per department of the employee paid. Headcount is the roster at month end.",
        "pl": "Tylko Sprzedaż ma przychody; Realizacja, Technologia i Finanse to centra kosztów, więc ich wynik jest z założenia ujemny (koszty ogólne, takie jak czynsz, amortyzacja i straty na należnościach, są w Finansach, czyli centrum kosztów administracji). Wynik działu to −(suma jego linii operacyjnych); suma po działach to EBIT. Tylko pełne miesiące; koszt pracy jest księgowany na dział pracownika. Zatrudnienie to stan na koniec miesiąca.",
        "no": "Bare Salg har inntekter; Leveranse, Teknologi og Økonomi er kostnadssentre, så resultatet er negativt per konstruksjon (felleskostnader som husleie, avskrivninger og tap på krav ligger i Økonomi, administrasjonens kostnadssenter). Resultatet til en avdeling er −(summen av driftslinjene); summen over avdelinger er EBIT. Bare hele måneder; lønn bokføres på avdelingen til den ansatte. Bemanning er rosteret ved månedsslutt.",
    },
    "bud_no_2019": {"en": "There is no budget for 2019 (the founding year). Choose 2020 or later, or All years.", "pl": "Nie ma budżetu na 2019 (rok założenia). Wybierz 2020 lub późniejszy rok albo Wszystkie lata.", "no": "Det finnes ikke budsjett for 2019 (stiftelsesåret). Velg 2020 eller senere, eller Alle år."},
    "bud_group": {"en": "Account group", "pl": "Grupa kont", "no": "Kontogruppe"},
    "bud_group_all": {"en": "All operating accounts", "pl": "Wszystkie konta operacyjne", "no": "Alle driftskontoer"},
    "bud_group_revenue": {"en": "Revenue (3xxx)", "pl": "Przychód (3xxx)", "no": "Inntekt (3xxx)"},
    "bud_revenue": {"en": "Revenue", "pl": "Przychód", "no": "Inntekt"},
    "bud_cost": {"en": "Total cost", "pl": "Koszty razem", "no": "Kostnader totalt"},
    "bud_result": {"en": "Operating result (EBIT)", "pl": "Wynik operacyjny (EBIT)", "no": "Driftsresultat (EBIT)"},
    "bud_budget": {"en": "Budget", "pl": "Budżet", "no": "Budsjett"},
    "bud_actual": {"en": "Actual", "pl": "Wykonanie", "no": "Faktisk"},
    "bud_variance": {"en": "Variance", "pl": "Odchylenie", "no": "Avvik"},
    "bud_variance_pct": {"en": "Variance %", "pl": "Odchylenie %", "no": "Avvik %"},
    "bud_tile_note": {"en": "budget {budget} · variance {var}", "pl": "budżet {budget} · odchylenie {var}", "no": "budsjett {budget} · avvik {var}"},
    "bud_period_note": {
        "en": "Closed months only: {first} to {last}. The running month is excluded (month-end payroll, COGS and depreciation are not booked yet); a full-year budget is shown as year to date.",
        "pl": "Tylko zamknięte miesiące: {first} do {last}. Bieżący miesiąc jest pominięty (płace, COGS i amortyzacja księgują się na koniec miesiąca); budżet całoroczny pokazany jest narastająco od początku roku.",
        "no": "Bare lukkede måneder: {first} til {last}. Inneværende måned er utelatt (lønn, COGS og avskrivning bokføres ved månedsslutt); årsbudsjett vises som hittil i år.",
    },
    "bud_monthly_revenue": {"en": "Revenue: budget vs actual per month", "pl": "Przychód: budżet vs wykonanie miesięcznie", "no": "Inntekt: budsjett mot faktisk per måned"},
    "bud_monthly_cost": {"en": "Total cost: budget vs actual per month", "pl": "Koszty razem: budżet vs wykonanie miesięcznie", "no": "Kostnader totalt: budsjett mot faktisk per måned"},
    "bud_by_account": {"en": "Largest variances by account (ledger sign)", "pl": "Największe odchylenia wg konta (znak księgowy)", "no": "Største avvik per konto (hovedbokens fortegn)"},
    "bud_by_dept": {"en": "Variance by department (ledger sign)", "pl": "Odchylenie wg działu (znak księgowy)", "no": "Avvik per avdeling (hovedbokens fortegn)"},
    "bud_waterfall": {"en": "From budgeted to actual operating result", "pl": "Od budżetowanego do faktycznego wyniku operacyjnego", "no": "Fra budsjettert til faktisk driftsresultat"},
    "bud_wf_budget": {"en": "Budgeted result", "pl": "Wynik budżetowany", "no": "Budsjettert resultat"},
    "bud_wf_actual": {"en": "Actual result", "pl": "Wynik faktyczny", "no": "Faktisk resultat"},
    "bud_wf_other": {"en": "Other accounts", "pl": "Pozostałe konta", "no": "Andre kontoer"},
    "bud_table": {"en": "Budget vs actual by account and department (ledger sign: cost +, revenue −)", "pl": "Budżet vs wykonanie wg konta i działu (znak księgowy: koszt +, przychód −)", "no": "Budsjett mot faktisk per konto og avdeling (hovedbokens fortegn: kostnad +, inntekt −)"},
    "bud_not_budgeted": {"en": "not budgeted", "pl": "bez budżetu", "no": "ikke budsjettert"},
    "bud_account": {"en": "Account", "pl": "Konto", "no": "Konto"},
    "bud_footnote": {
        "en": "How the budget is made: written once on 1 January from the previous year's ledger and the staff roster, never revised; none for 2019 (founding year). Revenue = last year × (1 + planned growth), spread evenly; delivery cost = planned revenue × last year's cost ratio; labour from the roster (3 % raise from July, no sickness); other 6xxx/7xxx = same month last year + 3 %. Loss on receivables (7830) and depreciation (6015) are not budgeted. The plan did not anticipate one-off events, such as the enterprise client lost in 2023–24. Sign rule: the ledger sign is cost positive, revenue negative, and variance = actual − budget; a positive variance on a cost is an overspend, a negative variance on revenue is more revenue than planned. The cards show revenue and result with a positive sign (more revenue or result than planned is green); charts and table keep the ledger sign. Green = favourable, red = unfavourable.",
        "pl": "Jak powstaje budżet: zapisywany raz 1 stycznia na podstawie księgi z poprzedniego roku i listy zatrudnionych, nigdy nie korygowany; brak budżetu na 2019 (rok założenia). Przychód = zeszły rok × (1 + planowany wzrost), rozłożony równo; koszt realizacji = planowany przychód × zeszłoroczny wskaźnik kosztów; płace z listy zatrudnionych (podwyżka 3 % od lipca, bez chorobowych); pozostałe 6xxx/7xxx = ten sam miesiąc zeszłego roku + 3 %. Straty na należnościach (7830) i amortyzacja (6015) nie są budżetowane. Plan nie przewidywał zdarzeń jednorazowych, np. utraty dużego klienta w latach 2023–24. Zasada znaku: znak księgowy to koszt dodatni, przychód ujemny, a odchylenie = wykonanie − budżet; dodatnie odchylenie kosztu to przekroczenie, ujemne odchylenie przychodu to więcej przychodu niż planowano. Kafelki pokazują przychód i wynik ze znakiem dodatnim (więcej przychodu lub wyniku niż w planie jest zielone); wykresy i tabela zachowują znak księgowy. Zielony = korzystne, czerwony = niekorzystne.",
        "no": "Slik lages budsjettet: skrives én gang 1. januar fra fjorårets hovedbok og bemanningslisten, revideres aldri; ingen for 2019 (stiftelsesåret). Inntekt = i fjor × (1 + planlagt vekst), jevnt fordelt; leveransekostnad = planlagt inntekt × fjorårets kostnadsandel; lønn fra bemanningslisten (3 % påslag fra juli, ingen sykdom); øvrige 6xxx/7xxx = samme måned i fjor + 3 %. Tap på krav (7830) og avskrivning (6015) er ikke budsjettert. Planen forutså ikke engangshendelser, som storkunden som gikk tapt i 2023–24. Fortegnsregel: hovedbokens fortegn er kostnad positiv, inntekt negativ, og avvik = faktisk − budsjett; positivt avvik på en kostnad er overforbruk, negativt avvik på inntekt er mer inntekt enn planlagt. Kortene viser inntekt og resultat med positivt fortegn (mer inntekt eller resultat enn planlagt er grønt); diagram og tabell beholder hovedbokens fortegn. Grønn = gunstig, rød = ugunstig.",
    },
    "prj_title": {"en": "Projects", "pl": "Projekty", "no": "Prosjekter"},
    "prj_count": {"en": "Projects with activity", "pl": "Projekty z aktywnością", "no": "Prosjekter med aktivitet"},
    "prj_revenue": {"en": "Project revenue", "pl": "Przychód projektów", "no": "Prosjektinntekt"},
    "prj_labor": {"en": "Project labour cost", "pl": "Koszt pracy projektów", "no": "Prosjektets lønnskostnad"},
    "prj_margin": {"en": "Project margin", "pl": "Marża projektów", "no": "Prosjektmargin"},
    "prj_hours": {"en": "Hours on projects", "pl": "Godziny na projektach", "no": "Timer på prosjekter"},
    "prj_rev_per_hour": {"en": "Revenue per hour", "pl": "Przychód na godzinę", "no": "Inntekt per time"},
    "prj_cost_per_hour": {"en": "Labour cost per hour", "pl": "Koszt pracy na godzinę", "no": "Lønnskostnad per time"},
    "prj_ranking": {"en": "Projects ranked by margin (top 15)", "pl": "Projekty wg marży (top 15)", "no": "Prosjekter rangert etter margin (topp 15)"},
    "prj_table": {"en": "All projects", "pl": "Wszystkie projekty", "no": "Alle prosjekter"},
    "prj_project": {"en": "Project", "pl": "Projekt", "no": "Prosjekt"},
    "prj_customer": {"en": "Customer", "pl": "Klient", "no": "Kunde"},
    "prj_start": {"en": "Start", "pl": "Start", "no": "Start"},
    "prj_margin_pct": {"en": "Margin %", "pl": "Marża %", "no": "Margin %"},
    "prj_choose": {"en": "Project", "pl": "Projekt", "no": "Prosjekt"},
    "prj_cumulative": {"en": "Cumulative revenue and margin (whole project history)", "pl": "Przychód i marża narastająco (cała historia projektu)", "no": "Kumulativ inntekt og margin (hele prosjekthistorikken)"},
    "prj_cum_revenue": {"en": "Cumulative revenue", "pl": "Przychód narastająco", "no": "Kumulativ inntekt"},
    "prj_cum_margin": {"en": "Cumulative margin", "pl": "Marża narastająco", "no": "Kumulativ margin"},
    "prj_reconciled": {
        "en": "Reconciled: project revenue {rev} = revenue of the P&L for the same period. Labour cost on projects {lab} is {pct} of the labour accounts ({total}); the rest has no project (internal work, sickness, leave).",
        "pl": "Zgodne: przychód projektów {rev} = przychód z P&L za ten sam okres. Koszt pracy na projektach {lab} to {pct} kont płacowych ({total}); reszta nie ma projektu (praca wewnętrzna, choroba, urlopy).",
        "no": "Avstemt: prosjektinntekt {rev} = inntekt i resultatregnskapet for samme periode. Lønnskostnad på prosjekter {lab} er {pct} av lønnskontoene ({total}); resten har ikke prosjekt (internt arbeid, sykdom, permisjon).",
    },
    "prj_not_reconciled": {
        "en": "Project revenue {rev} differs from the P&L revenue {pl} by {diff}.",
        "pl": "Przychód projektów {rev} różni się od przychodu z P&L {pl} o {diff}.",
        "no": "Prosjektinntekt {rev} avviker fra inntekten i resultatregnskapet {pl} med {diff}.",
    },
    "prj_note": {
        "en": "Only labour is allocated to a project (in proportion to the hours the employee logged on projects that month); COGS and overhead are not, so the project margin is revenue minus labour, a contribution margin, not a net margin. Revenue is net of credit notes (a credit note carries the project of its invoice). Hours are those logged on the project; cost per hour is labour cost divided by those hours, so cost follows hours.",
        "pl": "Do projektu przypisany jest tylko koszt pracy (proporcjonalnie do godzin zalogowanych przez pracownika na projektach w danym miesiącu); COGS i koszty ogólne nie są przypisywane, więc marża projektu to przychód minus praca, czyli marża wkładu, a nie netto. Przychód jest po notach kredytowych (nota ma projekt swojej faktury). Godziny to te zalogowane na projekcie; koszt na godzinę to koszt pracy podzielony przez te godziny, więc koszt podąża za godzinami.",
        "no": "Bare lønn fordeles på prosjekt (i forhold til timene den ansatte førte på prosjekter den måneden); COGS og felleskostnader fordeles ikke, så prosjektmarginen er inntekt minus lønn, en bidragsmargin og ikke nettomargin. Inntekten er netto etter kreditnotaer (en kreditnota har prosjektet til fakturaen). Timer er de som er ført på prosjektet; kostnad per time er lønnskostnad delt på disse timene, så kostnaden følger timene.",
    },
    "dq_title": {"en": "Data quality", "pl": "Jakość danych", "no": "Datakvalitet"},
    "dq_intro": {
        "en": "A data-quality lab on an uploaded Excel export (the clean export, or the 'dirty' one with injected defects and a ground-truth sheet). The file is read in memory only; nothing is stored, and the database and the other pages are not touched.",
        "pl": "Laboratorium jakości danych na wgranym eksporcie Excel (czysty eksport albo „brudny” z wstrzykniętymi defektami i arkuszem prawdy). Plik jest czytany tylko w pamięci; nic nie jest zapisywane, a baza i inne strony pozostają nietknięte.",
        "no": "Et datakvalitetslaboratorium på en opplastet Excel-eksport (den rene eksporten, eller den «skitne» med injiserte feil og et fasitark). Filen leses bare i minnet; ingenting lagres, og databasen og de andre sidene berøres ikke.",
    },
    "dq_upload": {"en": "Upload norfingen_export_dirty.xlsx", "pl": "Wgraj norfingen_export_dirty.xlsx", "no": "Last opp norfingen_export_dirty.xlsx"},
    "dq_upload_help": {"en": "An .xlsx export. It stays a local file; it is not committed or sent anywhere.", "pl": "Eksport .xlsx. Pozostaje lokalnym plikiem; nie jest commitowany ani nigdzie wysyłany.", "no": "En .xlsx-eksport. Den forblir en lokal fil; den committes eller sendes ikke noe sted."},
    "dq_waiting": {"en": "Upload an export to start.", "pl": "Wgraj eksport, aby zacząć.", "no": "Last opp en eksport for å starte."},
    "dq_read_error": {"en": "The file could not be read as an Excel workbook: {error}", "pl": "Nie udało się odczytać pliku jako skoroszytu Excel: {error}", "no": "Filen kunne ikke leses som en Excel-arbeidsbok: {error}"},
    "dq_file_ok": {"en": "File read: {sheets} sheets, all expected sheets and columns present.", "pl": "Plik odczytany: {sheets} arkuszy, wszystkie oczekiwane arkusze i kolumny są.", "no": "Fil lest: {sheets} ark, alle forventede ark og kolonner finnes."},
    "dq_missing_sheets": {"en": "Missing sheets: {names}", "pl": "Brakujące arkusze: {names}", "no": "Manglende ark: {names}"},
    "dq_missing_columns": {"en": "Missing columns in {sheet}: {names}", "pl": "Brakujące kolumny w {sheet}: {names}", "no": "Manglende kolonner i {sheet}: {names}"},
    "dq_gt_missing_columns": {"en": "The ground-truth sheet lacks columns: {names}", "pl": "W arkuszu prawdy brakuje kolumn: {names}", "no": "Fasitarket mangler kolonner: {names}"},
    "dq_no_ground_truth": {
        "en": "This file has no dq_ground_truth sheet, so it looks like a clean export: the detectors can still be run on it (they should find nothing), but there is no ground truth to compare with.",
        "pl": "W tym pliku nie ma arkusza dq_ground_truth, więc wygląda na czysty eksport: detektory można na nim uruchomić (nic nie powinny znaleźć), ale nie ma prawdy do porównania.",
        "no": "Denne filen har ikke arket dq_ground_truth, så den ser ut som en ren eksport: detektorene kan fortsatt kjøres på den (de bør ikke finne noe), men det finnes ingen fasit å sammenligne med.",
    },
    "dq_defects": {"en": "Injected defects", "pl": "Wstrzyknięte defekty", "no": "Injiserte feil"},
    "dq_family_master_data": {"en": "Master data", "pl": "Dane podstawowe", "no": "Stamdata"},
    "dq_family_purchase_documents": {"en": "Purchase documents", "pl": "Dokumenty zakupu", "no": "Innkjøpsdokumenter"},
    "dq_family_general_ledger": {"en": "General ledger", "pl": "Księga główna", "no": "Hovedbok"},
    "dq_family_sales_and_hours": {"en": "Sales invoices and hours", "pl": "Faktury sprzedaży i godziny", "no": "Salgsfakturaer og timer"},
    "dq_severity_high": {"en": "High severity", "pl": "Ważność wysoka", "no": "Høy alvorlighet"},
    "dq_severity_medium": {"en": "Medium severity", "pl": "Ważność średnia", "no": "Middels alvorlighet"},
    "dq_severity_low": {"en": "Low severity", "pl": "Ważność niska", "no": "Lav alvorlighet"},
    "dq_types_title": {"en": "Defect types", "pl": "Typy defektów", "no": "Feiltyper"},
    "dq_col_family": {"en": "Family", "pl": "Rodzina", "no": "Familie"},
    "dq_col_type": {"en": "Defect type", "pl": "Typ defektu", "no": "Feiltype"},
    "dq_col_count": {"en": "Count", "pl": "Liczba", "no": "Antall"},
    "dq_col_tables": {"en": "Table(s)", "pl": "Tabele", "no": "Tabell(er)"},
    "dq_col_severity_mix": {"en": "High / medium / low", "pl": "Wysoka / średnia / niska", "no": "Høy / middels / lav"},
    "dq_col_invariant": {"en": "Breaks a clean-suite check", "pl": "Łamie test czystego zestawu", "no": "Bryter en test i rent sett"},
    "dq_explorer": {"en": "Explorer", "pl": "Eksplorator", "no": "Utforsker"},
    "dq_filter_family": {"en": "Family", "pl": "Rodzina", "no": "Familie"},
    "dq_filter_type": {"en": "Defect type", "pl": "Typ defektu", "no": "Feiltype"},
    "dq_filter_severity": {"en": "Severity", "pl": "Ważność", "no": "Alvorlighet"},
    "dq_filter_table": {"en": "Table", "pl": "Tabela", "no": "Tabell"},
    "dq_shown": {"en": "{n} of {total} defects shown", "pl": "Pokazano {n} z {total} defektów", "no": "{n} av {total} feil vist"},
    "dq_col_original": {"en": "Original value", "pl": "Wartość oryginalna", "no": "Opprinnelig verdi"},
    "dq_col_dirty": {"en": "Dirty value", "pl": "Wartość zepsuta", "no": "Skitten verdi"},
    "dq_col_description": {"en": "Description", "pl": "Opis", "no": "Beskrivelse"},
    "dq_col_detection": {"en": "How it is found", "pl": "Jak go wykryć", "no": "Hvordan den finnes"},
    "dq_col_record": {"en": "Record", "pl": "Rekord", "no": "Post"},
    "dq_col_field": {"en": "Field", "pl": "Pole", "no": "Felt"},
    "dq_col_severity": {"en": "Severity", "pl": "Ważność", "no": "Alvorlighet"},
    "dq_gt_note": {
        "en": "Ground-truth texts (descriptions, detection rules, values) are shown as delivered in the file, in English. About 200 of the 350 defects can be found from the export alone; the rest need the database (see the scoring section in the next steps).",
        "pl": "Teksty prawdy (opisy, reguły wykrycia, wartości) pokazane są tak, jak są w pliku, po angielsku. Około 200 z 350 defektów można znaleźć samym eksportem; reszta wymaga bazy (patrz sekcja oceny w kolejnych krokach).",
        "no": "Fasittekstene (beskrivelser, oppdagelsesregler, verdier) vises slik de står i filen, på engelsk. Omtrent 200 av de 350 feilene kan finnes fra eksporten alene; resten krever databasen (se vurderingsdelen i de neste stegene).",
    },
    "dqr_unbalanced_title": {"en": "Unbalanced vouchers", "pl": "Niezbilansowane wouchery", "no": "Ubalanserte bilag"},
    "dqr_unbalanced_desc": {
        "en": "Per voucher_number: abs(sum of amount) > 0.004. Classified by the size of the gap: up to 0.05 an øre-rounding difference, up to 250 an unbalanced voucher, above 250 a flipped sign (the gap is twice the VAT).",
        "pl": "Dla każdego voucher_number: abs(suma kwot) > 0,004. Klasyfikacja wg wielkości różnicy: do 0,05 zaokrąglenie do øre, do 250 niezbilansowany voucher, powyżej 250 odwrócony znak (różnica to dwukrotny VAT).",
        "no": "Per voucher_number: abs(sum av beløp) > 0,004. Klassifisert etter størrelsen på differansen: opptil 0,05 øreavrunding, opptil 250 ubalansert bilag, over 250 snudd fortegn (differansen er dobbel MVA).",
    },
    "dqr_weekend_title": {"en": "Weekend postings", "pl": "Księgowania w weekend", "no": "Bokføring i helg"},
    "dqr_weekend_desc": {
        "en": "Vouchers of type OPERATING_COST dated on a Saturday or Sunday (they are booked on working days).",
        "pl": "Wouchery typu OPERATING_COST z datą w sobotę lub niedzielę (są księgowane w dni robocze).",
        "no": "Bilag av type OPERATING_COST datert lørdag eller søndag (de bokføres på virkedager).",
    },
    "dqr_missing_vat_title": {"en": "Missing VAT code", "pl": "Brak kodu VAT", "no": "Manglende MVA-kode"},
    "dqr_missing_vat_desc": {
        "en": "Expense line (accounts 4000-7999) with an empty vat_amount in a voucher that has an input-VAT line (2710).",
        "pl": "Linia kosztowa (konta 4000-7999) z pustym vat_amount w voucherze, który ma linię VAT naliczonego (2710).",
        "no": "Kostnadslinje (konto 4000-7999) med tomt vat_amount i et bilag som har en inngående MVA-linje (2710).",
    },
    "dqr_miscoded_title": {"en": "Miscoded account (department)", "pl": "Błędne konto (dział)", "no": "Feil konto (avdeling)"},
    "dqr_miscoded_desc": {
        "en": "Line of an OPERATING_COST / INCOMING_INVOICE voucher whose department_id differs from the department rule of its account. Payroll accounts follow the employee and are not part of the rule.",
        "pl": "Linia vouchera OPERATING_COST / INCOMING_INVOICE, której department_id różni się od reguły działu jej konta. Konta płacowe podążają za pracownikiem i nie należą do reguły.",
        "no": "Linje i et OPERATING_COST- / INCOMING_INVOICE-bilag der department_id avviker fra avdelingsregelen for kontoen. Lønnskontoer følger den ansatte og er ikke en del av regelen.",
    },
    "dqr_dup_purchase_title": {"en": "Duplicate purchase invoices", "pl": "Zduplikowane faktury zakupu", "no": "Dupliserte innkjøpsfakturaer"},
    "dqr_dup_purchase_desc": {
        "en": "Same supplier_id + invoice_date + gross amount under more than one invoice_number. Classified with the vouchers: a 'Storno <number>' voucher = reversed, two payment (Utbetaling) vouchers = paid twice, otherwise still open.",
        "pl": "Ten sam supplier_id + invoice_date + kwota brutto pod więcej niż jednym invoice_number. Klasyfikacja wg voucherów: voucher „Storno <numer>” = storno, dwa wouchery płatności (Utbetaling) = zapłacone dwa razy, w przeciwnym razie otwarte.",
        "no": "Samme supplier_id + invoice_date + bruttobeløp under mer enn ett invoice_number. Klassifisert med bilagene: et «Storno <nummer>»-bilag = reversert, to betalingsbilag (Utbetaling) = betalt to ganger, ellers fortsatt åpen.",
    },
    "dqr_purchase_due_title": {"en": "Purchase: due before invoice date", "pl": "Zakup: termin przed datą faktury", "no": "Innkjøp: forfall før fakturadato"},
    "dqr_purchase_due_desc": {
        "en": "payment_due_date earlier than invoice_date on a purchase invoice.",
        "pl": "payment_due_date wcześniejszy niż invoice_date na fakturze zakupu.",
        "no": "payment_due_date tidligere enn invoice_date på en innkjøpsfaktura.",
    },
    "dqr_net_vat_title": {"en": "Net + VAT ≠ gross", "pl": "Netto + VAT ≠ brutto", "no": "Netto + MVA ≠ brutto"},
    "dqr_net_vat_desc": {
        "en": "abs(net + VAT − gross) > 0.01 on a purchase invoice.",
        "pl": "abs(netto + VAT − brutto) > 0,01 na fakturze zakupu.",
        "no": "abs(netto + MVA − brutto) > 0,01 på en innkjøpsfaktura.",
    },
    "dqr_sales_due_title": {"en": "Sales: due before invoice date", "pl": "Sprzedaż: termin przed datą faktury", "no": "Salg: forfall før fakturadato"},
    "dqr_sales_due_desc": {
        "en": "payment_due_date earlier than invoice_date on a sales invoice (counted per distinct order_id; the sheet has one row per invoice line).",
        "pl": "payment_due_date wcześniejszy niż invoice_date na fakturze sprzedaży (liczone po unikalnym order_id; arkusz ma jeden wiersz na linię faktury).",
        "no": "payment_due_date tidligere enn invoice_date på en salgsfaktura (talt per unike order_id; arket har én rad per fakturalinje).",
    },
    "dqr_no_terms_title": {"en": "Missing payment terms", "pl": "Brak terminu płatności", "no": "Manglende betalingsbetingelser"},
    "dqr_no_terms_desc": {
        "en": "Sales invoice with an empty payment_due_date.",
        "pl": "Faktura sprzedaży z pustym payment_due_date.",
        "no": "Salgsfaktura med tomt payment_due_date.",
    },
    "dqr_dup_sales_title": {"en": "Duplicate sales invoices", "pl": "Zduplikowane faktury sprzedaży", "no": "Dupliserte salgsfakturaer"},
    "dqr_dup_sales_desc": {
        "en": "Same customer and the same set of line amounts on two invoices issued one day apart, where the later one was never paid or credited. The later invoice is flagged.",
        "pl": "Ten sam klient i ten sam zestaw kwot linii na dwóch fakturach wystawionych w odstępie jednego dnia, gdzie późniejsza nigdy nie została zapłacona ani skorygowana. Oznaczana jest późniejsza faktura.",
        "no": "Samme kunde og samme sett med linjebeløp på to fakturaer utstedt én dag fra hverandre, der den siste aldri ble betalt eller kreditert. Den siste fakturaen flagges.",
    },
    "dqr_name_differs_title": {"en": "Customer name differs from the voucher text", "pl": "Nazwa klienta różni się od tekstu vouchera", "no": "Kundenavn avviker fra bilagsteksten"},
    "dqr_name_differs_desc": {
        "en": "The sales voucher text 'Faktura <number> <date> - <name>' holds the original name; a customer whose customer_name differs from it (typo, case, double or trailing space) is flagged.",
        "pl": "Tekst vouchera sprzedaży „Faktura <numer> <data> - <nazwa>” zawiera oryginalną nazwę; oznaczany jest klient, którego customer_name się różni (literówka, wielkość liter, podwójna lub końcowa spacja).",
        "no": "Salgsbilagsteksten «Faktura <nummer> <dato> - <navn>» inneholder det opprinnelige navnet; en kunde der customer_name avviker (skrivefeil, store/små bokstaver, dobbel eller avsluttende blank) flagges.",
    },
    "dqr_postal_title": {"en": "Invalid postal code", "pl": "Nieprawidłowy kod pocztowy", "no": "Ugyldig postnummer"},
    "dqr_postal_desc": {
        "en": "Customer postal_code that does not match ^[0-9]{4}$ (numeric Excel cells are padded to four digits first, because Excel drops a leading zero).",
        "pl": "postal_code klienta niepasujący do ^[0-9]{4}$ (liczbowe komórki Excela są najpierw dopełniane do czterech cyfr, bo Excel gubi początkowe zero).",
        "no": "Kundens postal_code som ikke samsvarer med ^[0-9]{4}$ (numeriske Excel-celler fylles først til fire sifre, fordi Excel mister ledende null).",
    },
    "dqr_dup_number_title": {"en": "Shared customer number", "pl": "Wspólny numer klienta", "no": "Delt kundenummer"},
    "dqr_dup_number_desc": {
        "en": "One customer_number used by more than one customer_id.",
        "pl": "Jeden customer_number używany przez więcej niż jedno customer_id.",
        "no": "Ett customer_number brukt av mer enn én customer_id.",
    },
    "dqr_wrong_customer_title": {"en": "Receivable on the wrong customer", "pl": "Należność na złym kliencie", "no": "Fordring på feil kunde"},
    "dqr_wrong_customer_desc": {
        "en": "The receivable line (1500) of a sales voucher carries a customer other than the one the invoice belongs to. The invoice is found by voucher date and gross amount, not by customer number, so the two shared numbers do not give false hits (matching by number alone flags 57).",
        "pl": "Linia należności (1500) vouchera sprzedaży ma innego klienta niż ten, do którego należy faktura. Fakturę znajdujemy po dacie vouchera i kwocie brutto, a nie po numerze klienta, więc dwa wspólne numery nie dają fałszywych trafień (samo dopasowanie po numerze oznacza 57).",
        "no": "Fordringslinjen (1500) i et salgsbilag har en annen kunde enn den fakturaen tilhører. Fakturaen finnes via bilagsdato og bruttobeløp, ikke via kundenummer, så de to delte numrene gir ikke falske treff (matching bare på nummer flagger 57).",
    },
    "dq_detectors_title": {"en": "Detectors (rules on the export)", "pl": "Detektory (reguły na eksporcie)", "no": "Detektorer (regler på eksporten)"},
    "dq_detectors_note": {
        "en": "Each rule uses only the data of the export; none uses invoice-number suffixes or the ground-truth text. On a clean export they should find nothing. A hit is a flagged record with the keys needed to compare it with the ground truth in the next step.",
        "pl": "Każda reguła używa tylko danych eksportu; żadna nie korzysta z końcówek numerów faktur ani z tekstów prawdy. Na czystym eksporcie nie powinny niczego znaleźć. Trafienie to oznaczony rekord z kluczami potrzebnymi do porównania z prawdą w następnym kroku.",
        "no": "Hver regel bruker bare data i eksporten; ingen bruker suffikser på fakturanumre eller fasitteksten. På en ren eksport bør de ikke finne noe. Et treff er en flagget post med nøklene som trengs for å sammenligne den med fasiten i neste steg.",
    },
    "dq_hits": {"en": "{n} hits", "pl": "{n} trafień", "no": "{n} treff"},
    "dq_reference": {"en": "reference run: {n}", "pl": "przebieg referencyjny: {n}", "no": "referansekjøring: {n}"},
    "dq_no_hits": {"en": "No hits.", "pl": "Brak trafień.", "no": "Ingen treff."},
    "dq_kinds": {"en": "By kind: {kinds}", "pl": "Wg rodzaju: {kinds}", "no": "Etter type: {kinds}"},
    "dq_run_error_missing": {"en": "The sheets or columns this rule needs are missing, so it returned nothing.", "pl": "Brakuje arkuszy lub kolumn potrzebnych tej regule, więc nic nie zwróciła.", "no": "Arkene eller kolonnene denne regelen trenger mangler, så den returnerte ingenting."},
    "dq_score_title": {
        "en": "Scoring against the ground truth",
        "pl": "Ocena względem prawdy",
        "no": "Vurdering mot fasiten",
    },
    "dq_score_note": {
        "en": "A hit is matched to a ground-truth row in one of three ways: by record (the export carries the same key: order_id, customer_id), by keys (the export has no such id, so the keys of the record are compared: amount of the line, date, invoice number, account and department, customers on the line) or by count only (the ground truth has no value to compare, e.g. a VAT code that became empty). Precision = correct hits / hits; recall = found / findable. Findable = the defect type has a rule and the record is not supplier master data (the export has none).",
        "pl": "Trafienie jest dopasowane do wiersza prawdy na jeden z trzech sposobów: po rekordzie (eksport ma ten sam klucz: order_id, customer_id), po kluczach (eksport nie ma takiego id, więc porównujemy klucze rekordu: kwotę linii, datę, numer faktury, konto i dział, klientów na linii) albo tylko po liczbie (prawda nie ma wartości do porównania, np. kod VAT, który stał się pusty). Precyzja = poprawne trafienia / trafienia; czułość = znalezione / możliwe do znalezienia. Możliwe do znalezienia = typ defektu ma regułę, a rekord nie jest daną podstawową dostawcy (eksport ich nie ma).",
        "no": "Et treff kobles til en fasitrad på én av tre måter: via post (eksporten har samme nøkkel: order_id, customer_id), via nøkler (eksporten har ikke slik id, så postens nøkler sammenlignes: linjebeløp, dato, fakturanummer, konto og avdeling, kunder på linjen) eller bare via antall (fasiten har ingen verdi å sammenligne, f.eks. en MVA-kode som ble tom). Presisjon = riktige treff / treff; gjenfinning = funnet / mulig å finne. Mulig å finne = feiltypen har en regel og posten er ikke leverandørstamdata (eksporten har ingen).",
    },
    "dq_kpi_findable": {
        "en": "Findable from the export",
        "pl": "Do znalezienia z eksportu",
        "no": "Mulig å finne fra eksporten",
    },
    "dq_kpi_hits": {
        "en": "Hits",
        "pl": "Trafienia",
        "no": "Treff",
    },
    "dq_kpi_found": {
        "en": "Found (correct)",
        "pl": "Znalezione (poprawne)",
        "no": "Funnet (riktig)",
    },
    "dq_kpi_precision": {
        "en": "Precision",
        "pl": "Precyzja",
        "no": "Presisjon",
    },
    "dq_kpi_recall": {
        "en": "Recall",
        "pl": "Czułość",
        "no": "Gjenfinning",
    },
    "dq_col_injected": {
        "en": "Injected",
        "pl": "Wstrzyknięte",
        "no": "Injisert",
    },
    "dq_col_findable": {
        "en": "Findable",
        "pl": "Do znalezienia",
        "no": "Mulig å finne",
    },
    "dq_col_hits": {
        "en": "Hits",
        "pl": "Trafienia",
        "no": "Treff",
    },
    "dq_col_found": {
        "en": "Found",
        "pl": "Znalezione",
        "no": "Funnet",
    },
    "dq_col_precision": {
        "en": "Precision",
        "pl": "Precyzja",
        "no": "Presisjon",
    },
    "dq_col_recall": {
        "en": "Recall",
        "pl": "Czułość",
        "no": "Gjenfinning",
    },
    "dq_col_mapping": {
        "en": "Mapped by",
        "pl": "Dopasowanie",
        "no": "Koblet via",
    },
    "dq_map_record": {
        "en": "record",
        "pl": "rekord",
        "no": "post",
    },
    "dq_map_keys": {
        "en": "keys",
        "pl": "klucze",
        "no": "nøkler",
    },
    "dq_map_aggregate": {
        "en": "count only",
        "pl": "tylko liczba",
        "no": "bare antall",
    },
    "dq_chart_family": {
        "en": "Injected, findable and found per family",
        "pl": "Wstrzyknięte, do znalezienia i znalezione wg rodziny",
        "no": "Injisert, mulig å finne og funnet per familie",
    },
    "dq_missed_title": {
        "en": "Missed defects and false-positive hits",
        "pl": "Pominięte defekty i fałszywe trafienia",
        "no": "Oversette feil og falske treff",
    },
    "dq_none_missed": {
        "en": "No missed defects and no false positives: every findable defect was found and every hit matched a defect.",
        "pl": "Brak pominiętych defektów i fałszywych trafień: każdy możliwy do znalezienia defekt został znaleziony, a każde trafienie pasuje do defektu.",
        "no": "Ingen oversette feil og ingen falske treff: hver mulig feil ble funnet og hvert treff passet til en feil.",
    },
    "dq_missed": {
        "en": "Missed",
        "pl": "Pominięte",
        "no": "Oversett",
    },
    "dq_false_positives": {
        "en": "False positives",
        "pl": "Fałszywe trafienia",
        "no": "Falske treff",
    },
    "dq_nd_title": {
        "en": "Not detectable from this export",
        "pl": "Niewykrywalne z tego eksportu",
        "no": "Ikke mulig å finne fra denne eksporten",
    },
    "dq_nd_note": {
        "en": "These defects need the database: the export lacks the data they live in. The last column is the check of the clean ledger suite each would have broken.",
        "pl": "Te defekty wymagają bazy: eksport nie zawiera danych, w których występują. Ostatnia kolumna to test czystego zestawu księgi, który każdy z nich by złamał.",
        "no": "Disse feilene krever databasen: eksporten mangler dataene de ligger i. Siste kolonne er testen i det rene hovedbokssettet hver av dem ville brutt.",
    },
    "dq_col_reason": {
        "en": "Why it cannot be found",
        "pl": "Dlaczego nie da się znaleźć",
        "no": "Hvorfor den ikke kan finnes",
    },
    "dq_col_check": {
        "en": "Clean-suite check it breaks",
        "pl": "Test czystego zestawu, który łamie",
        "no": "Test i rent sett den bryter",
    },
    "dq_nd_no_orders_card": {
        "en": "A customer card with no orders: the export lists customers only through their invoices.",
        "pl": "Karta klienta bez zamówień: eksport zawiera klientów tylko przez ich faktury.",
        "no": "Et kundekort uten ordrer: eksporten har kunder bare gjennom fakturaene deres.",
    },
    "dq_nd_suppliers_not_exported": {
        "en": "Supplier master data (name, postal code, organisation number, city) is not in the export, or those suppliers have no purchase invoices.",
        "pl": "Danych podstawowych dostawców (nazwa, kod pocztowy, numer organizacji, miasto) nie ma w eksporcie albo ci dostawcy nie mają faktur zakupu.",
        "no": "Leverandørstamdata (navn, postnummer, organisasjonsnummer, by) finnes ikke i eksporten, eller leverandørene har ingen innkjøpsfakturaer.",
    },
    "dq_nd_bank_not_exported": {
        "en": "Supplier payments are in the bank table, which is not exported.",
        "pl": "Płatności dostawców są w tabeli bankowej, która nie jest eksportowana.",
        "no": "Leverandørbetalinger ligger i banktabellen, som ikke eksporteres.",
    },
    "dq_nd_no_vouchers_sheet": {
        "en": "A voucher with no lines has no row in the ledger export, and there is no vouchers sheet.",
        "pl": "Voucher bez linii nie ma wiersza w eksporcie księgi, a arkusza voucherów nie ma.",
        "no": "Et bilag uten linjer har ingen rad i hovedboksekseksporten, og det finnes ikke noe bilagsark.",
    },
    "dq_nd_hours_not_exported": {
        "en": "Hours are not exported.",
        "pl": "Godziny nie są eksportowane.",
        "no": "Timer eksporteres ikke.",
    },
    "dq_nd_needs_register": {
        "en": "Needs a postal register (Bring) to decide whether a city fits a postal code.",
        "pl": "Wymaga rejestru kodów pocztowych (Bring), aby ocenić, czy miasto pasuje do kodu.",
        "no": "Trenger et postnummerregister (Bring) for å avgjøre om en by passer til et postnummer.",
    },
    "dq_impact_title": {
        "en": "Effect on the numbers",
        "pl": "Wpływ na liczby",
        "no": "Effekt på tallene",
    },
    "dq_clean_upload": {
        "en": "Optional: upload the clean export to compare with",
        "pl": "Opcjonalnie: wgraj czysty eksport do porównania",
        "no": "Valgfritt: last opp den rene eksporten for sammenligning",
    },
    "dq_clean_help": {
        "en": "The clean export of the same run (same data without the injected defects). Read in memory only, like the first file.",
        "pl": "Czysty eksport tego samego przebiegu (te same dane bez wstrzykniętych defektów). Czytany tylko w pamięci, jak pierwszy plik.",
        "no": "Den rene eksporten fra samme kjøring (samme data uten de injiserte feilene). Leses bare i minnet, som den første filen.",
    },
    "dq_impact_note": {
        "en": "KPIs are computed from the ledger sheet (Postingi_GL) and the sales sheet of each file: revenue = accounts 3000-3999, EBIT = accounts 3000-7999 (revenue positive), receivables = 1500, payables = 2400, bank = 1910; balances are at the last month of the year, flows are for the year. Invoices = distinct order_id by invoice year, vouchers = distinct voucher_number.",
        "pl": "KPI liczone są z arkusza księgi (Postingi_GL) i arkusza sprzedaży każdego pliku: przychód = konta 3000-3999, EBIT = konta 3000-7999 (przychód dodatni), należności = 1500, zobowiązania = 2400, bank = 1910; salda są z ostatniego miesiąca roku, przepływy za rok. Faktury = unikalne order_id wg roku faktury, wouchery = unikalne voucher_number.",
        "no": "KPI-ene beregnes fra hovedboksarket (Postingi_GL) og salgsarket i hver fil: inntekt = konto 3000-3999, EBIT = konto 3000-7999 (inntekt positiv), fordringer = 1500, gjeld = 2400, bank = 1910; saldoer er per siste måned i året, strømmer for året. Fakturaer = unike order_id etter fakturaår, bilag = unike voucher_number.",
    },
    "dq_no_clean": {
        "en": "No clean export uploaded: the dirty KPIs are shown alone. The comparison needs a clean export with the sheets Postingi_GL (with date, account_number, amount and voucher_number) and Faktury_sprzedazy.",
        "pl": "Nie wgrano czystego eksportu: pokazane są same KPI brudnego. Porównanie wymaga czystego eksportu z arkuszami Postingi_GL (z date, account_number, amount i voucher_number) oraz Faktury_sprzedazy.",
        "no": "Ingen ren eksport er lastet opp: bare KPI-ene for den skitne vises. Sammenligningen krever en ren eksport med arkene Postingi_GL (med date, account_number, amount og voucher_number) og Faktury_sprzedazy.",
    },
    "dq_clean_missing": {
        "en": "The clean file lacks: {names}. Counts or measures that need them are shown as — .",
        "pl": "W czystym pliku brakuje: {names}. Liczby lub miary, które ich potrzebują, są pokazane jako — .",
        "no": "Den rene filen mangler: {names}. Tall eller mål som trenger dem vises som — .",
    },
    "dq_clean_unusable": {
        "en": "The clean file has no usable ledger sheet, so it cannot be compared.",
        "pl": "Czysty plik nie ma użytecznego arkusza księgi, więc nie można go porównać.",
        "no": "Den rene filen har ikke noe brukbart hovedboksark, så den kan ikke sammenlignes.",
    },
    "dq_col_year": {
        "en": "Year",
        "pl": "Rok",
        "no": "År",
    },
    "dq_col_measure": {
        "en": "Measure",
        "pl": "Miara",
        "no": "Mål",
    },
    "dq_col_dirty_kpi": {
        "en": "Dirty",
        "pl": "Brudny",
        "no": "Skitten",
    },
    "dq_col_clean_kpi": {
        "en": "Clean",
        "pl": "Czysty",
        "no": "Ren",
    },
    "dq_col_diff": {
        "en": "Difference",
        "pl": "Różnica",
        "no": "Differanse",
    },
    "dq_col_pct": {
        "en": "Difference %",
        "pl": "Różnica %",
        "no": "Differanse %",
    },
    "dq_col_month": {
        "en": "Month",
        "pl": "Miesiąc",
        "no": "Måned",
    },
    "dq_drift_title": {
        "en": "KPI drift per year: dirty against clean",
        "pl": "Dryf KPI wg lat: brudny względem czystego",
        "no": "KPI-avvik per år: skitten mot ren",
    },
    "dq_top_months_title": {
        "en": "Months that differ most",
        "pl": "Miesiące o największej różnicy",
        "no": "Måneder med størst forskjell",
    },
    "dq_top_months_measure": {
        "en": "Measure",
        "pl": "Miara",
        "no": "Mål",
    },
    "dq_m_revenue": {
        "en": "Revenue",
        "pl": "Przychód",
        "no": "Inntekt",
    },
    "dq_m_ebit": {
        "en": "Operating result (EBIT)",
        "pl": "Wynik operacyjny (EBIT)",
        "no": "Driftsresultat (EBIT)",
    },
    "dq_m_receivables": {
        "en": "Receivables (1500)",
        "pl": "Należności (1500)",
        "no": "Fordringer (1500)",
    },
    "dq_m_payables": {
        "en": "Supplier payables (2400)",
        "pl": "Zobowiązania wobec dostawców (2400)",
        "no": "Leverandørgjeld (2400)",
    },
    "dq_m_bank": {
        "en": "Bank balance (1910)",
        "pl": "Saldo banku (1910)",
        "no": "Banksaldo (1910)",
    },
    "dq_m_invoices": {
        "en": "Sales invoices (count)",
        "pl": "Faktury sprzedaży (liczba)",
        "no": "Salgsfakturaer (antall)",
    },
    "dq_m_vouchers": {
        "en": "Vouchers (count)",
        "pl": "Wouchery (liczba)",
        "no": "Bilag (antall)",
    },
    "dq_family_effects_title": {
        "en": "How each defect family bends the numbers",
        "pl": "Jak każda rodzina defektów wypacza liczby",
        "no": "Hvordan hver feilfamilie vrir tallene",
    },
    "dq_effect_col_defect": {
        "en": "Defect",
        "pl": "Defekt",
        "no": "Feil",
    },
    "dq_effect_col_n": {
        "en": "Records",
        "pl": "Rekordy",
        "no": "Poster",
    },
    "dq_effect_col_effect": {
        "en": "Measured effect",
        "pl": "Zmierzony efekt",
        "no": "Målt effekt",
    },
    "dq_effect_col_explain": {
        "en": "What it does",
        "pl": "Co robi",
        "no": "Hva den gjør",
    },
    "dqf_dup_sales": {
        "en": "Duplicate sales invoices",
        "pl": "Zduplikowane faktury sprzedaży",
        "no": "Dupliserte salgsfakturaer",
    },
    "dqf_dup_sales_fx": {
        "en": "net {v1} added to revenue, gross {v2} to receivables",
        "pl": "netto {v1} dodane do przychodu, brutto {v2} do należności",
        "no": "netto {v1} lagt til inntekt, brutto {v2} til fordringer",
    },
    "dqf_dup_sales_why": {
        "en": "A re-issued invoice that nobody pays adds revenue, output VAT and a receivable that never closes (it ages into overdue and later a write-off).",
        "pl": "Ponownie wystawiona faktura, której nikt nie płaci, dodaje przychód, VAT należny i należność, która nigdy się nie zamyka (starzeje się do przeterminowania, a potem odpisu).",
        "no": "En gjenutstedt faktura som ingen betaler legger til inntekt, utgående MVA og en fordring som aldri lukkes (den eldes til forfalt og senere tap).",
    },
    "dqf_dup_purchase": {
        "en": "Duplicate purchase invoices",
        "pl": "Zduplikowane faktury zakupu",
        "no": "Dupliserte innkjøpsfakturaer",
    },
    "dqf_dup_purchase_fx": {
        "en": "open copies {v1} in payables, paid twice {v2} paid out twice",
        "pl": "otwarte kopie {v1} w zobowiązaniach, zapłacone dwa razy {v2} wypłacone dwukrotnie",
        "no": "åpne kopier {v1} i gjeld, betalt to ganger {v2} utbetalt to ganger",
    },
    "dqf_dup_purchase_why": {
        "en": "An open copy inflates supplier payables (2400) and cost; a copy paid twice sends the cash out twice; a reversed copy nets to zero but leaves two vouchers.",
        "pl": "Otwarta kopia zawyża zobowiązania wobec dostawców (2400) i koszty; kopia zapłacona dwa razy wysyła gotówkę dwukrotnie; storno daje zero, ale zostawia dwa wouchery.",
        "no": "En åpen kopi blåser opp leverandørgjelden (2400) og kostnaden; en kopi betalt to ganger sender kontantene ut to ganger; en reversert kopi går i null, men etterlater to bilag.",
    },
    "dqf_unbalanced": {
        "en": "Unbalanced vouchers",
        "pl": "Niezbilansowane wouchery",
        "no": "Ubalanserte bilag",
    },
    "dqf_unbalanced_fx": {
        "en": "total gap {v1} in {v2} months",
        "pl": "łączna różnica {v1} w {v2} miesiącach",
        "no": "samlet differanse {v1} i {v2} måneder",
    },
    "dqf_unbalanced_why": {
        "en": "The debit and credit sides differ, so the balance sheet does not balance in the months of the voucher (the balance check fails); a flipped sign moves twice the VAT.",
        "pl": "Strona Wn i Ma się różni, więc bilans nie zgadza się w miesiącach vouchera (kontrola bilansu nie przechodzi); odwrócony znak przesuwa dwukrotny VAT.",
        "no": "Debet- og kreditsiden er ulike, så balansen stemmer ikke i bilagets måneder (balansekontrollen feiler); et snudd fortegn flytter dobbel MVA.",
    },
    "dqf_missing_vat": {
        "en": "Missing VAT code",
        "pl": "Brak kodu VAT",
        "no": "Manglende MVA-kode",
    },
    "dqf_missing_vat_fx": {
        "en": "about {v1} of input VAT not claimed (25 % of the net)",
        "pl": "ok. {v1} VAT naliczonego nieodliczone (25 % netto)",
        "no": "omtrent {v1} inngående MVA ikke krevd (25 % av netto)",
    },
    "dqf_missing_vat_why": {
        "en": "The expense is booked without VAT, so input VAT and the VAT settlement are understated and cost is overstated by the VAT.",
        "pl": "Koszt zaksięgowany bez VAT, więc VAT naliczony i rozliczenie VAT są zaniżone, a koszt zawyżony o VAT.",
        "no": "Kostnaden bokføres uten MVA, så inngående MVA og MVA-oppgjøret er for lave og kostnaden for høy med MVA.",
    },
    "dqf_miscoded": {
        "en": "Miscoded account (department)",
        "pl": "Błędne konto (dział)",
        "no": "Feil konto (avdeling)",
    },
    "dqf_miscoded_fx": {
        "en": "{v1} moved between departments",
        "pl": "{v1} przeniesione między działami",
        "no": "{v1} flyttet mellom avdelinger",
    },
    "dqf_miscoded_why": {
        "en": "Totals and EBIT are unchanged, but the cost lands in the wrong department, so department results and the budget variance are wrong.",
        "pl": "Sumy i EBIT się nie zmieniają, ale koszt trafia do złego działu, więc wyniki działów i odchylenie od budżetu są błędne.",
        "no": "Summer og EBIT er uendret, men kostnaden havner i feil avdeling, så avdelingsresultater og budsjettavvik blir feil.",
    },
    "dqf_net_vat": {
        "en": "Net + VAT ≠ gross",
        "pl": "Netto + VAT ≠ brutto",
        "no": "Netto + MVA ≠ brutto",
    },
    "dqf_net_vat_fx": {
        "en": "net amounts {v1} off",
        "pl": "kwoty netto zawyżone o {v1}",
        "no": "nettobeløp {v1} for høye",
    },
    "dqf_net_vat_why": {
        "en": "The invoice does not add up, so the booked cost or payable differs from the document by the gap.",
        "pl": "Faktura się nie sumuje, więc zaksięgowany koszt lub zobowiązanie różni się od dokumentu o tę różnicę.",
        "no": "Fakturaen summerer seg ikke, så bokført kostnad eller gjeld avviker fra dokumentet med differansen.",
    },
    "dqf_wrong_customer": {
        "en": "Receivable on the wrong customer",
        "pl": "Należność na złym kliencie",
        "no": "Fordring på feil kunde",
    },
    "dqf_wrong_customer_fx": {
        "en": "{v1} sits on the wrong customers",
        "pl": "{v1} jest na złych klientach",
        "no": "{v1} ligger på feil kunder",
    },
    "dqf_wrong_customer_why": {
        "en": "Total receivables are right, but customer balances, ageing per customer and dunning are wrong.",
        "pl": "Suma należności jest poprawna, ale salda klientów, wiekowanie wg klienta i monity są błędne.",
        "no": "Total fordring er riktig, men kundesaldoer, aldersfordeling per kunde og purring blir feil.",
    },
    "dqf_due_dates": {
        "en": "Due before invoice date",
        "pl": "Termin przed datą faktury",
        "no": "Forfall før fakturadato",
    },
    "dqf_due_dates_fx": {
        "en": "{n} invoices look overdue on day one",
        "pl": "{n} faktur wygląda na przeterminowane od pierwszego dnia",
        "no": "{n} fakturaer ser forfalt ut fra dag én",
    },
    "dqf_due_dates_why": {
        "en": "Ageing, overdue share and default interest start too early.",
        "pl": "Wiekowanie, udział przeterminowanych i odsetki za zwłokę zaczynają się za wcześnie.",
        "no": "Aldersfordeling, andel forfalt og forsinkelsesrenter starter for tidlig.",
    },
    "dqf_terms": {
        "en": "Missing payment terms",
        "pl": "Brak terminu płatności",
        "no": "Manglende betalingsbetingelser",
    },
    "dqf_terms_fx": {
        "en": "{n} invoices without a due date",
        "pl": "{n} faktur bez terminu",
        "no": "{n} fakturaer uten forfallsdato",
    },
    "dqf_terms_why": {
        "en": "These invoices never become overdue in the ageing, so receivable risk is understated.",
        "pl": "Te faktury nigdy nie stają się przeterminowane we wiekowaniu, więc ryzyko należności jest zaniżone.",
        "no": "Disse fakturaene blir aldri forfalt i aldersfordelingen, så fordringsrisikoen undervurderes.",
    },
    "dqf_weekend": {
        "en": "Weekend postings",
        "pl": "Księgowania w weekend",
        "no": "Bokføring i helg",
    },
    "dqf_weekend_fx": {
        "en": "{n} vouchers dated on a weekend",
        "pl": "{n} voucherów z datą w weekend",
        "no": "{n} bilag datert i helg",
    },
    "dqf_weekend_why": {
        "en": "Amounts are right, but cost lands on a non-working day: timing, cut-off and working-day reports are off.",
        "pl": "Kwoty są poprawne, ale koszt trafia na dzień wolny: czas, odcięcie okresu i raporty dni roboczych są przesunięte.",
        "no": "Beløpene er riktige, men kostnaden havner på en fridag: tidspunkt, periodeavgrensning og rapporter for virkedager forskyves.",
    },
    "dqf_master": {
        "en": "Customer master data",
        "pl": "Dane podstawowe klientów",
        "no": "Kundestamdata",
    },
    "dqf_master_fx": {
        "en": "{n} customers with a changed name",
        "pl": "{n} klientów ze zmienioną nazwą",
        "no": "{n} kunder med endret navn",
    },
    "dqf_master_why": {
        "en": "Names, postal codes and customer numbers do not move the money, but they break joins, duplicate customers in reports and mail.",
        "pl": "Nazwy, kody pocztowe i numery klientów nie przesuwają pieniędzy, ale psują złączenia, dublują klientów w raportach i wysyłkach.",
        "no": "Navn, postnumre og kundenumre flytter ikke pengene, men ødelegger koblinger og dupliserer kunder i rapporter og utsendelser.",
    },
    "fx_currency": {"en": "Currency", "pl": "Waluta", "no": "Valuta"},
    "fx_foreign_amount": {"en": "Foreign amount (gross)", "pl": "Kwota w walucie (brutto)", "no": "Beløp i valuta (brutto)"},
    "fx_rate": {"en": "Rate (NOK per unit)", "pl": "Kurs (NOK za jednostkę)", "no": "Kurs (NOK per enhet)"},
    "fx_rate_date": {"en": "Rate date", "pl": "Data kursu", "no": "Kursdato"},
    "fx_paid_nok": {"en": "Paid (NOK)", "pl": "Zapłacono (NOK)", "no": "Betalt (NOK)"},
    "fx_difference": {"en": "Exchange difference (NOK)", "pl": "Różnica kursowa (NOK)", "no": "Kursdifferanse (NOK)"},
    "fx_table_note": {
        "en": "Microsoft (USD) and Crayon (EUR) invoice in a foreign currency; all other suppliers are in NOK (shown as \u2014). The booked NOK gross is the foreign amount at the previous business day's Norges Bank rate. Payment is made in the foreign amount at the previous day's rate of the PAYMENT day, so the NOK paid can differ from the booked gross; the difference (loss positive) is the realised exchange difference, booked below EBIT. Foreign amounts are never added across currencies.",
        "pl": "Microsoft (USD) i Crayon (EUR) fakturują w walucie obcej; pozostali dostawcy są w NOK (pokazane jako \u2014). Zaksięgowane brutto w NOK to kwota w walucie po kursie Norges Bank z poprzedniego dnia roboczego. Płatność jest w kwocie obcej po kursie z dnia poprzedzającego DZIEŃ PŁATNOŚCI, więc zapłacone NOK może różnić się od zaksięgowanego brutto; różnica (strata dodatnia) to zrealizowana różnica kursowa, księgowana poniżej EBIT. Kwot w walutach obcych nigdy nie sumujemy między walutami.",
        "no": "Microsoft (USD) og Crayon (EUR) fakturerer i utenlandsk valuta; alle andre leverandører er i NOK (vist som \u2014). Bokført brutto i NOK er valutabeløpet til forrige virkedags kurs fra Norges Bank. Betaling skjer i valutabeløpet til forrige dags kurs for BETALINGSDAGEN, så betalt NOK kan avvike fra bokført brutto; differansen (tap positivt) er realisert kursdifferanse, bokført under EBIT. Valutabeløp summeres aldri på tvers av valutaer.",
    },
    "sup_reconciled": {
        "en": "Reconciled: supplier ledger (account 2400) {ledger} = unpaid purchase invoices {inv} + unpaid COGS payables {cogs}, at booked NOK amounts (as of {date}).",
        "pl": "Zgodne: saldo zobowiązań wobec dostawców (konto 2400) {ledger} = niezapłacone faktury zakupu {inv} + niezapłacone zobowiązania COGS {cogs}, w zaksięgowanych kwotach NOK (stan na {date}).",
        "no": "Avstemt: leverandørgjeld (konto 2400) {ledger} = ubetalte innkjøpsfakturaer {inv} + ubetalte COGS-forpliktelser {cogs}, til bokførte NOK-beløp (per {date}).",
    },
    "sup_not_reconciled": {
        "en": "Supplier ledger (account 2400) {ledger} differs from unpaid documents {docs} by {diff}. Around 31 December this is expected: the year-end revaluation voucher moves 2400 by the exchange effect until the January reversal.",
        "pl": "Saldo konta 2400 {ledger} różni się od niezapłaconych dokumentów {docs} o {diff}. Około 31 grudnia jest to oczekiwane: księgowanie wyceny na koniec roku zmienia 2400 o efekt kursowy aż do storna w styczniu.",
        "no": "Leverandørgjeld (konto 2400) {ledger} avviker fra ubetalte dokumenter {docs} med {diff}. Rundt 31. desember er dette forventet: årsslutt-omvurderingen flytter 2400 med valutaeffekten til reverseringen i januar.",
    },
    "sup_currency_col": {"en": "Currency", "pl": "Waluta", "no": "Valuta"},
    "all_suppliers": {"en": "All suppliers", "pl": "Wszyscy dostawcy", "no": "Alle leverandører"},
    "cogs_filter_label": {"en": "Filter by supplier", "pl": "Filtruj wg dostawcy", "no": "Filtrer på leverandør"},
    "payroll_net": {"en": "Net pay disbursed", "pl": "Wypłacone wynagrodzenia netto", "no": "Utbetalt nettolønn"},
    "payroll_net_note": {
        "en": "Net pay actually paid out (after tax withholding), from payslips. The gross and employer-cost figures below come from the salary specifications and tie to ledger labor cost.",
        "pl": "Wynagrodzenia netto faktycznie wypłacone (po potrąceniu podatku), z list płac. Kwoty brutto i koszt pracodawcy poniżej pochodzą ze specyfikacji płac i zgadzają się z kosztem pracy w księdze.",
        "no": "Nettolønn som faktisk er utbetalt (etter skattetrekk), fra lønnsslipper. Brutto og arbeidsgiverkostnad nedenfor kommer fra lønnsspesifikasjonene og stemmer med lønnskostnaden i hovedboken.",
    },
    "absences": {"en": "Absences", "pl": "Nieobecności", "no": "Fravær"},
    "absences_by_department": {
        "en": "Absences by department", "pl": "Nieobecności wg działu", "no": "Fravær per avdeling",
    },
    "payroll_by_employee": {
        "en": "Payroll by employee", "pl": "Wynagrodzenia wg pracownika", "no": "Lønn per ansatt",
    },
    "employee": {"en": "Employee", "pl": "Pracownik", "no": "Ansatt"},
    "gross_annual": {"en": "Gross annual", "pl": "Brutto rocznie", "no": "Brutto årlig"},
    "yoy_growth": {"en": "YoY growth", "pl": "Wzrost r/r", "no": "Vekst å/å"},
    "employer_cost": {"en": "Employer cost", "pl": "Koszt pracodawcy", "no": "Arbeidsgiverkostnad"},
    "employer_cost_note": {
        "en": "Employer cost = gross × 1.141 (14.1% employer's National Insurance contribution, Zone 1).",
        "pl": "Koszt pracodawcy = brutto × 1,141 (14,1% składki pracodawcy, strefa 1 wg danych z bazy).",
        "no": "Arbeidsgiverkostnad = brutto × 1,141 (14,1% arbeidsgiveravgift, sone 1).",
    },
    "payroll_year_label": {"en": "Year", "pl": "Rok", "no": "År"},
    "select_employee": {"en": "Select employee", "pl": "Wybierz pracownika", "no": "Velg ansatt"},
    "amount_type": {"en": "Amount type", "pl": "Rodzaj kwoty", "no": "Beløpstype"},
    "amount": {"en": "Amount", "pl": "Kwota", "no": "Beløp"},
    "partial_year_note": {
        "en": "year in progress, not fully paid out yet",
        "pl": "rok w trakcie, jeszcze niekompletny",
        "no": "året pågår, ikke fullt utbetalt ennå",
    },
    "days": {"en": "Days", "pl": "Dni", "no": "Dager"},
    "hours": {"en": "Hours", "pl": "Godziny", "no": "Timer"},
    "account": {"en": "Account", "pl": "Konto", "no": "Konto"},
    "flow_type": {"en": "Flow", "pl": "Kierunek", "no": "Retning"},
    "incoming": {"en": "Incoming", "pl": "Wpływy", "no": "Inngående"},
    "outgoing": {"en": "Outgoing", "pl": "Wypływy", "no": "Utgående"},
    "net": {"en": "Net", "pl": "Netto", "no": "Netto"},
}


# customers.nace_name is stored in Norwegian (the source data's own
# language) regardless of UI language — every distinct value present in the
# DB (confirmed via `SELECT DISTINCT nace_name FROM customers`, 18 values,
# not guessed at). NO keeps the original text since it's already Norwegian.
SECTOR_TRANSLATIONS = {
    "Andre helsetjenester": {
        "en": "Other health services", "pl": "Inne usługi zdrowotne", "no": "Andre helsetjenester",
    },
    "Andre tjenester tilknyttet informasjonsteknologi": {
        "en": "Other information technology services",
        "pl": "Inne usługi związane z technologią informacyjną",
        "no": "Andre tjenester tilknyttet informasjonsteknologi",
    },
    "Annen butikkhandel med bredt vareutvalg": {
        "en": "Other retail sale in non-specialized stores",
        "pl": "Pozostała sprzedaż detaliczna w sklepach niewyspecjalizowanych",
        "no": "Annen butikkhandel med bredt vareutvalg",
    },
    "Bankvirksomhet ellers": {
        "en": "Other banking activities", "pl": "Pozostała działalność bankowa", "no": "Bankvirksomhet ellers",
    },
    "Bearbeiding og konservering av fisk, skalldyr og bløtdyr": {
        "en": "Processing and preserving of fish, crustaceans and molluscs",
        "pl": "Przetwarzanie i konserwowanie ryb, skorupiaków i mięczaków",
        "no": "Bearbeiding og konservering av fisk, skalldyr og bløtdyr",
    },
    "Bedriftsrådgivning og annen administrativ rådgivning": {
        "en": "Business and other management consultancy",
        "pl": "Doradztwo biznesowe i pozostałe doradztwo administracyjne",
        "no": "Bedriftsrådgivning og annen administrativ rådgivning",
    },
    "Elektrisk installasjonsarbeid": {
        "en": "Electrical installation work",
        "pl": "Roboty związane z wykonywaniem instalacji elektrycznych",
        "no": "Elektrisk installasjonsarbeid",
    },
    "Godstransport på vei": {
        "en": "Freight transport by road", "pl": "Transport drogowy towarów", "no": "Godstransport på vei",
    },
    "Handel med elektrisitet": {
        "en": "Trade of electricity", "pl": "Handel energią elektryczną", "no": "Handel med elektrisitet",
    },
    "Havbruk av fisk i sjøvann": {
        "en": "Marine fish farming", "pl": "Hodowla ryb morskich", "no": "Havbruk av fisk i sjøvann",
    },
    "Hovedkontortjenester": {
        "en": "Head office activities", "pl": "Działalność centrali firm", "no": "Hovedkontortjenester",
    },
    "Juridisk tjenesteyting": {
        "en": "Legal services", "pl": "Usługi prawne", "no": "Juridisk tjenesteyting",
    },
    "Kjøp og salg av egen fast eiendom": {
        "en": "Buying and selling of own real estate",
        "pl": "Kupno i sprzedaż nieruchomości na własny rachunek",
        "no": "Kjøp og salg av egen fast eiendom",
    },
    "Oppføring av bygninger": {
        "en": "Construction of buildings", "pl": "Wznoszenie budynków", "no": "Oppføring av bygninger",
    },
    "Produksjon av metallkonstruksjoner": {
        "en": "Manufacture of structural metal products",
        "pl": "Produkcja konstrukcji metalowych",
        "no": "Produksjon av metallkonstruksjoner",
    },
    "Sjøtransport med gods": {
        "en": "Sea freight transport", "pl": "Transport morski towarów", "no": "Sjøtransport med gods",
    },
    "Spesialisert designvirksomhet": {
        "en": "Specialized design activities",
        "pl": "Działalność w zakresie specjalistycznego projektowania",
        "no": "Spesialisert designvirksomhet",
    },
    "Vedlikehold og reparasjon av motorvogner": {
        "en": "Maintenance and repair of motor vehicles",
        "pl": "Konserwacja i naprawa pojazdów samochodowych",
        "no": "Vedlikehold og reparasjon av motorvogner",
    },
}


# departments.name — 4 distinct values in the DB (confirmed via
# `SELECT DISTINCT name FROM departments`), each a Norwegian business-
# function name, not a proper noun (unlike company names), so translating
# them is meaningful. NO keeps the original since it's already Norwegian.
DEPARTMENT_TRANSLATIONS = {
    "Leveranse": {"en": "Delivery", "pl": "Realizacja", "no": "Leveranse"},
    "Økonomi": {"en": "Finance", "pl": "Finanse", "no": "Økonomi"},
    "Salg": {"en": "Sales", "pl": "Sprzedaż", "no": "Salg"},
    "Teknologi": {"en": "Technology", "pl": "Technologia", "no": "Teknologi"},
}

# accounts.name for every account in the cost range (4000-7999) actually
# posted to (confirmed via a live DISTINCT query against postings JOIN
# accounts, not guessed at) — 17 values, Norwegian GL account names.
ACCOUNT_TRANSLATIONS = {
    "Tap på krav": {"en": "Write-offs of receivables", "pl": "Odpisy należności", "no": "Tap på krav"},
    "Annen driftskostnad": {
        "en": "Other operating expense", "pl": "Inne koszty operacyjne", "no": "Annen driftskostnad",
    },
    "Arbeidsgiveravgift": {
        "en": "Employer's National Insurance contribution",
        "pl": "Składka na ubezpieczenie społeczne pracodawcy",
        "no": "Arbeidsgiveravgift",
    },
    "Avsetning feriepenger": {
        "en": "Holiday pay accrual", "pl": "Rezerwa na wynagrodzenie urlopowe", "no": "Avsetning feriepenger",
    },
    "Driftskostnad Managed IT Support (RMM/EDR/verktøy)": {
        "en": "Managed IT Support operating cost (RMM/EDR/tools)",
        "pl": "Koszt operacyjny Managed IT Support (RMM/EDR/narzędzia)",
        "no": "Driftskostnad Managed IT Support (RMM/EDR/verktøy)",
    },
    "Driftsmateriell for kundeleveranse": {
        "en": "Operating supplies for client delivery",
        "pl": "Materiały eksploatacyjne do realizacji usług dla klientów",
        "no": "Driftsmateriell for kundeleveranse",
    },
    "Forsikringspremier": {
        "en": "Insurance premiums", "pl": "Składki ubezpieczeniowe", "no": "Forsikringspremier",
    },
    "Fremmed tjeneste": {
        "en": "Purchased services", "pl": "Usługi obce", "no": "Fremmed tjeneste",
    },
    "Husleie og leie av lokaler": {
        "en": "Rent and premises lease", "pl": "Czynsz i wynajem lokali", "no": "Husleie og leie av lokaler",
    },
    "Inventar og utstyr": {
        "en": "Furniture and equipment", "pl": "Wyposażenie i sprzęt", "no": "Inventar og utstyr",
    },
    "Kantinetilskudd": {
        "en": "Canteen subsidy", "pl": "Dofinansowanie stołówki", "no": "Kantinetilskudd",
    },
    "Kontorkostnader": {
        "en": "Office expenses", "pl": "Koszty biurowe", "no": "Kontorkostnader",
    },
    "Lisenser og programvare": {
        "en": "Licenses and software", "pl": "Licencje i oprogramowanie", "no": "Lisenser og programvare",
    },
    "Lønn, fast": {
        "en": "Fixed salary", "pl": "Wynagrodzenie stałe", "no": "Lønn, fast",
    },
    "Reisekostnader": {
        "en": "Travel expenses", "pl": "Koszty podróży", "no": "Reisekostnader",
    },
    "Representasjon": {
        "en": "Business entertainment", "pl": "Reprezentacja", "no": "Representasjon",
    },
    "Telefon og internett": {
        "en": "Telephone and internet", "pl": "Telefon i internet", "no": "Telefon og internett",
    },
    "Videresalgskostnad Microsoft/Azure": {
        "en": "Microsoft/Azure resale cost", "pl": "Koszt odsprzedaży Microsoft/Azure",
        "no": "Videresalgskostnad Microsoft/Azure",
    },
}

# employments.employment_type — only one distinct value in the DB
# ("ORDINARY", confirmed via a live query), but it's a raw enum, not a
# label, so it was rendering untranslated in every language.
EMPLOYMENT_TYPE_TRANSLATIONS = {
    "ORDINARY": {"en": "Ordinary", "pl": "Standardowe", "no": "Ordinær"},
}


def t(key: str, lang: str) -> str:
    entry = TRANSLATIONS.get(key)
    if not entry:
        return key
    return entry.get(lang, entry.get("en", key))


def _translate_via(table: dict, value: str | None, lang: str) -> str | None:
    if not value:
        return value
    entry = table.get(value)
    if not entry:
        return value
    return entry.get(lang, value)


def t_sector(nace_name: str | None, lang: str) -> str:
    """Translates a customers.nace_name value (stored in Norwegian) for
    display. Falls back to the raw value for anything not in
    SECTOR_TRANSLATIONS (e.g. null/unexpected data) rather than hiding it."""
    return _translate_via(SECTOR_TRANSLATIONS, nace_name, lang)


CREDIT_REASON_TRANSLATIONS = {
    "Prisjustering": {"en": "Price adjustment", "pl": "Korekta ceny", "no": "Prisjustering"},
    "Feilfakturering": {"en": "Billing error", "pl": "Błąd fakturowania", "no": "Feilfakturering"},
    "Kreditt for nedetid (SLA)": {"en": "Downtime credit (SLA)", "pl": "Rekompensata za przestój (SLA)", "no": "Kreditt for nedetid (SLA)"},
    "Redusert omfang": {"en": "Reduced scope", "pl": "Zmniejszony zakres", "no": "Redusert omfang"},
    "Dobbeltfakturering": {"en": "Double invoicing", "pl": "Podwójne fakturowanie", "no": "Dobbeltfakturering"},
}


def t_credit_reason(reason: str | None, lang: str) -> str | None:
    """Translates a credit_notes.reason value (stored in Norwegian); unknown reasons stay raw."""
    return _translate_via(CREDIT_REASON_TRANSLATIONS, reason, lang)


def t_department(name: str | None, lang: str) -> str:
    """Translates a departments.name value. Falls back to the raw value for
    anything not in DEPARTMENT_TRANSLATIONS."""
    return _translate_via(DEPARTMENT_TRANSLATIONS, name, lang)


def t_account(name: str | None, lang: str) -> str:
    """Translates an accounts.name (GL account) value. Falls back to the
    raw value for anything not in ACCOUNT_TRANSLATIONS."""
    return _translate_via(ACCOUNT_TRANSLATIONS, name, lang)


def t_employment_type(value: str | None, lang: str) -> str:
    """Translates an employments.employment_type raw enum value. Falls back
    to the raw value for anything not in EMPLOYMENT_TYPE_TRANSLATIONS."""
    return _translate_via(EMPLOYMENT_TYPE_TRANSLATIONS, value, lang)
