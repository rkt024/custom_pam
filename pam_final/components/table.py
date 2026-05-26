import streamlit as st
import math
from config import PROCESS_IDS, ROWS_PER_PAGE
from services.data_service import fetch_registration_data_cached, fetch_detail_cached, do_transfer, do_return, do_verify
from services.tracking_db_service import get_checked_refs, mark_as_checked

def render_table(page_name):
    pid = PROCESS_IDS[page_name]
    is_rokka = (page_name == "Rokka/Fukuwa")
    
    # Lazy Load Data
    if st.session_state["table_data"] is None or st.session_state.get("_last_pid") != pid:
        with st.spinner(f"Loading {page_name}..."):
            df = fetch_registration_data_cached(
                st.session_state["token"],
                st.session_state["user_id"],
                st.session_state["role_id"],
                st.session_state["office_id"],
                pid
            )
            st.session_state["table_data"] = df
            st.session_state["_last_pid"] = pid
            st.session_state["page_num"] = 1
            st.session_state["search_query"] = ""
            st.session_state["expanded_row"] = None
            st.session_state["return_mode_ref"] = None

    df = st.session_state["table_data"]
    if df.empty:
        st.info("No records found.")
        return

    # Search
    search = st.text_input("🔍 Search", value=st.session_state["search_query"], key="search_input")
    if search:
        mask = df.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
        df = df[mask]
    st.session_state["search_query"] = search
    
    total = len(df)
    total_pages = max(1, math.ceil(total / ROWS_PER_PAGE))
    st.session_state["page_num"] = max(1, min(st.session_state["page_num"], total_pages))
    
    # Pagination
    c1, _, _, c2 = st.columns([1, 2, 2, 1])
    if c1.button("⬅ Prev", disabled=st.session_state["page_num"]==1, key="btn_prev"):
        st.session_state["page_num"] -= 1; st.session_state["expanded_row"] = None; st.session_state["return_mode_ref"] = None; st.rerun()
    c2.text(f"Page {st.session_state['page_num']}/{total_pages} ({total} records)")
    if c2.button("Next ➡", disabled=st.session_state["page_num"]==total_pages, key="btn_next"):
        st.session_state["page_num"] += 1; st.session_state["expanded_row"] = None; st.session_state["return_mode_ref"] = None; st.rerun()
        
    st.download_button("📥 Export CSV", df.to_csv(index=False).encode("utf-8-sig"), f"{page_name}.csv", "text/csv", key="btn_csv")
    st.divider()

    # Table Header
    col_defs = st.columns([1.5, 1.5, 1.5, 1.5, 1.5, 0.6, 0.8, 0.8, 0.8]) if is_rokka else st.columns([1.5, 1.5, 1.5, 1.5, 0.6, 0.8, 0.8])
    headers = ["Ref No", "User", "Date", "Process", "Agency", "", "", "", ""] if is_rokka else ["Ref No", "User", "Date", "Process", "", "", ""]
    for i, h in enumerate(headers):
        col_defs[i].markdown(f"**{h}**")
    st.divider()

    # Table Rows
    start = (st.session_state["page_num"] - 1) * ROWS_PER_PAGE
    page_df = df.iloc[start:start+ROWS_PER_PAGE]
    
    checked_refs = get_checked_refs() if is_rokka else set()
    
    for _, row in page_df.iterrows():
        ref = str(row["reference_no"])
        cols = st.columns([1.5, 1.5, 1.5, 1.5, 1.5, 0.6, 0.8, 0.8, 0.8]) if is_rokka else st.columns([1.5, 1.5, 1.5, 1.5, 0.6, 0.8, 0.8])
        
        idx_offset = 5 if is_rokka else 4
        display_ref = f"✅ {ref}" if is_rokka and ref in checked_refs else ref
        cols[0].write(display_ref)
        cols[1].write(row["username"])
        cols[2].write(row["date"])
        cols[3].write(row["process"])
        if is_rokka:
            cols[4].write(row.get("agency", "-") or "-")

        # View Button (Rokka/Fukuwa Only)
        expanded = st.session_state.get("expanded_row") == ref
        if is_rokka:
            if cols[idx_offset].button("👁️ View" if not expanded else "Hide", key=f"view_{ref}", type="primary" if not expanded else "secondary", use_container_width=True):
                if ref not in checked_refs:
                    mark_as_checked(ref, st.session_state.get("username", "Unknown"))
                if expanded: st.session_state["expanded_row"] = None
                else: st.session_state["expanded_row"] = ref
                st.session_state["return_mode_ref"] = None
                st.rerun()

            # Verify Button (Only for Fukuwa process)
            is_fukuwa = "fukuwa" in str(row.get("process", "")).lower()
            if is_fukuwa:
                if cols[idx_offset+1].button("✅ Verify", key=f"verify_{ref}", use_container_width=True):
                    do_verify(ref)
                    st.rerun()

            tr_col_idx = idx_offset + 2
            ret_col_idx = idx_offset + 3
        else:
            tr_col_idx = idx_offset + 1
            ret_col_idx = idx_offset + 2

        # Transfer Button
        if cols[tr_col_idx].button("🔄 Transfer", key=f"tr_{ref}", use_container_width=True):
            do_transfer(ref, row["process"])
            st.rerun()
            
        # Return Button
        return_mode = st.session_state.get("return_mode_ref") == ref
        if cols[ret_col_idx].button("↩️ Return", key=f"ret_{ref}", use_container_width=True):
            if not return_mode:
                st.session_state["return_mode_ref"] = ref
                st.session_state["expanded_row"] = None
                st.rerun()

        # Inline Return Form
        if return_mode:
            with st.container(border=True):
                remarks = st.text_input("Remarks", value="भू सेवाबाट माग भए बमोजिम फिर्ता ।", key=f"remarks_{ref}")
                c_c, c_x = st.columns(2)
                if c_c.button("✅ Confirm Return", key=f"conf_ret_{ref}", type="primary", use_container_width=True):
                    do_return(ref, remarks)
                    st.session_state["return_mode_ref"] = None
                    st.rerun()
                if c_x.button("❌ Cancel", key=f"cancel_ret_{ref}", use_container_width=True):
                    st.session_state["return_mode_ref"] = None
                    st.rerun()
            st.divider()

        # Expanded Detail (Rokka/Fukuwa Only)
        if expanded and is_rokka:
            with st.container(border=True):
                detail = fetch_detail_cached(ref, st.session_state["token"])
                if detail:
                    process = detail.get("PROCESSREGISTRATION", {})
                    prop = detail.get("PROPERTYDETAIL", [])

                    munc = "-"
                    if isinstance(prop, list) and len(prop) > 0: 
                        munc = prop[0].get("MUNCNAME_NP", "-")
                    agency_detail = "-"

                    process_name = process.get("processname", " ").lower()

                    if "rokka" in process_name:
                        rokka_info = detail.get("ROKKAINFORMATION", [])
                        if isinstance(rokka_info, list) and len(rokka_info) > 0:
                            agency_detail = rokka_info[0].get("AGENCYNAME_NP", "-")
                    else:
                        fukuwa = detail.get("data", {}).get("fukuwaDetails", [])
                        if isinstance(fukuwa, list) and len(fukuwa) > 0:
                            agency_detail = fukuwa[0].get("tblrokkaagency", {}).get("agencyname_np", "-")

                    c1, c2, c3, c4 = st.columns(4)

                    c1.markdown(f"**Municipality**  \n<small>{munc}</small>", unsafe_allow_html=True)
                    c2.markdown(f"**Agency**  \n<small>{agency_detail}</small>", unsafe_allow_html=True)
                    c3.markdown(f"**Process**  \n<small>{process.get('processname', '-')}</small>", unsafe_allow_html=True)
                    c4.markdown(f"**Date**  \n<small>{process.get('dateofapplication', '-')}</small>", unsafe_allow_html=True)
                else:
                    st.error("❌ Failed to load detail data")
            st.divider()
