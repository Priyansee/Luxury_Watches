import streamlit as st
import pandas as pd
from data_pipeline import load_data, get_unique_brands, get_unique_models, get_unique_references
from logic import get_comparable_listings, calculate_buying_decision
from ui_components import render_decision_card

def render_analysis():
    st.html('<div class="eyebrow" style="margin-bottom: 2rem;">BUYING ANALYSIS</div>')
    
    df, _ = load_data()
    if df.empty:
        st.warning("No data available.")
        return
        
    brands = get_unique_brands(df)
    
    # --- 1. SELECTION & STATE MANAGEMENT ---
    
    # Initialize component state based on selected_watch payload
    if 'analysis_brand' not in st.session_state:
        st.session_state.analysis_brand = ""
    if 'analysis_model' not in st.session_state:
        st.session_state.analysis_model = ""
    if 'analysis_ref' not in st.session_state:
        st.session_state.analysis_ref = ""
        
    # Check if a payload was sent from Explorer
    if 'selected_watch' in st.session_state and st.session_state.selected_watch:
        payload = st.session_state.selected_watch
        
        b = payload.get("brand")
        m = payload.get("model")
        r = payload.get("reference")
        
        if b in brands:
            st.session_state.analysis_brand = b
            models = get_unique_models(df, brand=b)
            if m in models:
                st.session_state.analysis_model = m
                refs = get_unique_references(df, b, m)
                if r in refs:
                    st.session_state.analysis_ref = r
                else:
                    st.session_state.analysis_ref = ""
            else:
                st.session_state.analysis_model = ""
                st.session_state.analysis_ref = ""
        else:
            st.session_state.analysis_brand = ""
            st.session_state.analysis_model = ""
            st.session_state.analysis_ref = ""
            
        # Clear the payload so we don't infinitely overwrite manual changes
        st.session_state.selected_watch = None

    # Callbacks to reset child dropdowns
    def on_brand_change():
        st.session_state.analysis_model = ""
        st.session_state.analysis_ref = ""
        
    def on_model_change():
        st.session_state.analysis_ref = ""

    col_sel1, col_sel2, col_sel3 = st.columns(3)
    
    with col_sel1:
        default_brand_idx = brands.index(st.session_state.analysis_brand) + 1 if st.session_state.analysis_brand in brands else 0
        selected_brand = st.selectbox("Brand", options=[""] + brands, index=default_brand_idx, key="analysis_brand", on_change=on_brand_change)
        
    with col_sel2:
        models = get_unique_models(df, brand=selected_brand) if selected_brand else []
        default_model_idx = models.index(st.session_state.analysis_model) + 1 if st.session_state.analysis_model in models else 0
        selected_model = st.selectbox("Model", options=[""] + models, index=default_model_idx if models else 0, key="analysis_model", on_change=on_model_change)
        
    with col_sel3:
        refs = get_unique_references(df, selected_brand, selected_model) if selected_brand and selected_model else []
        default_ref_idx = refs.index(st.session_state.analysis_ref) + 1 if st.session_state.analysis_ref in refs else 0
        selected_ref = st.selectbox("Reference (Optional)", options=[""] + refs, index=default_ref_idx if refs else 0, key="analysis_ref")

    st.html("<hr style='border: 0; height: 1px; background: #333333; margin: 2rem 0;'>")
    
    if not (selected_brand and selected_model):
        st.info("Select a Brand and Model to begin analysis.")
        return
        
    # --- 2. LAYOUT: LEFT (WATCH) | RIGHT (MARKET) ---
    col_left, col_right = st.columns([1, 1.5], gap="large")
    
    # Internal None instead of "N/A" for missing references
    active_ref = selected_ref if selected_ref and selected_ref != "N/A" else None
    
    comp_df, match_level = get_comparable_listings(df, selected_brand, selected_model, active_ref, min_comparables=10)
    
    with col_left:
        st.html('<div class="eyebrow">SELECTED WATCH</div>')
        st.html(f'<div class="editorial-heading" style="font-size: 2rem;">{selected_brand}</div>')
        st.html(f'<div class="subtitle" style="font-size: 1.2rem; color: #CCCCCC !important;">{selected_model}</div>')
        
        st.html('<div style="margin-top: 1rem; border-top: 1px solid #333333; padding-top: 1rem;">')
        st.markdown(f"**Reference:** {active_ref if active_ref else 'Any'}")
        st.markdown(f"**Match Type:** {match_level}")
        st.markdown(f"**Comparables Found:** {len(comp_df)}")
        st.html('</div>')

    with col_right:
        if comp_df.empty:
            st.error("Insufficient comparable market data. We cannot confidently price this watch without hallucinating comparables.")
            return
            
        market_median = float(comp_df['price_num'].median())
        market_min = float(comp_df['price_num'].min())
        market_max = float(comp_df['price_num'].max())
        market_avg = float(comp_df['price_num'].mean())
        market_count = len(comp_df)
        
        st.html('<div class="eyebrow">MARKET BENCHMARK</div>')
        st.html(f'<div style="font-family: \'Playfair Display\', serif; font-size: 4rem; line-height: 1; color: #E6C27A;">${market_median:,.0f}</div>')
        st.html('<div class="watch-meta" style="margin-bottom: 2rem;">Median Comparable Price</div>')
        
        # Market breakdown grid
        st.html(f"""
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem; margin-bottom: 2rem;">
            <div><span class="watch-meta">Price Range:</span><br><span style="font-weight: 500;">${market_min:,.0f} - ${market_max:,.0f}</span></div>
            <div><span class="watch-meta">Average Price:</span><br><span style="font-weight: 500;">${market_avg:,.0f}</span></div>
            <div><span class="watch-meta">Data Points:</span><br><span style="font-weight: 500;">{market_count:,}</span></div>
        </div>
        """)
        
        st.html('<div class="eyebrow">BUYING PARAMETERS</div>')
        
        c_in1, c_in2 = st.columns(2)
        with c_in1:
            vendor_offer = st.number_input("Vendor Offer Price ($)", min_value=0.0, value=0.0, step=100.0)
        with c_in2:
            target_margin = st.number_input("Target Gross Margin (Assumption %)", min_value=0.0, max_value=100.0, value=25.0, step=1.0) / 100.0
            
        decision = calculate_buying_decision(market_median, vendor_offer, target_margin)
        
        if decision:
            render_decision_card(
                recommendation=decision['recommendation'],
                reason=decision['reason'],
                target_buy_price=decision['ideal_buy_price'],
                margin_amount=decision['estimated_gross_spread_amount'],
                margin_pct=decision['estimated_gross_spread_pct'],
                vendor_offer=vendor_offer
            )
            
    st.html("<br><br><br>")
