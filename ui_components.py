import streamlit as st

def inject_global_css():
    html = """
        <style>
        /* Global CSS Reset for Streamlit */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&display=swap');

        /* Hide standard Streamlit header, footer, and sidebar */
        [data-testid="stSidebar"] { display: none !important; }
        [data-testid="collapsedControl"] { display: none !important; }
        header[data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: #0A0A0A !important;
            color: #CCCCCC !important;
            -webkit-font-smoothing: antialiased;
        }
        
        /* Main Container Padding Override */
        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 2rem !important;
            max-width: 1200px !important;
        }

        /* Typography Hierarchy */
        h1, h2, h3, .editorial-heading {
            font-family: 'Playfair Display', serif;
            font-weight: 600;
            color: #E6C27A !important; /* Classic Gold */
            margin-bottom: 0.5rem;
        }
        
        .eyebrow {
            font-family: 'Inter', sans-serif;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            font-size: 0.75rem;
            font-weight: 600;
            color: #C5A059 !important; /* Deeper Gold */
            margin-bottom: 0.25rem;
        }

        .subtitle {
            font-family: 'Inter', sans-serif;
            font-size: 1rem;
            color: #999999 !important;
            font-weight: 300;
            margin-bottom: 2rem;
            line-height: 1.5;
        }

        /* Custom Top Navigation */
        .top-nav {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1.5rem 0;
            margin-bottom: 3rem;
            border-bottom: 1px solid #333333;
        }
        
        .top-nav-logo {
            font-family: 'Playfair Display', serif;
            font-weight: 700;
            font-size: 1.25rem;
            letter-spacing: 0.05em;
            color: #E6C27A !important;
            text-decoration: none;
        }
        
        /* KPI Cards */
        .kpi-card {
            background-color: #141414;
            border: 1px solid #333333;
            padding: 1.5rem;
            margin-bottom: 1rem;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        
        .kpi-value {
            font-family: 'Playfair Display', serif;
            font-size: 2.25rem;
            font-weight: 400;
            color: #FFFFFF !important;
            margin-top: 0.25rem;
            margin-bottom: 0.25rem;
        }
        
        /* Watch Card / Catalog Row */
        .watch-row {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
            align-items: center;
            padding: 1rem;
            border-bottom: 1px solid #333333;
            transition: background-color 0.2s ease;
        }
        
        .watch-row:hover {
            background-color: #1A1A1A;
        }
        
        .watch-title {
            font-weight: 600;
            color: #E6C27A !important;
        }
        .watch-meta {
            font-size: 0.85rem;
            color: #999999 !important;
        }
        .watch-price {
            font-family: 'Inter', sans-serif;
            font-weight: 500;
            color: #FFFFFF !important;
        }

        /* Decision Component */
        .decision-card {
            padding: 2.5rem;
            border: 1px solid #333333;
            text-align: left;
            margin-top: 2rem;
            background-color: #141414;
        }
        
        .decision-BUY {
            border-top: 4px solid #C5A059; /* Gold for luxury Buy */
        }
        
        .decision-REVIEW {
            border-top: 4px solid #888888; /* Grey for Review */
        }
        
        .decision-AVOID {
            border-top: 4px solid #555555; /* Dark grey for Avoid */
        }
        
        .decision-headline {
            font-family: 'Playfair Display', serif;
            font-size: 2.5rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        
        .decision-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
            margin-top: 2rem;
            padding-top: 1.5rem;
            border-top: 1px solid #333333;
        }
        
        .decision-metric-label {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #999999 !important;
            margin-bottom: 0.25rem;
        }
        
        .decision-metric-value {
            font-size: 1.25rem;
            font-weight: 500;
            color: #FFFFFF !important;
        }

        /* Nav Cards on Landing Page */
        .landing-nav-card {
            border: 1px solid #333333;
            padding: 2.5rem 2rem;
            height: 100%;
            transition: all 0.3s ease;
            background-color: #141414;
            cursor: pointer;
        }
        
        .landing-nav-card:hover {
            border-color: #C5A059;
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        }
        
        .nav-card-number {
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            font-weight: 600;
            color: #C5A059 !important;
            margin-bottom: 1.5rem;
        }
        
        .nav-card-title {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            margin-bottom: 1rem;
            color: #FFFFFF !important;
        }
        
        .nav-card-desc {
            font-size: 0.95rem;
            color: #999999 !important;
            line-height: 1.5;
            margin-bottom: 2rem;
        }
        
        .nav-card-cta {
            font-size: 0.85rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: #C5A059 !important;
            display: flex;
            align-items: center;
        }
        
        /* Make Streamlit buttons invisible overlays for HTML cards */
        .stButton button {
            border-radius: 0 !important;
            border: 1px solid #C5A059 !important;
            background-color: transparent !important;
            color: #C5A059 !important;
            font-weight: 500 !important;
            transition: all 0.2s !important;
        }
        .stButton button:hover {
            background-color: #C5A059 !important;
            color: #0A0A0A !important;
        }
        
        /* Invisible button overlay class */
        .invisible-btn .stButton button {
            opacity: 0;
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 10;
            cursor: pointer;
        }
        
        /* Clean inputs */
        .stTextInput input, .stSelectbox div[data-baseweb="select"], .stNumberInput input {
            border-radius: 0 !important;
            border: 1px solid #333333 !important;
            background-color: #141414 !important;
            color: #FFFFFF !important;
        }
        
        </style>
    """
    st.html(html)

