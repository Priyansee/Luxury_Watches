import pandas as pd
import numpy as np

def get_comparable_listings(df, brand, model, reference, min_comparables=10):
    """
    Find comparable listings based on hierarchy:
    1. Same brand + same model + same reference
    2. Same brand + same model
    
    Level 3 matches (simplistic substring similarity) have been removed 
    to prevent inaccurate pricing recommendations on unrelated models.
    
    Returns:
        DataFrame of comparables
        String explaining the match level
    """
    valid_df = df.dropna(subset=['price_num']).copy()
    
    brand_lower = str(brand).strip().lower() if brand else ""
    model_lower = str(model).strip().lower() if model else ""
    reference_lower = str(reference).strip().lower() if reference else ""
    
    # Pre-calculated in data pipeline but ensuring safety
    if 'brand_lower' not in valid_df.columns:
        valid_df['brand_lower'] = valid_df['brand'].astype(str).str.strip().str.lower()
    if 'model_lower' not in valid_df.columns:
        valid_df['model_lower'] = valid_df['model'].astype(str).str.strip().str.lower()
    if 'ref_lower' not in valid_df.columns:
        valid_df['ref_lower'] = valid_df['ref'].astype(str).str.strip().str.lower()
    
    # Level 1: Brand + Model + Reference
    if brand_lower and model_lower and reference_lower:
        l1_match = valid_df[
            (valid_df['brand_lower'] == brand_lower) & 
            (valid_df['model_lower'] == model_lower) & 
            (valid_df['ref_lower'] == reference_lower)
        ]
        if len(l1_match) >= min_comparables:
            return l1_match, "Level 1: Exact Brand, Model, and Reference"
            
    # Level 2: Brand + Model
    if brand_lower and model_lower:
        l2_match = valid_df[
            (valid_df['brand_lower'] == brand_lower) & 
            (valid_df['model_lower'] == model_lower)
        ]
        if len(l2_match) >= min_comparables:
            return l2_match, "Level 2: Exact Brand and Model"
                
    # If we get here, insufficient data
    return pd.DataFrame(), "Insufficient comparable market data"

def calculate_buying_decision(market_price, vendor_offer, target_margin=0.25):
    """
    Calculates the Ideal Buy Price, margin, and recommendation.
    Handles invalid vendor_offer gracefully.
    """
    if pd.isna(market_price) or market_price <= 0:
        return None
        
    # Validate vendor offer
    if vendor_offer is None or vendor_offer == "" or pd.isna(vendor_offer):
        return None
        
    try:
        vendor_offer_float = float(vendor_offer)
        if vendor_offer_float <= 0:
            return None
    except ValueError:
        return None
        
    ideal_buy_price = market_price * (1 - target_margin)
    
    # Gross Spread Calculation
    margin_amount = market_price - vendor_offer_float
    margin_pct = (margin_amount / market_price) * 100 if market_price > 0 else 0
    
    # Recommendation Logic
    if vendor_offer_float <= ideal_buy_price:
        recommendation = "BUY"
        reason = "Vendor offer provides a strong commercial opportunity and meets/exceeds the target margin."
    elif vendor_offer_float > ideal_buy_price and vendor_offer_float <= market_price:
        recommendation = "REVIEW"
        reason = "Vendor offer is above the calculated ideal buying price but below market value. Consider negotiating toward the Ideal Buy Price."
    else:
        recommendation = "AVOID"
        reason = "Vendor offer is significantly above the calculated acceptable buying range (above market price)."
        
    return {
        "ideal_buy_price": ideal_buy_price,
        "estimated_gross_spread_pct": margin_pct,
        "estimated_gross_spread_amount": margin_amount,
        "recommendation": recommendation,
        "reason": reason
    }
