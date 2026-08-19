import streamlit as st

# We must set page config as the very first Streamlit command
st.set_page_config(
    page_title="WGACA Watch Intelligence",
    page_icon="⌚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from ui_components import inject_global_css, render_top_navigation
from dashboard import render_dashboard
from explorer import render_explorer
from analysis import render_analysis

def main():
    inject_global_css()
    render_top_navigation()
    
    if st.session_state.current_page == 'home':
        render_dashboard()
    elif st.session_state.current_page == 'explorer':
        render_explorer()
    elif st.session_state.current_page == 'analysis':
        render_analysis()
    else:
        render_dashboard()

if __name__ == "__main__":
    main()
