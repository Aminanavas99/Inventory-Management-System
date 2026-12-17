


import streamlit as st

from modules.supplier_management import (
    add_supplier,
    get_all_suppliers,
    update_supplier,
    delete_supplier
)


def add_supplier_page():

    st.subheader("➕ Add New Supplier")

    with st.form("add_supplier_form"):

        supplier_name = st.text_input("Supplier / Company Name")

        contact_person = st.text_input("Contact Person")

        phone = st.text_input("Phone Number")

        email = st.text_input("Email Address")

        address = st.text_area("Address")

        submit = st.form_submit_button("Save Supplier")

        if submit:

            if supplier_name.strip() == "":
                st.error("Please enter supplier name!")

            elif phone.strip() == "":
                st.error("Please enter phone number!")

            else:
                success, message = add_supplier(
                    supplier_name.strip(),
                    contact_person.strip(),
                    phone.strip(),
                    email.strip(),
                    address.strip()
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)



def view_suppliers_page():

    st.subheader("📋 Supplier List")

    suppliers = get_all_suppliers()

    if suppliers:

        st.dataframe(
            suppliers,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No suppliers found. Please add a supplier.")



def update_supplier_page():

    st.subheader("✏️ Update Supplier")

    suppliers = get_all_suppliers()

    if not suppliers:
        st.info("No suppliers available to update.")
        return

    supplier_options = {
        f"{s['supplier_name']} (ID: {s['supplier_id']})": s
        for s in suppliers
    }

    selected_supplier = st.selectbox(
        "Select Supplier",
        list(supplier_options.keys())
    )

    supplier = supplier_options[selected_supplier]

    with st.form("update_supplier_form"):

        supplier_name = st.text_input(
            "Supplier / Company Name",
            value=supplier['supplier_name']
        )

        contact_person = st.text_input(
            "Contact Person",
            value=supplier['contact_person'] or ""
        )

        phone = st.text_input(
            "Phone Number",
            value=supplier['phone'] or ""
        )

        email = st.text_input(
            "Email Address",
            value=supplier['email'] or ""
        )

        address = st.text_area(
            "Address",
            value=supplier['address'] or ""
        )

        submit = st.form_submit_button("Update Supplier")

        if submit:

            if supplier_name.strip() == "":
                st.error("Supplier name cannot be empty!")

            elif phone.strip() == "":
                st.error("Phone number cannot be empty!")

            else:
                success, message = update_supplier(
                    supplier['supplier_id'],
                    supplier_name.strip(),
                    contact_person.strip(),
                    phone.strip(),
                    email.strip(),
                    address.strip()
                )

                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)


# def delete_supplier_page():
#
#     st.subheader("🗑️ Delete Supplier")
#
#     suppliers = get_all_suppliers()
#
#     if not suppliers:
#         st.info("No suppliers available to delete.")
#         return
#
#     supplier_options = {
#         f"{s['supplier_name']} (ID: {s['supplier_id']})": s['supplier_id']
#         for s in suppliers
#     }
#
#     selected_supplier = st.selectbox(
#         "Select Supplier to Delete",
#         list(supplier_options.keys())
#     )
#
#     supplier_id = supplier_options[selected_supplier]
#
#     st.warning("Are you sure you want to delete this supplier?")
#
#     if st.button("Delete Supplier", type="primary"):
#
#         success, message = delete_supplier(supplier_id)
#
#         if success:
#             st.success(message)
#             st.rerun()
#         else:
#             st.error(message)



def delete_supplier_page():

    # Admin Permission Check
    if st.session_state.get("user", {}).get("role") != "ADMIN":
        st.error("Access Denied! Only Admin can delete suppliers.")
        return

    st.subheader("🗑️ Delete Supplier")

    suppliers = get_all_suppliers()

    if not suppliers:
        st.info("No suppliers available to delete.")
        return

    supplier_options = {
        f"{s['supplier_name']} (ID: {s['supplier_id']})": s['supplier_id']
        for s in suppliers
    }

    selected_supplier = st.selectbox(
        "Select Supplier to Delete",
        list(supplier_options.keys())
    )

    supplier_id = supplier_options[selected_supplier]

    st.warning("Are you sure you want to delete this supplier?")

    if st.button("Delete Supplier", type="primary"):

        success, message = delete_supplier(supplier_id)

        if success:
            st.success(message)
            st.rerun()
        else:
            st.error(message)

