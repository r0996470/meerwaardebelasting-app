import streamlit as st
from datetime import date, datetime
import json
import io

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Meerwaardebelasting | Martens-Beysen",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── CSS STYLING ────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Import font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main background */
    .stApp {
        background: #f5f7fa;
    }

    /* Hide default header */
    header[data-testid="stHeader"] {
        background: transparent;
    }

    /* ── Top branding bar ── */
    .brand-bar {
        background: linear-gradient(135deg, #1a3a5c 0%, #2563a8 100%);
        padding: 18px 32px;
        border-radius: 12px;
        margin-bottom: 24px;
        display: flex;
        align-items: center;
        gap: 16px;
        box-shadow: 0 4px 16px rgba(26,58,92,0.18);
    }
    .brand-bar h1 {
        color: #fff;
        font-size: 1.45rem;
        font-weight: 700;
        margin: 0;
        letter-spacing: -0.3px;
    }
    .brand-bar p {
        color: rgba(255,255,255,0.75);
        font-size: 0.82rem;
        margin: 2px 0 0 0;
    }
    .brand-icon {
        font-size: 2.2rem;
        line-height: 1;
    }

    /* ── Progress stepper ── */
    .stepper {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0;
        margin: 0 0 28px 0;
    }
    .step {
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .step-circle {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.8rem;
        font-weight: 700;
        border: 2px solid #d1d5db;
        background: #fff;
        color: #9ca3af;
        transition: all 0.3s;
    }
    .step-circle.active {
        background: #2563a8;
        border-color: #2563a8;
        color: #fff;
        box-shadow: 0 0 0 4px rgba(37,99,168,0.15);
    }
    .step-circle.done {
        background: #16a34a;
        border-color: #16a34a;
        color: #fff;
    }
    .step-label {
        font-size: 0.72rem;
        font-weight: 500;
        color: #9ca3af;
        white-space: nowrap;
    }
    .step-label.active { color: #2563a8; font-weight: 600; }
    .step-label.done   { color: #16a34a; }
    .step-connector {
        width: 40px;
        height: 2px;
        background: #e5e7eb;
        margin: 0 4px;
    }
    .step-connector.done { background: #16a34a; }

    /* ── Cards ── */
    .card {
        background: #fff;
        border-radius: 14px;
        padding: 28px 32px;
        margin-bottom: 20px;
        box-shadow: 0 1px 6px rgba(0,0,0,0.07);
        border: 1px solid #e8ecf1;
    }
    .card h3 {
        color: #1a3a5c;
        font-size: 1.05rem;
        font-weight: 700;
        margin: 0 0 18px 0;
        padding-bottom: 12px;
        border-bottom: 2px solid #e8f0fb;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* ── Result boxes ── */
    .result-main {
        background: linear-gradient(135deg, #1a3a5c 0%, #2563a8 100%);
        border-radius: 14px;
        padding: 28px 32px;
        color: #fff;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px rgba(37,99,168,0.25);
    }
    .result-main .label {
        font-size: 0.82rem;
        opacity: 0.8;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 6px;
    }
    .result-main .amount {
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -1px;
        margin: 0;
    }
    .result-main .sub {
        font-size: 0.82rem;
        opacity: 0.7;
        margin-top: 4px;
    }

    .metric-grid {
        display: grid;
        grid-template-columns: 1fr 1fr 1fr;
        gap: 14px;
        margin-bottom: 20px;
    }
    .metric-box {
        background: #fff;
        border-radius: 12px;
        padding: 18px 16px;
        text-align: center;
        border: 1px solid #e8ecf1;
        box-shadow: 0 1px 4px rgba(0,0,0,0.05);
    }
    .metric-box .m-label {
        font-size: 0.72rem;
        color: #6b7280;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin-bottom: 6px;
    }
    .metric-box .m-val {
        font-size: 1.25rem;
        font-weight: 700;
        color: #1a3a5c;
    }
    .metric-box .m-val.green { color: #16a34a; }
    .metric-box .m-val.orange { color: #d97706; }
    .metric-box .m-val.red { color: #dc2626; }

    /* ── Advice box ── */
    .advice-block {
        background: #f0f7ff;
        border-left: 4px solid #2563a8;
        border-radius: 0 10px 10px 0;
        padding: 16px 20px;
        margin: 12px 0;
        font-size: 0.88rem;
        color: #1a3a5c;
        line-height: 1.6;
    }
    .advice-block.warning {
        background: #fffbeb;
        border-left-color: #d97706;
        color: #78350f;
    }
    .advice-block.success {
        background: #f0fdf4;
        border-left-color: #16a34a;
        color: #14532d;
    }
    .advice-block strong { display: block; margin-bottom: 4px; font-size: 0.92rem; }

    /* ── Niet van toepassing banner ── */
    .not-applicable {
        background: #f0fdf4;
        border: 2px solid #16a34a;
        border-radius: 14px;
        padding: 24px 28px;
        text-align: center;
        color: #14532d;
    }
    .not-applicable h2 { font-size: 1.3rem; margin-bottom: 8px; }

    /* ── Buttons ── */
    .stButton > button {
        border-radius: 10px !important;
        font-weight: 600 !important;
        height: 46px !important;
        font-size: 0.9rem !important;
        transition: all 0.2s !important;
    }
    div[data-testid="column"] .stButton > button[kind="primary"] {
        background: #2563a8 !important;
        border-color: #2563a8 !important;
    }

    /* ── Inputs ── */
    .stSelectbox > div > div, .stNumberInput > div > div, .stDateInput > div > div {
        border-radius: 10px !important;
    }

    /* ── Info tooltip ── */
    .info-tip {
        display: inline-block;
        background: #e8f0fb;
        color: #2563a8;
        border-radius: 50%;
        width: 18px;
        height: 18px;
        font-size: 0.72rem;
        font-weight: 700;
        text-align: center;
        line-height: 18px;
        cursor: help;
        margin-left: 4px;
    }

    /* Hide Streamlit footer */
    footer { visibility: hidden; }
    #MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─── CONSTANTS ───────────────────────────────────────────────────────────────
VRIJSTELLING_BASE_2026 = 10_000
INDEXATIEFACTOR = 1.0  # placeholder; update yearly
AANMERKELIJK_BELANG_SCHIJVEN = [
    (1_000_000, 0.0000),
    (2_500_000, 0.0125),
    (5_000_000, 0.0250),
    (10_000_000, 0.0500),
    (float("inf"), 0.1000),
]

# ─── SESSION STATE INIT ─────────────────────────────────────────────────────
def init_state():
    defaults = {
        "stap": 1,
        "belastingplichtige": None,
        "is_vzw": False,
        "is_vastgoedvennootschap": False,
        "is_erkende_vereniging": False,
        "soort_activa": None,
        "buitenlandse_broker": False,
        "aankoopdatum": None,
        "voor_2025": True,
        "aankoopwaarde": 0.0,
        "verkoopwaarde": 0.0,
        "minderwaarde": 0.0,
        "verkoopdatum": None,
        "soort_participatie": "Gewone meerwaarde",
        "burgerlijke_staat": "Alleenstaande",
        "huwelijksstelsel": None,
        "vrijstelling_al_gebruikt": False,
        "gebruikte_vrijstelling": 0.0,
        "vrijstelling_gebruiken": True,
        "jaar": 2026,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─── HELPERS ────────────────────────────────────────────────────────────────
def fmt_eur(val: float) -> str:
    return f"€ {val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def vrijstelling_voor_jaar(burgerlijke_staat, huwelijksstelsel, reeds_gebruikt, jaar):
    base = VRIJSTELLING_BASE_2026 * INDEXATIEFACTOR
    max_opbouw = 5
    opbouw = min(max_opbouw, jaar - 2026) * 1_000
    totaal_basis = base + opbouw
    if burgerlijke_staat == "Gehuwd" and huwelijksstelsel in ("Wettelijk stelsel", "Gemeenschap van goederen"):
        totaal_basis *= 2
    beschikbaar = max(0, totaal_basis - reeds_gebruikt)
    return totaal_basis, beschikbaar

def bereken_aanmerkelijk(meerwaarde):
    belasting = 0
    vorig = 0
    grenzen = [1_000_000, 2_500_000, 5_000_000, 10_000_000]
    tarieven = [0.0, 0.0125, 0.025, 0.05, 0.10]
    for i, grens in enumerate(grenzen):
        in_schijf = max(0, min(meerwaarde, grens) - vorig)
        belasting += in_schijf * tarieven[i]
        vorig = grens
        if meerwaarde <= grens:
            break
    else:
        belasting += (meerwaarde - 10_000_000) * 0.10
    return belasting

def bereken_gewone(meerwaarde, vrijstelling):
    belastbaar = max(0, meerwaarde - vrijstelling)
    return belastbaar * 0.10, belastbaar

def bepaal_opt_in_boodschap(verkoopdatum, soort_activa, buitenlandse_broker):
    if buitenlandse_broker:
        return "warning", "Buitenlandse broker", (
            "Omdat u werkt met een buitenlandse bank, broker of verzekeraar zal de belasting "
            "nooit automatisch worden ingehouden. U moet de meerwaarde zelf aangeven in de personenbelasting."
        )
    if soort_activa in ("Categorie 1: financiële instrumenten", "Categorie 2: verzekeringscontracten"):
        grens_fi = date(2026, 6, 1)
        grens_verz = date(2026, 9, 1)
        grens = grens_verz if soort_activa == "Categorie 2: verzekeringscontracten" else grens_fi
        label = "30 juni 2026" if soort_activa == "Categorie 1: financiële instrumenten" else "31 augustus 2026"
        if verkoopdatum and verkoopdatum < grens:
            return "info", f"Verkoop vóór {label} — opt-in/opt-out keuze", (
                f"Bij een verkoop vóór {label} houdt uw bank de belasting NIET automatisch in. "
                "U kunt kiezen voor een <strong>opt-in</strong>: de bank houdt de belasting in zodat u het niet zelf hoeft aan te geven. "
                "Of u kiest voor een <strong>opt-out</strong>: u geeft de belasting zelf aan in de personenbelasting."
            )
        else:
            return "warning", f"Verkoop ná {label} — automatische inhouding", (
                f"Bij een verkoop ná {label} houdt uw bank de belasting automatisch in. "
                "U kunt kiezen voor een <strong>opt-out</strong>: u laat de bank weten dat u de belasting zelf aangeeft "
                "in de personenbelasting."
            )
    return "info", "Aangifte via belastingaangifte", (
        "Voor crypto-activa, valuta, interne meerwaarden en aanmerkelijk belang wordt er geen roerende voorheffing "
        "toegepast. U geeft de meerwaarde zelf aan in de personenbelasting."
    )


# ─── BRAND BAR ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="brand-bar">
  <div class="brand-icon">📊</div>
  <div>
    <h1>Meerwaardebelasting Berekening</h1>
    <p>Martens-Beysen · Fiscaal advies tool · Aanslagjaar 2026</p>
  </div>
</div>
""", unsafe_allow_html=True)


# ─── STEPPER ────────────────────────────────────────────────────────────────
stap = st.session_state["stap"]
stappen = ["Profiel", "Activa", "Bedragen", "Resultaat"]

def step_class(i):
    if i + 1 < stap: return "done"
    if i + 1 == stap: return "active"
    return ""

html_steps = '<div class="stepper">'
for i, label in enumerate(stappen):
    cls = step_class(i)
    icon = "✓" if cls == "done" else str(i + 1)
    html_steps += f'''
        <div class="step">
            <div class="step-circle {cls}">{icon}</div>
            <span class="step-label {cls}">{label}</span>
        </div>
    '''
    if i < len(stappen) - 1:
        conn_cls = "done" if i + 1 < stap else ""
        html_steps += f'<div class="step-connector {conn_cls}"></div>'
html_steps += '</div>'
st.markdown(html_steps, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# STAP 1 – BELASTINGPLICHTIGE PROFIEL
# ════════════════════════════════════════════════════════════════════════════
if stap == 1:
    st.markdown('<div class="card"><h3>👤 Stap 1 – Profiel van de belastingplichtige</h3>', unsafe_allow_html=True)

    belastingplichtige = st.selectbox(
        "Wie is de belastingplichtige?",
        ["Natuurlijke persoon (PB)", "VZW / Private stichting (RPB)", "Niet-inwoner", "Vennootschap (VenB)"],
        help="De meerwaardebelasting is enkel van toepassing op PB en RPB."
    )
    st.session_state["belastingplichtige"] = belastingplichtige

    if belastingplichtige == "Vennootschap (VenB)":
        is_vastgoed = st.selectbox("Is dit een vastgoedvennootschap?", ["Nee", "Ja"]) == "Ja"
        st.session_state["is_vastgoedvennootschap"] = is_vastgoed

    if belastingplichtige == "VZW / Private stichting (RPB)":
        erkend = st.selectbox(
            "Is het een fiscaal erkende vereniging die aftrekbare giften ontvangt?",
            ["Nee", "Ja"],
            help="Erkende verenigingen zijn vrijgesteld van de meerwaardebelasting."
        ) == "Ja"
        st.session_state["is_erkende_vereniging"] = erkend

    if belastingplichtige == "Natuurlijke persoon (PB)":
        staat = st.selectbox("Burgerlijke staat", ["Alleenstaande", "Gehuwd", "Wettelijk samenwonend"])
        st.session_state["burgerlijke_staat"] = staat
        if staat == "Gehuwd":
            stelsel = st.selectbox(
                "Huwelijksstelsel",
                ["Wettelijk stelsel", "Gemeenschap van goederen", "Scheiding van goederen"],
                help="Wettelijk stelsel en gemeenschap van goederen geven recht op dubbele vrijstelling."
            )
            st.session_state["huwelijksstelsel"] = stelsel
        else:
            st.session_state["huwelijksstelsel"] = None

    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("Volgende →", type="primary", use_container_width=True):
        # Check of belasting van toepassing is
        nvt = False
        reden = ""
        if belastingplichtige == "Vennootschap (VenB)" and not st.session_state["is_vastgoedvennootschap"]:
            nvt = True
            reden = "Vennootschappen vallen onder de vennootschapsbelasting (VenB), niet onder de meerwaardebelasting op FVA."
        if belastingplichtige == "Niet-inwoner":
            nvt = True
            reden = "De meerwaardebelasting is niet van toepassing op niet-inwoners."
        if belastingplichtige == "VZW / Private stichting (RPB)" and st.session_state["is_erkende_vereniging"]:
            nvt = True
            reden = "Fiscaal erkende verenigingen die aftrekbare giften ontvangen zijn vrijgesteld."
        if nvt:
            st.session_state["niet_van_toepassing"] = reden
            st.session_state["stap"] = 4
        else:
            st.session_state.pop("niet_van_toepassing", None)
            st.session_state["stap"] = 2
        st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# STAP 2 – TYPE ACTIVA & DATUMS
# ════════════════════════════════════════════════════════════════════════════
elif stap == 2:
    st.markdown('<div class="card"><h3>📁 Stap 2 – Type financieel activa</h3>', unsafe_allow_html=True)

    soort = st.selectbox(
        "Welke soort financiële activa wordt verkocht?",
        [
            "Categorie 1: financiële instrumenten",
            "Categorie 2: verzekeringscontracten",
            "Categorie 3: crypto-activa",
            "Categorie 4: valuta / beleggingsgoud",
        ],
        help="Cat. 1: aandelen, ETF's, obligaties, opties… | Cat. 2: tak 21, 23, 26 | Cat. 3: crypto | Cat. 4: goud, valuta"
    )
    st.session_state["soort_activa"] = soort

    buitenlands = st.selectbox(
        "Zijn de financiële activa bij een buitenlandse broker, bank of verzekeraar?",
        ["Nee", "Ja"],
        help="Bij buitenlandse instellingen wordt nooit automatisch ingehouden; u moet zelf aangeven."
    ) == "Ja"
    st.session_state["buitenlandse_broker"] = buitenlands

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><h3>📅 Stap 2 – Aankoop & Verkoop</h3>', unsafe_allow_html=True)

    voor_2025 = st.selectbox(
        "Aangekocht vóór 31 december 2025?",
        ["Ja", "Nee"],
        help="Aandelen van vóór 2026 hebben een andere aankoopwaarde-referentie."
    ) == "Ja"
    st.session_state["voor_2025"] = voor_2025

    aankoopdatum = st.date_input(
        "Aankoopdatum",
        value=None,
        min_value=date(1900, 1, 1),
        max_value=date.today(),
        format="DD/MM/YYYY"
    )
    st.session_state["aankoopdatum"] = aankoopdatum

    verkoopdatum = st.date_input(
        "Verkoopdatum (of verwachte datum)",
        value=date.today(),
        min_value=date(2026, 1, 1),
        max_value=date(2030, 12, 31),
        format="DD/MM/YYYY"
    )
    st.session_state["verkoopdatum"] = verkoopdatum

    if voor_2025:
        with st.expander("ℹ️ Info over historische aankoopwaarde (voor 31/12/2025)"):
            st.info(
                "Voor activa aangekocht vóór 31 december 2025 wordt de **waarde op 31/12/2025** als referentiepunt gebruikt, "
                "niet de oorspronkelijke aankoopprijs. "
                "Kunt u de oorspronkelijke aankoopwaarde aantonen, dan mag u de lagere van beide gebruiken. "
                "Zonder bewijs gebruikt de fiscus de waarde op 31/12/2025 als aankoopwaarde. "
                "Meerdere methoden zijn mogelijk; het gemiddelde kan worden genomen."
            )

    st.markdown('</div>', unsafe_allow_html=True)

    # Soort meerwaarde (enkel voor PB met ≥20% participatie)
    if st.session_state["belastingplichtige"] == "Natuurlijke persoon (PB)":
        st.markdown('<div class="card"><h3>📊 Stap 2 – Soort meerwaarde</h3>', unsafe_allow_html=True)
        soort_mv = st.selectbox(
            "Soort participatie / meerwaarde",
            ["Gewone meerwaarde", "Aanmerkelijk belang (≥ 20%)", "Interne meerwaarde"],
            help="Gewone meerwaarde: tarief 10% | Aanmerkelijk belang ≥20%: progressief | Intern (naar eigen holding): 33%"
        )
        st.session_state["soort_participatie"] = soort_mv
        st.markdown('</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Vorige", use_container_width=True):
            st.session_state["stap"] = 1
            st.rerun()
    with col2:
        if st.button("Volgende →", type="primary", use_container_width=True):
            st.session_state["stap"] = 3
            st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# STAP 3 – BEDRAGEN & VRIJSTELLING
# ════════════════════════════════════════════════════════════════════════════
elif stap == 3:
    st.markdown('<div class="card"><h3>💶 Stap 3 – Bedragen</h3>', unsafe_allow_html=True)

    voor_2025 = st.session_state["voor_2025"]

    if voor_2025:
        aankoopwaarde = st.number_input(
            "Aankoopwaarde / waarde op 31/12/2025 (€)",
            min_value=0.0,
            value=float(st.session_state.get("aankoopwaarde", 0)),
            step=100.0,
            format="%.2f",
            help="Gebruik de waarde op 31/12/2025 als referentie, tenzij u de historische aankoopwaarde kunt bewijzen."
        )
    else:
        aankoopwaarde = st.number_input(
            "Aankoopwaarde (€)",
            min_value=0.0,
            value=float(st.session_state.get("aankoopwaarde", 0)),
            step=100.0,
            format="%.2f"
        )
    st.session_state["aankoopwaarde"] = aankoopwaarde

    verkoopwaarde = st.number_input(
        "Verkoopwaarde (€)",
        min_value=0.0,
        value=float(st.session_state.get("verkoopwaarde", 0)),
        step=100.0,
        format="%.2f"
    )
    st.session_state["verkoopwaarde"] = verkoopwaarde

    minderwaarde = st.number_input(
        "Minderwaarde van andere FVA in hetzelfde jaar (€) — optioneel",
        min_value=0.0,
        value=float(st.session_state.get("minderwaarde", 0)),
        step=100.0,
        format="%.2f",
        help="Minderwaarden zijn enkel verrekenbaar binnen dezelfde categorie FVA en hetzelfde aanslagjaar."
    )
    st.session_state["minderwaarde"] = minderwaarde

    meerwaarde_bruto = max(0, verkoopwaarde - aankoopwaarde - minderwaarde)

    if meerwaarde_bruto > 0:
        st.success(f"Berekende meerwaarde: **{fmt_eur(meerwaarde_bruto)}**")
    elif verkoopwaarde > 0 and verkoopwaarde <= aankoopwaarde:
        st.warning("Er is geen meerwaarde (verlies of break-even). Er is geen belasting verschuldigd.")

    st.markdown('</div>', unsafe_allow_html=True)

    # Vrijstelling — enkel voor gewone meerwaarden PB/RPB
    soort_mv = st.session_state.get("soort_participatie", "Gewone meerwaarde")
    if soort_mv == "Gewone meerwaarde" and meerwaarde_bruto > 0:
        st.markdown('<div class="card"><h3>🎁 Stap 3 – Vrijstelling</h3>', unsafe_allow_html=True)

        al_gebruikt = st.selectbox(
            "Hebt u dit jaar al FVA verkocht en de vrijstelling (deels) gebruikt?",
            ["Nee", "Ja"]
        ) == "Ja"
        st.session_state["vrijstelling_al_gebruikt"] = al_gebruikt

        gebruikte_vr = 0.0
        if al_gebruikt:
            gebruikte_vr = st.number_input(
                "Hoeveel van de vrijstelling hebt u al gebruikt dit jaar? (€)",
                min_value=0.0,
                max_value=30_000.0,
                value=float(st.session_state.get("gebruikte_vrijstelling", 0)),
                step=100.0,
                format="%.2f"
            )
        st.session_state["gebruikte_vrijstelling"] = gebruikte_vr

        totaal_vr, beschikbaar_vr = vrijstelling_voor_jaar(
            st.session_state["burgerlijke_staat"],
            st.session_state["huwelijksstelsel"],
            gebruikte_vr,
            st.session_state["jaar"]
        )

        col_a, col_b = st.columns(2)
        col_a.metric("Totale vrijstelling dit jaar", fmt_eur(totaal_vr))
        col_b.metric("Nog beschikbaar", fmt_eur(beschikbaar_vr))

        gebruiken = st.selectbox(
            "Wilt u de vrijstelling toepassen op deze berekening?",
            ["Ja", "Nee"],
            help="U hoeft de vrijstelling niet altijd te gebruiken. Als u de vrijstelling wilt opbouwen, kunt u die bewaren."
        ) == "Ja"
        st.session_state["vrijstelling_gebruiken"] = gebruiken

        st.markdown('</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Vorige", use_container_width=True):
            st.session_state["stap"] = 2
            st.rerun()
    with col2:
        if st.button("Bereken →", type="primary", use_container_width=True):
            st.session_state["stap"] = 4
            st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# STAP 4 – RESULTAAT & ADVIES
# ════════════════════════════════════════════════════════════════════════════
elif stap == 4:

    # ── Niet van toepassing ──
    if "niet_van_toepassing" in st.session_state:
        st.markdown(f"""
        <div class="not-applicable">
            <h2>✅ Meerwaardebelasting niet van toepassing</h2>
            <p>{st.session_state['niet_van_toepassing']}</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("---")
        if st.button("← Nieuwe berekening", type="primary", use_container_width=True):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()
        st.stop()

    # ── Bereken ──
    aankoopwaarde   = st.session_state.get("aankoopwaarde", 0)
    verkoopwaarde   = st.session_state.get("verkoopwaarde", 0)
    minderwaarde    = st.session_state.get("minderwaarde", 0)
    soort_mv        = st.session_state.get("soort_participatie", "Gewone meerwaarde")
    gebruiken       = st.session_state.get("vrijstelling_gebruiken", True)
    gebruikte_vr    = st.session_state.get("gebruikte_vrijstelling", 0)
    buitenlands     = st.session_state.get("buitenlandse_broker", False)
    verkoopdatum    = st.session_state.get("verkoopdatum")
    soort_activa    = st.session_state.get("soort_activa", "")
    jaar            = st.session_state.get("jaar", 2026)

    meerwaarde_bruto = max(0, verkoopwaarde - aankoopwaarde - minderwaarde)

    totaal_vr, beschikbaar_vr = vrijstelling_voor_jaar(
        st.session_state.get("burgerlijke_staat", "Alleenstaande"),
        st.session_state.get("huwelijksstelsel"),
        gebruikte_vr,
        jaar
    )

    if meerwaarde_bruto <= 0:
        # Geen meerwaarde
        st.markdown("""
        <div class="not-applicable">
            <h2>✅ Geen belasting verschuldigd</h2>
            <p>Er is geen meerwaarde gerealiseerd (break-even of verlies). Er is geen meerwaardebelasting verschuldigd.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Berekening per type
        if soort_mv == "Interne meerwaarde":
            belasting = meerwaarde_bruto * 0.33
            tarief_pct = 33.0
            vrijstelling_toegepast = 0
            belastbaar = meerwaarde_bruto
        elif soort_mv == "Aanmerkelijk belang (≥ 20%)":
            belasting = bereken_aanmerkelijk(meerwaarde_bruto)
            tarief_pct = (belasting / meerwaarde_bruto * 100) if meerwaarde_bruto else 0
            vrijstelling_toegepast = 0
            belastbaar = meerwaarde_bruto
        else:  # Gewone meerwaarde
            vr = beschikbaar_vr if gebruiken else 0
            belasting, belastbaar = bereken_gewone(meerwaarde_bruto, vr)
            vrijstelling_toegepast = min(meerwaarde_bruto, vr)
            tarief_pct = 10.0

        # ── Hoofd-resultaat ──
        if belasting == 0:
            kleur_css = "background: linear-gradient(135deg, #15803d 0%, #16a34a 100%);"
        elif belasting < 1000:
            kleur_css = "background: linear-gradient(135deg, #b45309 0%, #d97706 100%);"
        else:
            kleur_css = "background: linear-gradient(135deg, #1a3a5c 0%, #2563a8 100%);"

        st.markdown(f"""
        <div class="result-main" style="{kleur_css}">
            <div class="label">Verschuldigde meerwaardebelasting</div>
            <div class="amount">{fmt_eur(belasting)}</div>
            <div class="sub">Aanslagjaar {jaar} · {soort_mv}</div>
        </div>
        """, unsafe_allow_html=True)

        # ── Metrics ──
        st.markdown(f"""
        <div class="metric-grid">
            <div class="metric-box">
                <div class="m-label">Meerwaarde</div>
                <div class="m-val">{fmt_eur(meerwaarde_bruto)}</div>
            </div>
            <div class="metric-box">
                <div class="m-label">Vrijstelling</div>
                <div class="m-val green">{fmt_eur(vrijstelling_toegepast)}</div>
            </div>
            <div class="metric-box">
                <div class="m-label">Belastbaar bedrag</div>
                <div class="m-val {"red" if belastbaar > 0 else "green"}">{fmt_eur(belastbaar)}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Resterende vrijstelling
        if soort_mv == "Gewone meerwaarde":
            resterend = max(0, beschikbaar_vr - vrijstelling_toegepast)
            st.markdown(f"""
            <div class="metric-grid">
                <div class="metric-box">
                    <div class="m-label">Tarief</div>
                    <div class="m-val">{tarief_pct:.1f}%</div>
                </div>
                <div class="metric-box">
                    <div class="m-label">Resterende vrijstelling</div>
                    <div class="m-val orange">{fmt_eur(resterend)}</div>
                </div>
                <div class="metric-box">
                    <div class="m-label">Totale vrijstelling {jaar}</div>
                    <div class="m-val">{fmt_eur(totaal_vr)}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # ── Adviesblokken ──
        st.markdown('<div class="card"><h3>💡 Advies & Actiepunten</h3>', unsafe_allow_html=True)

        # Opt-in/opt-out
        oi_type, oi_titel, oi_tekst = bepaal_opt_in_boodschap(verkoopdatum, soort_activa, buitenlands)
        oi_css = "warning" if oi_type == "warning" else "advice-block"
        st.markdown(f'<div class="advice-block {oi_css}"><strong>📬 {oi_titel}</strong>{oi_tekst}</div>', unsafe_allow_html=True)

        # Vrijstelling tips
        if soort_mv == "Gewone meerwaarde":
            if not gebruiken and meerwaarde_bruto > 0:
                st.markdown(f"""
                <div class="advice-block warning">
                    <strong>⚠️ Vrijstelling niet gebruikt</strong>
                    U hebt gekozen om de vrijstelling van {fmt_eur(beschikbaar_vr)} niet te benutten. 
                    Overweeg of dit fiscaal optimaal is voor uw situatie.
                </div>
                """, unsafe_allow_html=True)

            if resterend > 0 and belasting == 0:
                st.markdown(f"""
                <div class="advice-block success">
                    <strong>✅ Volledig vrijgesteld</strong>
                    De volledige meerwaarde valt binnen uw vrijstelling. U bent geen meerwaardebelasting verschuldigd.
                    Er blijft nog {fmt_eur(resterend)} vrije ruimte over in uw jaarlijkse vrijstelling.
                </div>
                """, unsafe_allow_html=True)

            # Opbouw vrijstelling tip
            if jaar < 2031:
                st.markdown(f"""
                <div class="advice-block">
                    <strong>📈 Vrijstellingsopbouw</strong>
                    Niet-gebruikte vrijstelling bouwt u op aan €1.000 per jaar gedurende max. 5 jaar. 
                    Uw maximale toekomstige vrijstelling kan oplopen tot 
                    {fmt_eur(totaal_vr + (5 - min(5, jaar - 2026)) * 1000)}.
                </div>
                """, unsafe_allow_html=True)

        # Aanmerkelijk belang
        if soort_mv == "Aanmerkelijk belang (≥ 20%)":
            st.markdown("""
            <div class="advice-block">
                <strong>📊 Aanmerkelijk belang – vrijstelling tot €1.000.000</strong>
                De eerste €1.000.000 meerwaarde is vrijgesteld. Deze vrijstelling geldt per persoon 
                over een periode van 5 jaar. Bedragen daarboven worden progressief belast van 1,25% tot 10%.
            </div>
            """, unsafe_allow_html=True)

        # Interne meerwaarde
        if soort_mv == "Interne meerwaarde":
            st.markdown("""
            <div class="advice-block warning">
                <strong>⚠️ Interne meerwaarde – tarief 33%</strong>
                Bij een overdracht van aandelen naar een eigen holding geldt een vast tarief van 33%, 
                zonder enige vrijstelling. Overleg met een fiscaal adviseur of de transactiestructuur 
                kan worden geoptimaliseerd.
            </div>
            """, unsafe_allow_html=True)

        # Diversificatietip
        st.markdown("""
        <div class="advice-block">
            <strong>🔀 Risicospreiding</strong>
            Het spreiden van uw beleggingen over verschillende financiële activa kan bijdragen tot 
            risicospreiding, maar heeft niet noodzakelijk een directe impact op de belastingdruk.
        </div>
        """, unsafe_allow_html=True)

        # Bewijs aankoopwaarde
        if st.session_state.get("voor_2025"):
            st.markdown("""
            <div class="advice-block warning">
                <strong>📄 Bewijs aankoopwaarde</strong>
                Bewaar al uw aankoopbewijzen zorgvuldig. Kunt u de historische aankoopwaarde niet bewijzen, 
                dan hanteert de fiscus €0 als aankoopwaarde en wordt de volledige verkoopprijs belast.
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        # ── Samenvatting tekst ──
        st.markdown('<div class="card"><h3>📋 Samenvatting</h3>', unsafe_allow_html=True)

        burgerlijke_staat = st.session_state.get("burgerlijke_staat", "")
        stelsel = st.session_state.get("huwelijksstelsel", "")

        samenvatting_regels = [
            f"**Belastingplichtige:** {st.session_state.get('belastingplichtige', '')}",
            f"**Burgerlijke staat:** {burgerlijke_staat}" + (f" – {stelsel}" if stelsel else ""),
            f"**Type activa:** {soort_activa}",
            f"**Soort meerwaarde:** {soort_mv}",
            f"**Aankoopwaarde:** {fmt_eur(aankoopwaarde)}",
            f"**Verkoopwaarde:** {fmt_eur(verkoopwaarde)}",
            f"**Minderwaarde verrekend:** {fmt_eur(minderwaarde)}",
            f"**Bruto meerwaarde:** {fmt_eur(meerwaarde_bruto)}",
            f"**Vrijstelling toegepast:** {fmt_eur(vrijstelling_toegepast)}",
            f"**Belastbaar bedrag:** {fmt_eur(belastbaar)}",
            f"**Belasting (tarief {tarief_pct:.1f}%):** {fmt_eur(belasting)}",
        ]
        for r in samenvatting_regels:
            st.markdown(f"- {r}")

        st.markdown('</div>', unsafe_allow_html=True)

    # ── Nieuwe berekening ──
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Vorige", use_container_width=True):
            st.session_state["stap"] = 3
            st.rerun()
    with col2:
        if st.button("🔄 Nieuwe berekening", type="primary", use_container_width=True):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()

# ─── FOOTER ──────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; color:#9ca3af; font-size:0.75rem; margin-top:32px; padding-bottom:16px;">
    Martens-Beysen © 2026 · Deze tool is louter informatief en vervangt geen fiscaal advies. 
    Raadpleeg steeds een expert voor uw persoonlijke situatie.
</div>
""", unsafe_allow_html=True)