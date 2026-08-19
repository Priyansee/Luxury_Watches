import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data(show_spinner=False)
def load_data():
    """
    Loads and cleans the Watches.csv dataset.
    Cached by Streamlit to avoid reloading on every interaction.
    """
    file_path = "archive/Watches.csv"
    try:
        # Load specific columns if possible, but for now load all, and optimize datatypes later if needed
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        st.error(f"Dataset not found at {file_path}. Please ensure it is in the correct location.")
        return pd.DataFrame(), 0

    # Drop irrelevant index columns if they exist
    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])
        
    # Clean price column
    if "price" in df.columns:
        df["price_str"] = df["price"].astype(str)
        df["price_clean"] = df["price_str"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
        df["price_num"] = pd.to_numeric(df["price_clean"], errors="coerce")
    else:
        df["price_num"] = np.nan
        
    # Combine `cond` and `condition` if they both exist to capture condition better
    if "cond" in df.columns and "condition" in df.columns:
        df["condition_clean"] = df["cond"].fillna(df["condition"])
    elif "cond" in df.columns:
        df["condition_clean"] = df["cond"]
    elif "condition" in df.columns:
        df["condition_clean"] = df["condition"]
    else:
        df["condition_clean"] = np.nan

    # Calculate Data Completeness before any further changes
    core_fields = ["brand", "model", "ref", "price_num", "mvmt", "casem", "bracem", "yop", "condition_clean"]
    available_core_fields = [f for f in core_fields if f in df.columns]
    
    total_cells = len(df) * len(available_core_fields)
    valid_cells = df[available_core_fields].notna().sum().sum()
    
    completeness_pct = (valid_cells / total_cells) * 100 if total_cells > 0 else 0

    # Fill NA for strings for safer querying
    df['brand'] = df['brand'].fillna("Unknown")
    df['model'] = df['model'].fillna("Unknown")
    df['ref'] = df['ref'].fillna("Unknown")

    # Lowercase pre-computations for faster comparisons
    df['brand_lower'] = df['brand'].astype(str).str.strip().str.lower()
    df['model_lower'] = df['model'].astype(str).str.strip().str.lower()
    df['ref_lower'] = df['ref'].astype(str).str.strip().str.lower()
    
    return df, completeness_pct

def get_valid_price_data(df):
    """Returns a dataframe containing only rows with valid numerical prices.
    Not cached because df.dropna is fast and caching hashes the entire DF."""
    return df.dropna(subset=['price_num']).copy()

def get_unique_brands(df):
    # Removed cache to prevent expensive dataframe hashing overhead
    brands = sorted(df[df['brand'] != "Unknown"]['brand'].unique().tolist())
    return brands

def get_unique_models(df, brand=None):
    if brand:
        models = sorted(df[(df['brand'] == brand) & (df['model'] != "Unknown")]['model'].unique().tolist())
    else:
        models = sorted(df[df['model'] != "Unknown"]['model'].unique().tolist())
    return models

def get_unique_references(df, brand, model):
    refs = sorted(df[(df['brand'] == brand) & (df['model'] == model) & (df['ref'] != "Unknown")]['ref'].unique().tolist())
    return refs

def get_unique_conditions(df):
    if 'condition_clean' in df.columns:
        conditions = sorted(df['condition_clean'].dropna().astype(str).unique().tolist())
    else:
        conditions = []
    return conditions

def get_completeness_report(df):
    """Generates a breakdown of missing data per column.
    Removed cache as calculating isna().sum() on a few columns is very fast."""
    core_fields = ["brand", "model", "ref", "price_num", "mvmt", "casem", "bracem", "yop", "condition_clean"]
    available_core_fields = [f for f in core_fields if f in df.columns]
    
    # We must treat 'Unknown' as missing since it was filled during load
    missing_data = pd.Series(index=available_core_fields, dtype=int)
    for col in available_core_fields:
        missing_data[col] = df[col].isna().sum() + (df[col] == "Unknown").sum()
        
    total_rows = len(df)
    missing_pct = (missing_data / total_rows) * 100
    
    report_df = pd.DataFrame({
        "Field": missing_data.index,
        "Missing Records": missing_data.values,
        "Missing Percentage": missing_pct.values
    })
    return report_df.sort_values("Missing Percentage", ascending=False)
