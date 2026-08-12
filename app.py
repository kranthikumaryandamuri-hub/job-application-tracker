import requests
import streamlit as st


# ============================================================
# CONFIGURE PAGE
# ============================================================

st.set_page_config(
    page_title="Job Application Tracker",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Job Application Tracker")


# ============================================================
# BACKEND API BASE URL
# ============================================================

API_URL = st.sidebar.text_input(
    "Backend API Base URL",
    value="https://job-application-tracker-4enc.onrender.com"
)


# ============================================================
# NAVIGATION MENU
# ============================================================

option = st.sidebar.selectbox(
    "Select Action",
    [
        "📊 Dashboard",
        "📋 View All Applications",
        "🔍 View Application by ID",
        "➕ Add New Application",
        "✏️ Update Application",
        "🗑️ Delete Application"
    ]
)


# ============================================================
# 1. DASHBOARD
# ============================================================

if option == "📊 Dashboard":

    st.header("📊 Job Application Dashboard")

    try:

        response = requests.get(
            f"{API_URL}/stats/"
        )

        if response.status_code == 200:

            data = response.json()

            # First row
            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Applications",
                data["total_applications"]
            )

            col2.metric(
                "Applied",
                data["applied"]
            )

            col3.metric(
                "Shortlisted",
                data["shortlisted"]
            )

            # Second row
            col4, col5, col6 = st.columns(3)

            col4.metric(
                "Interviews",
                data["interviews"]
            )

            col5.metric(
                "Offers",
                data["offers"]
            )

            col6.metric(
                "Rejected",
                data["rejected"]
            )

        else:

            st.error(
                "Failed to fetch dashboard statistics."
            )

    except Exception as e:

        st.error(
            f"Failed to connect to backend API: {e}"
        )


# ============================================================
# 2. READ ALL APPLICATIONS
# ============================================================

elif option == "📋 View All Applications":

    st.subheader("📋 All Job Applications")

    status_filter = st.selectbox(
        "Filter by Status",
        [
            "All",
            "Applied",
            "Shortlisted",
            "Interview",
            "Technical Round",
            "HR Round",
            "Offer",
            "Rejected"
        ]
    )

    if st.button("Fetch Applications"):

        try:

            if status_filter == "All":

                response = requests.get(
                    f"{API_URL}/applications/"
                )

            else:

                response = requests.get(
                    f"{API_URL}/applications/",
                    params={"status": status_filter}
                )

            data = response.json()

            if data:

                st.json(data)

            else:

                st.info(
                    "No job applications found."
                )

        except Exception as e:

            st.error(
                f"Failed to connect to backend API: {e}"
            )


# ============================================================
# 3. READ SINGLE APPLICATION
# ============================================================

elif option == "🔍 View Application by ID":

    st.subheader("🔍 Search Job Application by ID")

    application_id = st.number_input(
        "Enter Application ID",
        min_value=1,
        step=1
    )

    if st.button("Get Application Details"):

        try:

            response = requests.get(
                f"{API_URL}/applications/{application_id}"
            )

            data = response.json()

            if "error" in data:

                st.warning(
                    data["error"]
                )

            else:

                st.success(
                    "Job application found!"
                )

                st.json(data)

        except Exception as e:

            st.error(
                f"Failed to connect to backend API: {e}"
            )


# ============================================================
# 4. CREATE APPLICATION
# ============================================================

