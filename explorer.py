import streamlit as st
import pandas as pd
from data_pipeline import load_data, get_unique_brands, get_unique_models, get_unique_conditions
from ui_components import render_section_header

def render_explorer():
    render_section_header("WATCH EXPLORER", "Browse Catalogue", "Identify market comparables and discover pricing trends.")
    
    # Load Data
    df, _ = load_data()
    if df.empty:
        st.warning("No data available.")
        return
        
    # --- FILTERS ---
    # Minimal horizontal filters
    fcol1, fcol2, fcol3, fcol4 = st.columns(4)
    
    with fcol1:
        brands = get_unique_brands(df)
        selected_brand = st.selectbox("Brand", options=["All"] + brands)
        
    with fcol2:
        models = get_unique_models(df, brand=None if selected_brand == "All" else selected_brand)
        selected_model = st.selectbox("Model", options=["All"] + models)
        
    with fcol3:
        conditions = get_unique_conditions(df)
        selected_cond = st.selectbox("Condition", options=["All"] + conditions)
        
    with fcol4:
        search_ref = st.text_input("Reference Search")
        
    # Apply filters efficiently
    filtered_df = df
    
    if selected_brand != "All":
        filtered_df = filtered_df[filtered_df['brand'] == selected_brand]
    if selected_model != "All":
        filtered_df = filtered_df[filtered_df['model'] == selected_model]
    if selected_cond != "All":
        filtered_df = filtered_df[filtered_df['condition_clean'] == selected_cond]
    if search_ref:
        # Use pre-computed lowercase reference column for fast case-insensitive search
        search_term = search_ref.strip().lower()
        filtered_df = filtered_df[filtered_df['ref_lower'].str.contains(search_term, regex=False, na=False)]
        
    total_results = len(filtered_df)
    
    st.html(f'<div class="eyebrow" style="margin-top: 2rem; margin-bottom: 1rem;">RESULTS ({total_results:,})</div>')
    
    # Limit results for performance and clean UI
    DISPLAY_LIMIT = 50
    display_df = filtered_df.head(DISPLAY_LIMIT)
    
    if total_results == 0:
        st.info("No watches match your criteria.")
        return
        
    if total_results > DISPLAY_LIMIT:
        st.caption(f"Showing top {DISPLAY_LIMIT} results for performance. Please refine your search to see more specific models.")
    
    # Table Header using native columns and vertical alignment
    hcols = st.columns([2, 1, 1, 1, 1], vertical_alignment="bottom")
    with hcols[0]: st.html('<div class="eyebrow">Brand & Model</div>')
    with hcols[1]: st.html('<div class="eyebrow">Reference</div>')
    with hcols[2]: st.html('<div class="eyebrow">Condition</div>')
    with hcols[3]: st.html('<div class="eyebrow">Price</div>')
    with hcols[4]: st.html('<div class="eyebrow" style="text-align:right;">Action</div>')
    st.html("<hr style='border: 0; border-top: 2px solid #C5A059; margin-top:0.25rem; margin-bottom:1rem;'>")
    
    # Render Rows
    for idx, row in display_df.iterrows():
        # Handle internal data safely
        brand_val = row['brand'] if pd.notna(row['brand']) and row['brand'] != "Unknown" else None
        model_val = row['model'] if pd.notna(row['model']) and row['model'] != "Unknown" else None
        ref_val = row['ref'] if pd.notna(row['ref']) and row['ref'] != "Unknown" else None
        
        # Display data
        brand_disp = brand_val if brand_val else "Unknown"
        model_disp = model_val if model_val else ""
        ref_disp = ref_val if ref_val else "N/A"
        cond_disp = str(row['condition_clean']) if pd.notna(row['condition_clean']) else "Unknown"
        price_disp = f"${row['price_num']:,.0f}" if pd.notna(row['price_num']) else "N/A"
        yop_disp = str(row['yop']) if pd.notna(row['yop']) else ""
        
        cols = st.columns([2, 1, 1, 1, 1], vertical_alignment="center")
        
        with cols[0]:
            st.html(f'<div class="watch-title">{brand_disp}</div><div class="watch-meta">{model_disp} {yop_disp}</div>')
        with cols[1]:
            st.html(f'<div class="watch-meta">{ref_disp}</div>')
        with cols[2]:
            st.html(f'<div class="watch-meta">{cond_disp}</div>')
        with cols[3]:
            st.html(f'<div class="watch-price">{price_disp}</div>')
        with cols[4]:
            if st.button("Analyze →", key=f"analyze_{idx}", use_container_width=True):
                # Pass the safe internal values via selected_watch object
                st.session_state.selected_watch = {
                    "brand": brand_val,
                    "model": model_val,
                    "reference": ref_val
                }
                st.session_state.current_page = 'analysis'
                st.rerun()
                
        st.html("<hr style='border: 0; border-top: 1px solid #333333; margin: 0.5rem 0;'>")
        
    st.html("<br><br>")
