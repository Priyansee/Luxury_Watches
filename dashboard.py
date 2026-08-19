import streamlit as st
import plotly.express as px
from data_pipeline import load_data, get_valid_price_data, get_completeness_report
from ui_components import render_kpi_card, render_section_header

def render_dashboard():
    # Load Data (using the fast cached functions)
    df, completeness_pct = load_data()
    if df.empty:
        st.warning("No data available.")
        return
        
    valid_price_df = get_valid_price_data(df)
    
    # --- 1. HOME LANDING HERO ---
    st.html("""
        <div style="margin-top: 2rem; margin-bottom: 3rem;">
            <h1 style="font-family: 'Playfair Display', serif; font-size: 3rem; margin-bottom: 0.5rem; color: #E6C27A;">WGACA<br>Luxury Watch Buying Intelligence</h1>
            <p style="font-family: 'Inter', sans-serif; font-size: 1.1rem; color: #999999; max-width: 600px; line-height: 1.6;">
                Market intelligence and buying decision support for luxury watch acquisition.
            </p>
        </div>
    """)
    
    # --- 2. VISUAL NAVIGATION CARDS ---
    st.html('<div class="eyebrow">QUICK ACCESS</div>')
    
    col_nav1, col_nav2, col_nav3 = st.columns(3)
    
    with col_nav1:
        st.html("""
            <div class="landing-nav-card invisible-btn">
                <div class="nav-card-number">01</div>
                <div class="nav-card-title">Market Intelligence</div>
                <div class="nav-card-desc">Explore market-wide pricing, brands, conditions and data quality.</div>
                <div class="nav-card-cta">Scroll Down ↓</div>
            </div>
        """)
        # We don't need a button for this, it just tells them to scroll down.
        
    with col_nav2:
        st.html("""
            <div class="landing-nav-card invisible-btn">
                <div class="nav-card-number">02</div>
                <div class="nav-card-title">Watch Explorer</div>
                <div class="nav-card-desc">Search, filter, and identify comparables in the watch catalogue.</div>
                <div class="nav-card-cta">Launch Explorer →</div>
            </div>
        """)
        if st.button("Go Explorer", key="nav_explorer", use_container_width=True):
            st.session_state.current_page = 'explorer'
            st.rerun()
            
    with col_nav3:
        st.html("""
            <div class="landing-nav-card invisible-btn">
                <div class="nav-card-number">03</div>
                <div class="nav-card-title">Buying Analysis</div>
                <div class="nav-card-desc">Evaluate a specific watch, comparable listings and a vendor offer.</div>
                <div class="nav-card-cta">Start Analysis →</div>
            </div>
        """)
        if st.button("Go Analysis", key="nav_analysis", use_container_width=True):
            st.session_state.current_page = 'analysis'
            st.rerun()
            
    st.html("<br><br><br>")
    st.divider()
    
    # --- 3. MARKET OVERVIEW KPI ROW ---
    render_section_header("MARKET OVERVIEW", "Current Market Status")
    
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        render_kpi_card("Total Listings", f"{len(df):,}")
    with kpi2:
        median_price = valid_price_df['price_num'].median()
        render_kpi_card("Median Market Price", f"${median_price:,.0f}")
    with kpi3:
        render_kpi_card("Active Brands", f"{df['brand'].nunique():,}")
    with kpi4:
        render_kpi_card("Data Completeness", f"{completeness_pct:.1f}%")
        
    st.html("<br>")
    
    # --- 4. CHARTS ---
    col_chart1, col_chart2 = st.columns([2, 1])
    
    with col_chart1:
        st.html('<div class="eyebrow" style="margin-bottom: 1rem;">PRICE LANDSCAPE (TOP 95%)</div>')
        q_95 = valid_price_df['price_num'].quantile(0.95)
        dist_df = valid_price_df[valid_price_df['price_num'] <= q_95]
        
        # We explicitly configure the plotly chart to be minimal
        fig_dist = px.histogram(dist_df, x='price_num', nbins=40,
                                color_discrete_sequence=['#C5A059'])
        fig_dist.update_layout(
            plot_bgcolor='rgba(0,0,0,0)', 
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=0, r=0, t=0, b=0),
            xaxis=dict(title="", showgrid=True, gridcolor='#333333', zeroline=False, tickfont=dict(color='#999999')),
            yaxis=dict(title="", showgrid=True, gridcolor='#333333', zeroline=False, tickfont=dict(color='#999999'))
        )
        st.plotly_chart(fig_dist, use_container_width=True, config={'displayModeBar': False})
        
    with col_chart2:
        st.html('<div class="eyebrow" style="margin-bottom: 1rem;">TOP BRANDS BY VOLUME</div>')
        top_brands = df['brand'].value_counts().nlargest(8).reset_index()
        top_brands.columns = ['Brand', 'Count']
        
        # HTML Table for a cleaner look than st.dataframe
        html_table = "<table style='width: 100%; border-collapse: collapse;'>"
        for _, row in top_brands.iterrows():
            html_table += f"""<tr style='border-bottom: 1px solid #333333;'>
<td style='padding: 0.75rem 0; font-family: Inter, sans-serif; font-size: 0.9rem; color: #CCCCCC;'>{row['Brand']}</td>
<td style='padding: 0.75rem 0; text-align: right; font-family: Inter, sans-serif; font-weight: 600; font-size: 0.9rem; color: #E6C27A;'>{row['Count']:,}</td>
</tr>"""
        html_table += "</table>"
        st.html(html_table)
        
    st.html("<br><br>")
    
    # --- 5. DATA QUALITY ---
    render_section_header("SYSTEM HEALTH", "Data Quality Overview", "Percentage of missing values across key fields.")
    
    report_df = get_completeness_report(df)
    
    # Clean visual completeness bars
    for _, row in report_df.iterrows():
        pct = 100 - row['Missing Percentage']
        color = "#C5A059" if pct > 90 else ("#888888" if pct > 70 else "#555555")
        
        st.html(f"""<div style="margin-bottom: 1rem;">
<div style="display: flex; justify-content: space-between; margin-bottom: 0.25rem;">
<span style="font-size: 0.85rem; font-weight: 500; text-transform: uppercase; color: #CCCCCC;">{row['Field']}</span>
<span style="font-size: 0.85rem; color: #999999;">{pct:.1f}% Complete</span>
</div>
<div style="width: 100%; background-color: #333333; height: 4px;">
<div style="width: {pct}%; background-color: {color}; height: 100%;"></div>
</div>
</div>""")
