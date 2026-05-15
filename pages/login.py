import streamlit as st
from utils.api import login_api

def login_page():
    # Simple UI Styling
    st.markdown("""
        <style>
        /* Keep sidebar hidden during login */
        [data-testid="stSidebar"] { display: none !important; }
        [data-testid="collapsedControl"] { display: none !important; }
        header { visibility: hidden; }
        
        .login-box {
            padding: 2rem;
            border-radius: 10px;
            border: 1px solid #ddd;
            margin-top: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)

    _, col, _ = st.columns([1, 1.5, 1])
    
    with col:
        st.write("## 🔐 DOLMA Login")
        st.info("Department of Land Management and Archive")
        
        with st.container(border=True):
            with st.form("login_form"):
                username = st.text_input("Username", key="login_user")
                password = st.text_input("Password", type="password", key="login_pass")
                
                submitted = st.form_submit_button("Sign In", use_container_width=True, type="primary")
                if submitted:
                    if not username or not password:
                        st.warning("Please enter credentials")
                    else:
                        if login_api(username, password):
                            st.success("Login successful")
                            st.rerun()
