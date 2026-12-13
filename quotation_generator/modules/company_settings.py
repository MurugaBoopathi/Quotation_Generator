"""Company settings management with multiple company support."""
import uuid
from pathlib import Path

import streamlit as st

from config import ASSETS_DIR
from modules.database import (
    delete_company,
    get_company_settings,
    get_default_company,
    list_all_companies,
    save_company_settings,
    set_default_company,
)


def _save_logo(uploaded_file, company_id: str) -> str:
    """Save an uploaded logo image under assets/ and return its path."""
    suffix = Path(uploaded_file.name).suffix or ".png"
    dest = ASSETS_DIR / f"company_logo_{company_id}{suffix}"
    with open(dest, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return str(dest)


def _get_company_display_name(company_id: str, company_name: str) -> str:
    """Format company name for display in dropdowns."""
    company = get_company_settings(company_id)
    if company and company.get("is_default"):
        return f"✓ {company_name} (Default)"
    return company_name


def render_company_settings_page():
    """Main company settings page with ability to manage multiple companies."""
    st.title("Company Settings")
    st.caption("Manage multiple company profiles for quotation generation.")

    tab_list, tab_add, tab_manage = st.tabs(["All Companies", "Add New Company", "Manage Companies"])

    with tab_list:
        st.subheader("Saved Companies")
        companies = list_all_companies()
        
        if not companies:
            st.info("No companies configured yet. Add your first company using the 'Add New Company' tab.")
        else:
            for company in companies:
                col1, col2 = st.columns([3, 1])
                with col1:
                    default_badge = "🌟 Default" if company.get("is_default") else ""
                    st.write(f"**{company['company_name']}** {default_badge}")
                    st.caption(f"GSTIN: {company['gstin']}")
                    if company.get("logo_path") and Path(company["logo_path"]).exists():
                        st.image(company["logo_path"], width=100)
                with col2:
                    st.write("")  # Spacer
                    if st.button("Select", key=f"select_{company['id']}", use_container_width=True):
                        set_default_company(company['id'])
                        st.success(f"Set {company['company_name']} as default.")
                        st.rerun()
                st.divider()

    with tab_add:
        st.subheader("Add New Company")
        
        # Initialize session state for form submission tracking
        if "company_add_success" not in st.session_state:
            st.session_state.company_add_success = False
        if "added_company_name" not in st.session_state:
            st.session_state.added_company_name = ""
        
        with st.form("add_company_form"):
            company_name = st.text_input("Company Name", placeholder="e.g., Aayam Sustainable Energy")
            address = st.text_area("Company Address", height=100)
            
            col1, col2 = st.columns(2)
            with col1:
                cin = st.text_input("CIN (optional)")
                gstin = st.text_input("GSTIN", placeholder="e.g., 33ABDCA8409J1ZO")
                pan = st.text_input("PAN (optional)")
            with col2:
                email = st.text_input("Email")
                state_name = st.text_input("State", placeholder="e.g., Tamil Nadu")
                state_code = st.text_input("State Code", placeholder="e.g., 33")

            quotation_prefix = st.text_input("Quotation Prefix", value="Q", placeholder="e.g., ASE-Q")
            authorised_signatory = st.text_input(
                "Authorised Signatory",
                value="Authorised Signatory",
            )
            
            logo_file = st.file_uploader("Company Logo (optional)", type=["png", "jpg", "jpeg"])
            set_as_default = st.checkbox("Set as default company")

            submitted = st.form_submit_button("Add Company", type="primary")

            if submitted:
                # Validation
                if not company_name.strip():
                    st.error("❌ Company Name is required.")
                elif not gstin.strip():
                    st.error("❌ GSTIN is required.")
                else:
                    try:
                        company_id = str(uuid.uuid4())
                        logo_path = ""
                        
                        if logo_file is not None:
                            logo_path = _save_logo(logo_file, company_id)

                        settings = {
                            "company_name": company_name.strip(),
                            "address": address.strip(),
                            "cin": cin.strip(),
                            "gstin": gstin.strip(),
                            "pan": pan.strip(),
                            "email": email.strip(),
                            "state_name": state_name.strip(),
                            "state_code": state_code.strip(),
                            "authorised_signatory": authorised_signatory.strip(),
                            "logo_path": logo_path,
                            "is_default": set_as_default or len(list_all_companies()) == 0,
                            "quotation_prefix": quotation_prefix.strip(),
                        }

                        save_company_settings(company_id, settings)
                        st.session_state.company_add_success = True
                        st.session_state.added_company_name = company_name.strip()
                        st.rerun()
                        
                    except ValueError as e:
                        st.error(f"❌ Error: {str(e)}")
                    except Exception as e:
                        st.error(f"❌ Unexpected error: {str(e)}")
        
        # Show success message after form submission
        if st.session_state.company_add_success:
            st.success(f"✅ Company '{st.session_state.added_company_name}' added successfully!")
            st.balloons()
            st.info("📝 You can now select this company when creating quotations!")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("View in All Companies", type="primary", use_container_width=True):
                    st.session_state.company_add_success = False
                    st.session_state.added_company_name = ""
                    st.switch_tab("All Companies")
            with col2:
                if st.button("Add Another Company", use_container_width=True):
                    st.session_state.company_add_success = False
                    st.session_state.added_company_name = ""
                    st.rerun()

    with tab_manage:
        st.subheader("Manage Companies")
        companies = list_all_companies()
        
        if not companies:
            st.info("No companies to manage.")
        else:
            for company in companies:
                with st.expander(f"📝 {company['company_name']}", expanded=st.session_state.get("edit_company_id") == company["id"]):
                    with st.form(f"edit_company_form_{company['id']}"):
                        company_name = st.text_input(
                            "Company Name",
                            value=company.get("company_name", ""),
                        )
                        address = st.text_area(
                            "Company Address",
                            value=company.get("address", ""),
                            height=100,
                        )
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            cin = st.text_input("CIN", value=company.get("cin", ""))
                            gstin = st.text_input("GSTIN", value=company.get("gstin", ""))
                            pan = st.text_input("PAN", value=company.get("pan", ""))
                        with col2:
                            email = st.text_input("Email", value=company.get("email", ""))
                            state_name = st.text_input("State", value=company.get("state_name", ""))
                            state_code = st.text_input("State Code", value=company.get("state_code", ""))

                        quotation_prefix = st.text_input(
                            "Quotation Prefix",
                            value=company.get("quotation_prefix", "Q"),
                        )
                        authorised_signatory = st.text_input(
                            "Authorised Signatory",
                            value=company.get("authorised_signatory", "Authorised Signatory"),
                        )

                        if company.get("logo_path") and Path(company["logo_path"]).exists():
                            st.image(company["logo_path"], width=120, caption="Current logo")
                        
                        logo_file = st.file_uploader(
                            "Update Logo (optional)",
                            type=["png", "jpg", "jpeg"],
                            key=f"logo_{company['id']}",
                        )

                        col1, col2, col3 = st.columns(3)
                        with col1:
                            submitted = st.form_submit_button("Save Changes", type="primary")
                        with col2:
                            if st.form_submit_button("Delete Company", type="secondary"):
                                try:
                                    delete_company(company["id"])
                                    st.success(f"✅ Company '{company['company_name']}' deleted successfully.")
                                    st.session_state.pop("edit_company_id", None)
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"❌ Error deleting company: {str(e)}")

                        if submitted:
                            if not company_name.strip():
                                st.error("❌ Company Name is required.")
                            elif not gstin.strip():
                                st.error("❌ GSTIN is required.")
                            else:
                                try:
                                    logo_path = company.get("logo_path", "")
                                    if logo_file is not None:
                                        logo_path = _save_logo(logo_file, company["id"])

                                    updated_settings = {
                                        "company_name": company_name.strip(),
                                        "address": address.strip(),
                                        "cin": cin.strip(),
                                        "gstin": gstin.strip(),
                                        "pan": pan.strip(),
                                        "email": email.strip(),
                                        "state_name": state_name.strip(),
                                        "state_code": state_code.strip(),
                                        "authorised_signatory": authorised_signatory.strip(),
                                        "logo_path": logo_path,
                                        "is_default": company.get("is_default", False),
                                        "quotation_prefix": quotation_prefix.strip(),
                                    }

                                    save_company_settings(company["id"], updated_settings)
                                    st.success(f"✅ Company '{company_name}' updated successfully!")
                                    st.session_state.pop("edit_company_id", None)
                                    st.rerun()
                                except ValueError as e:
                                    st.error(f"❌ Error: {str(e)}")
                                except Exception as e:
                                    st.error(f"❌ Unexpected error: {str(e)}")

