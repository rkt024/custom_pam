import streamlit as st
import pandas as pd
from services.db_service import get_all_offices, get_emails_for_office, add_office, add_office_email, log_email, get_email_logs
from services.email_service import send_email

def email_page():
    st.title("📧 Email Management")
    
    tab1, tab2 = st.tabs(["Send Document / Email", "Email Logs Dashboard"])
    
    with tab1:
        st.markdown("### Send Document / Email")
        
        offices = get_all_offices()
        options = ["-- Select Office --"] + offices + ["+ Add New Office"]
        
        def on_office_change():
            st.session_state.email_receivers = ""
            
        selected_option = st.selectbox(
            "Select Office", 
            options, 
            key="email_office_select",
            on_change=on_office_change
        )
        
        office_name = ""
        known_emails = []
        
        if selected_option == "+ Add New Office":
            office_name = st.text_input("New Office Name", key="email_new_office")
        elif selected_option != "-- Select Office --":
            office_name = selected_option
            known_emails = get_emails_for_office(office_name)
        
        with st.container(border=True):
            if known_emails:
                multi_key = f"multi_emails_{office_name.replace(' ', '_')}"
                
                def update_receivers():
                    selected = st.session_state[multi_key]
                    st.session_state.email_receivers = ", ".join(selected)

                st.multiselect(
                    "Select from known emails for this office", 
                    options=known_emails,
                    key=multi_key,
                    on_change=update_receivers
                )
                
            if "email_receivers" not in st.session_state:
                st.session_state.email_receivers = ""
                
            receivers = st.text_input(
                "Receiver Email(s) (comma separated)", 
                key="email_receivers"
            )
            cc = st.text_input("CC (Optional, comma separated)", key="email_cc")
            subject = st.text_input("Subject", key="email_subject")
            body = st.text_area("Body (Optional)", key="email_body")
            attachments = st.file_uploader("Attachments", accept_multiple_files=True, key="email_attachments")
            
            if st.button("Send Email", type="primary", use_container_width=True):
                if not office_name:
                    st.warning("Please select or enter an office name.")
                elif not receivers:
                    st.warning("Please enter at least one receiver email.")
                elif not subject:
                    st.warning("Please enter a subject.")
                else:
                    with st.spinner("Sending email..."):
                        success, msg = send_email(receivers, cc, subject, body, attachments)
                        if success:
                            st.success("Email sent successfully!")
                            
                            # DB Operations
                            add_office(office_name)
                            
                            # Parse receivers and add them to office_emails
                            r_list = [e.strip() for e in receivers.split(",") if e.strip()]
                            for r in r_list:
                                add_office_email(office_name, r)
                                
                            # Log email (without attachments)
                            log_email(office_name, receivers, cc, subject, body)
                        else:
                            st.error(f"Failed to send email: {msg}")

    with tab2:
        st.markdown("### 📊 Email Logs Dashboard")
        
        logs = get_email_logs()
        if not logs:
            st.info("No email logs found.")
        else:
            df = pd.DataFrame(logs, columns=["ID", "Office Name", "Receivers", "CC", "Subject", "Body", "Timestamp"])
            
            # Metrics row
            m1, m2, m3 = st.columns(3)
            m1.metric("Total Sent", len(df))
            m2.metric("Unique Offices", df["Office Name"].nunique())
            m3.metric("Latest Sync", df["Timestamp"].iloc[0] if not df.empty else "N/A")
            
            st.divider()
            
            # Visualization
            if not df.empty:
                st.markdown("#### 📈 Emails by Office")
                chart_data = df["Office Name"].value_counts().reset_index()
                chart_data.columns = ["Office Name", "Count"]
                st.bar_chart(chart_data.set_index("Office Name"))
            
            st.divider()
            st.markdown("#### 📋 Detailed History")
            st.dataframe(df, use_container_width=True, hide_index=True)
