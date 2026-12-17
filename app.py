import logging

import mysql.connector
import pandas as pd
import streamlit as st

from crud import (
    add_passenger,
    delete_passenger,
    get_passenger_by_id,
    get_passengers,
    search_passengers,
    update_passenger,
)

logger = logging.getLogger(__name__)

COLUMNS = ["Passenger ID", "First Name", "Last Name", "Gender", "Age", "Nationality"]
GENDER_OPTIONS = ["Male", "Female", "Other"]

st.set_page_config(page_title="J-Airline Information Portal", layout="wide")
st.title("J-Airline Information Portal")

tab_read, tab_create, tab_update, tab_delete = st.tabs(
    ["Search & View", "Add Passenger", "Update Passenger", "Delete Passenger"]
)

with tab_read:
    st.subheader("Search or Browse Passengers")
    with st.form("search_passenger_form"):
        search_query = st.text_input("Search by Passenger ID, First Name, or Last Name")
        search_submitted = st.form_submit_button("Search")

    if search_submitted:
        try:
            rows = search_passengers(search_query)
        except ValueError as error:
            st.error(str(error))
        except mysql.connector.Error:
            logger.exception("Searching passengers failed")
            st.error("Could not search passengers. Please try again.")
        else:
            if rows:
                st.dataframe(pd.DataFrame(rows, columns=COLUMNS), hide_index=True)
            else:
                st.info("No matching passengers found.")
    else:
        try:
            sample_rows = get_passengers(limit=20)
            st.caption("Showing sample of 20 passengers:")
            st.dataframe(pd.DataFrame(sample_rows, columns=COLUMNS), hide_index=True)
        except mysql.connector.Error:
            logger.exception("Loading sample passengers failed")
            st.error("Could not load passenger list from the database.")

with tab_create:
    st.subheader("Register New Passenger")
    with st.form("add_passenger_form"):
        passenger_id = st.text_input("Passenger ID")
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        nationality = st.text_input("Nationality")
        submitted = st.form_submit_button("Add Passenger")

    if submitted:
        try:
            add_passenger(
                passenger_id,
                first_name,
                last_name,
                gender,
                int(age),
                nationality,
            )
        except ValueError as error:
            st.error(str(error))
        except mysql.connector.Error:
            logger.exception("Saving passenger failed")
            st.error("Could not save passenger. Please try again.")
        else:
            st.success("Passenger added successfully!")

with tab_update:
    st.subheader("Retrieve & Edit Passenger Information")

    # Step 1: Retrieve existing passenger record by Passenger ID.
    with st.form("retrieve_passenger_form"):
        lookup_id = st.text_input("Passenger ID to Retrieve")
        retrieve_submitted = st.form_submit_button("Retrieve Info")

    if retrieve_submitted:
        try:
            record = get_passenger_by_id(lookup_id)
        except ValueError as error:
            st.session_state.pop("retrieved_passenger", None)
            st.session_state.pop("editing_passenger", None)
            st.error(str(error))
        except mysql.connector.Error:
            st.session_state.pop("retrieved_passenger", None)
            st.session_state.pop("editing_passenger", None)
            logger.exception("Retrieving passenger failed")
            st.error("Could not retrieve passenger. Please try again.")
        else:
            st.session_state["retrieved_passenger"] = record
            st.session_state["editing_passenger"] = False

    # Step 2: Show retrieved info and an Edit button to unlock specific field changes.
    retrieved = st.session_state.get("retrieved_passenger")
    if retrieved:
        st.caption("Retrieved Passenger Record:")
        st.dataframe(pd.DataFrame([retrieved], columns=COLUMNS), hide_index=True)

        if st.button("Edit", key="start_edit_passenger"):
            st.session_state["editing_passenger"] = True

        if st.session_state.get("editing_passenger"):
            rec_id, rec_first, rec_last, rec_gender, rec_age, rec_nat = retrieved
            gender_index = (
                GENDER_OPTIONS.index(rec_gender) if rec_gender in GENDER_OPTIONS else 0
            )

            with st.form("edit_passenger_details_form"):
                st.text_input("Passenger ID", value=rec_id, disabled=True)
                edit_first = st.text_input("First Name", value=rec_first)
                edit_last = st.text_input("Last Name", value=rec_last)
                edit_gender = st.selectbox(
                    "Gender", GENDER_OPTIONS, index=gender_index
                )
                edit_age = st.number_input(
                    "Age", min_value=0, max_value=120, step=1, value=int(rec_age)
                )
                edit_nationality = st.text_input("Nationality", value=rec_nat)
                save_edit = st.form_submit_button("Save Changes")

            if save_edit:
                try:
                    update_passenger(
                        rec_id,
                        int(edit_age),
                        first_name=edit_first,
                        last_name=edit_last,
                        gender=edit_gender,
                        nationality=edit_nationality,
                    )
                    refreshed_record = get_passenger_by_id(rec_id)
                except ValueError as error:
                    st.error(str(error))
                except mysql.connector.Error:
                    logger.exception("Updating passenger failed")
                    st.error("Could not update passenger. Please try again.")
                else:
                    st.session_state["retrieved_passenger"] = refreshed_record
                    st.session_state["editing_passenger"] = False
                    st.success("Passenger details updated successfully!")

with tab_delete:
    st.subheader("Delete Passenger Record")
    st.warning("Deleting a passenger permanently removes the record from the database.")
    with st.form("delete_passenger_form"):
        delete_id = st.text_input("Passenger ID to Delete")
        delete_submitted = st.form_submit_button("Delete Passenger")

    if delete_submitted:
        try:
            delete_passenger(delete_id)
        except ValueError as error:
            st.error(str(error))
        except mysql.connector.Error:
            logger.exception("Deleting passenger failed")
            st.error("Could not delete passenger. Please try again.")
        else:
            st.success("Passenger deleted successfully!")