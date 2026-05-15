import streamlit as st
from config import PAGES

def sidebar():
    st.sidebar.title("🏛️ DOLMA Portal")
    st.sidebar.caption(f"👤 {st.session_state.get('username', '')}")
    st.sidebar.divider()
    
    selected = st.sidebar.radio("📂 Workspaces", PAGES, key="nav_radio", index=PAGES.index(st.session_state["selected_page"]))
    st.session_state["selected_page"] = selected
    
    # Reset state on page switch
    if selected != st.session_state.get("_last_page_rendered"):
        st.session_state["_last_page_rendered"] = selected
        st.session_state["table_data"] = None
        st.session_state["page_num"] = 1
        st.session_state["expanded_row"] = None
        
    st.sidebar.divider()
    if st.sidebar.button("🧹 Clear Cache", key="btn_cache"): st.cache_data.clear(); st.sidebar.success("Cache cleared")
    if st.sidebar.button("🚪 Logout", key="btn_logout"): st.session_state.clear(); st.rerun()
