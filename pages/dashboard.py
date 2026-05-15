import streamlit as st
from services.data_service import do_transfer, do_return

def dashboard_page():
    st.title("🏛️ DOLMA Dashboard")

    # Compact centered quick response section
    left, center, right = st.columns([1.5, 2, 1.5])

    with center:
        st.markdown("### ⚡ Quick Response")
        with st.container(border=True):
            t_id = st.text_input(
                "Reference No.",
                max_chars=7,
                placeholder="Enter 7-digit Reference No.",
                key="dash_ref"
            )

            t_type = st.selectbox(
                "Type",
                ["Rokka", "Fukuwa", "Others"],
                key="dash_type"
            )

            remarks = st.text_area(
                "Remarks",
                value="भू सेवाबाट माग भए बमोजिम फिर्ता ।",
                height=70,
                key="dash_remarks"
            )

            is_valid = t_id.isdigit() and len(t_id) == 7

            if t_id and not is_valid:
                st.warning("⚠️ Enter exactly 7 digits")

            col1, col2 = st.columns(2)

            # TRANSFER
            if col1.button(
                "🔄 Transfer",
                use_container_width=True,
                type="primary"
            ):
                if not is_valid:
                    st.warning("Enter valid 7-digit ID")
                else:
                    do_transfer(t_id, t_type)
                    st.rerun()

            # RETURN
            if col2.button(
                "↩️ Return",
                use_container_width=True
            ):
                if not is_valid:
                    st.warning("Enter valid 7-digit ID")
                elif not remarks.strip():
                    st.warning("Remarks cannot be empty")
                else:
                    do_return(t_id, remarks)
                    st.rerun()