def render_top_navigation():
    st.html('<div class="top-nav"><div class="top-nav-logo">WGACA</div></div>')
    
    cols = st.columns([1, 1, 1, 6])
    
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'home'
        
    def set_page(page):
        st.session_state.current_page = page
        
    with cols[0]:
        if st.button("HOME", use_container_width=True):
            set_page('home')
    with cols[1]:
        if st.button("EXPLORER", use_container_width=True):
            set_page('explorer')
    with cols[2]:
        if st.button("ANALYSIS", use_container_width=True):
            set_page('analysis')

def render_kpi_card(title, value, subtitle=""):
    html = f"""
    <div class="kpi-card">
        <div class="eyebrow">{title}</div>
        <div class="kpi-value">{value}</div>
        <div class="watch-meta">{subtitle}</div>
    </div>
    """
    st.html(html)

def render_decision_card(recommendation, reason, target_buy_price, margin_amount, margin_pct, vendor_offer):
    color = "#C5A059" if recommendation == "BUY" else ("#888888" if recommendation == "REVIEW" else "#555555")
    html = f"""<div class="decision-card decision-{recommendation}">
<div class="eyebrow" style="color: {color} !important;">RECOMMENDATION</div>
<div class="decision-headline" style="color: {color} !important;">{recommendation}</div>
<div class="subtitle" style="margin-bottom: 0;">{reason}</div>
<div class="decision-grid">
<div>
<div class="decision-metric-label">Vendor Offer</div>
<div class="decision-metric-value">${vendor_offer:,.0f}</div>
</div>
<div>
<div class="decision-metric-label">Target Buy Price</div>
<div class="decision-metric-value">${target_buy_price:,.0f}</div>
</div>
<div>
<div class="decision-metric-label">Est. Gross Spread</div>
<div class="decision-metric-value">${margin_amount:,.0f}</div>
</div>
<div>
<div class="decision-metric-label">Est. Gross Margin</div>
<div class="decision-metric-value">{margin_pct:.1f}%</div>
</div>
</div>
</div>"""
    st.html(html)

def render_section_header(eyebrow, title, subtitle=""):
    html = f"""
    <div style="margin-top: 2rem; margin-bottom: 2rem;">
        <div class="eyebrow">{eyebrow}</div>
        <h2 class="editorial-heading">{title}</h2>
        {f'<div class="subtitle">{subtitle}</div>' if subtitle else ''}
    </div>
    """
    st.html(html)