elif option == "➕ Add New Application":

    st.subheader("➕ Add New Job Application")

    with st.form("add_application_form"):

        company = st.text_input(
            "Company Name"
        )

        role = st.text_input(
            "Job Role"
        )

        location = st.text_input(
            "Location"
        )

        job_type = st.selectbox(
            "Job Type",
            [
                "Full Time",
                "Part Time",
                "Internship",
                "Contract"
            ]
        )

        work_mode = st.selectbox(
            "Work Mode",
            [
                "Remote",
                "Hybrid",
                "On-site"
            ]
        )

        source = st.selectbox(
            "Application Source",
            [
                "LinkedIn",
                "Naukri",
                "Indeed",
                "Company Website",
                "Referral",
                "Other"
            ]
        )

        salary = st.number_input(
            "Expected Salary (₹)",
            min_value=0.0,
            step=10000.0
        )

        status = st.selectbox(
            "Application Status",
            [
                "Applied",
                "Shortlisted",
                "Interview",
                "Technical Round",
                "HR Round",
                "Offer",
                "Rejected"
            ]
        )

        job_url = st.text_input(
            "Job URL"
        )

        notes = st.text_area(
            "Notes"
        )

        submit_button = st.form_submit_button(
            "Create Application"
        )

        if submit_button:

            if not company or not role or not location:

                st.warning(
                    "Please fill in Company Name, Job Role and Location."
                )

            else:

                payload = {

                    "company": company,

                    "role": role,

                    "location": location,

                    "job_type": job_type,

                    "work_mode": work_mode,

                    "source": source,

                    "salary": salary,

                    "status": status,

                    "job_url": job_url,

                    "notes": notes
                }

                try:

                    response = requests.post(
                        f"{API_URL}/applications/",
                        json=payload
                    )

                    data = response.json()

                    if response.status_code == 200:

                        st.success(
                            "Job application created successfully!"
                        )

                        st.json(data)

                    else:

                        st.error(
                            "Failed to create application."
                        )

                        st.json(data)

                except Exception as e:

                    st.error(
                        f"Connection error: {e}"
                    )


# ============================================================
# 5. UPDATE APPLICATION
# ============================================================

elif option == "✏️ Update Application":

    st.subheader("✏️ Update Existing Job Application")

    application_id = st.number_input(
        "Enter Application ID to Update",
        min_value=1,
        step=1
    )

    with st.form("update_application_form"):

        company = st.text_input(
            "Updated Company Name"
        )

        role = st.text_input(
            "Updated Job Role"
        )

        location = st.text_input(
            "Updated Location"
        )

        job_type = st.selectbox(
            "Updated Job Type",
            [
                "Full Time",
                "Part Time",
                "Internship",
                "Contract"
            ]
        )

        work_mode = st.selectbox(
            "Updated Work Mode",
            [
                "Remote",
                "Hybrid",
                "On-site"
            ]
        )

        source = st.selectbox(
            "Updated Application Source",
            [
                "LinkedIn",
                "Naukri",
                "Indeed",
                "Company Website",
                "Referral",
                "Other"
            ]
        )

        salary = st.number_input(
            "Updated Expected Salary (₹)",
            min_value=0.0,
            step=10000.0
        )

        status = st.selectbox(
            "Updated Status",
            [
                "Applied",
                "Shortlisted",
                "Interview",
                "Technical Round",
                "HR Round",
                "Offer",
                "Rejected"
            ]
        )

        job_url = st.text_input(
            "Updated Job URL"
        )

        notes = st.text_area(
            "Updated Notes"
        )

        submit_button = st.form_submit_button(
            "Update Application"
        )

        if submit_button:

            payload = {

                "company": company,

                "role": role,

                "location": location,

                "job_type": job_type,

                "work_mode": work_mode,

                "source": source,

                "salary": salary,

                "status": status,

                "job_url": job_url,

                "notes": notes
            }

            try:

                response = requests.put(
                    f"{API_URL}/applications/{application_id}",
                    json=payload
                )

                data = response.json()

                if "error" in data:

                    st.warning(
                        data["error"]
                    )

                else:

                    st.success(
                        f"Application #{application_id} updated successfully!"
                    )

                    st.json(data)

            except Exception as e:

                st.error(
                    f"Connection error: {e}"
                )


# ============================================================
# 6. DELETE APPLICATION
# ============================================================

elif option == "🗑️ Delete Application":

    st.subheader("🗑️ Delete Job Application")

    application_id = st.number_input(
        "Enter Application ID to Delete",
        min_value=1,
        step=1
    )

    st.warning(
        "⚠️ This action will permanently remove the application."
    )

    if st.button(
        "Delete Application",
        type="primary"
    ):

        try:

            response = requests.delete(
                f"{API_URL}/applications/{application_id}"
            )

            data = response.json()

            if "error" in data:

                st.warning(
                    data["error"]
                )

            else:

                st.success(
                    f"Application #{application_id} deleted successfully!"
                )

                st.json(data)

        except Exception as e:

            st.error(
                f"Connection error: {e}"
            )
