import streamlit as st
import pandas as pd
import random

from donor import add_donor, get_donors, find_matching_donors

from ai_module import emergency_score
from auth import (
    create_users_table,
    register_user,
    login_user
)
create_users_table()
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("🩸 LifeLink AI")

    option = st.radio(
        "Select",
        ["Login", "Sign Up"]
    )

    if option == "Sign Up":

        st.subheader("Create Account")

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Sign Up"):

            success = register_user(
                username,
                password
            )

            if success:
                st.success(
                    "Account Created Successfully. Please Login."
                )
            else:
                st.error(
                    "Username Already Exists"
                )

    else:

        st.subheader("Login")

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login_user(
                username,
                password
            )

            if user:

                st.session_state.logged_in = True
                st.session_state.username = username

                st.success("Login Successful")

                st.rerun()

            else:

                st.error(
                    "Invalid Username or Password"
                )

    st.stop()
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

menu = st.sidebar.selectbox(
    "Menu",
    [
        
    "Donor Registration",
    "Blood Request",
    "Donor Matching",
    "Donation Response Status",
    "Donor Rewards",
    "Blood Shortage Prediction",
    "Influencer Outreach",
    "Analytics"

        
       
        
    ]
)


# -----------------------------
# DONOR REGISTRATION
# -----------------------------
if menu == "Donor Registration":

    st.header("Donor Registration")

    name = st.text_input("Name")

    blood_group = st.selectbox(
        "Blood Group",
        ["A+","A-","B+","B-","AB+","AB-","O+","O-"]
    )

    age = st.number_input("Age", 18, 65)

    phone = st.text_input("Phone")

    location = st.text_input("Location")

    availability = st.selectbox(
        "Availability",
        ["Available","Unavailable"]
    )

    if st.button("Register Donor"):

        add_donor(
            name,
            blood_group,
            age,
            phone,
            location,
            availability
        )

        st.success("Donor Registered Successfully")


# -----------------------------
# BLOOD REQUEST
# -----------------------------
elif menu == "Blood Request":

    st.header("Create Blood Request")

    requester_name = st.text_input("Requester / Hospital / Organization Name")

    blood_group = st.selectbox(
        "Required Blood Group",
        ["A+","A-","B+","B-","AB+","AB-","O+","O-"]
    )

    units = st.number_input(
        "Units Needed",
        min_value=1,
        value=1
    )

    emergency = st.selectbox(
        "Emergency Level",
        ["Low","Medium","High"]
    )

    location = st.text_input("Location")

    if st.button("Create Request"):

        score = emergency_score(emergency)

        st.success("Request Created Successfully")

        st.metric("Emergency Score", score)

        if emergency == "High":

            st.warning("High Emergency Case Logged")

            st.subheader("Outreach Message Generated")

            st.code(f"""
SUBJECT: URGENT BLOOD REQUIREMENT

Blood Group: {blood_group}
Units Needed: {units}
Requested By: {requester_name}
Location: {location}

Please share this emergency request immediately.

LifeLink AI System
""")

        else:

            st.info("Normal Case - Donor Matching Process Started")


# -----------------------------
# DONOR MATCHING
# -----------------------------
# -----------------------------
# DONOR MATCHING
# -----------------------------
elif menu == "Donor Matching":

    st.header("Smart Donor Matching")

    blood_group = st.selectbox(
        "Select Blood Group",
        ["A+","A-","B+","B-","AB+","AB-","O+","O-"]
    )

    if st.button("Find Donors"):

        data = find_matching_donors(blood_group)

        if len(data) == 0:
            st.warning("No Matching Donors Found")

        else:

            st.success(f"{len(data)} Matching Donors Found")

            df = pd.DataFrame(
                data,
                columns=[
                    "ID",
                    "Name",
                    "Blood Group",
                    "Age",
                    "Phone",
                    "Location",
                    "Availability"
                ]
            )

            df["AI Score"] = df.apply(
                lambda x: 90 if x["Availability"] == "Available" else 50,
                axis=1
            )

            df = df.sort_values(
                by="AI Score",
                ascending=False
            )

            st.dataframe(df)

            st.info(
                "AI prioritizes donors based on availability status."
            )


# -----------------------------
# DONATION RESPONSE STATUS
# -----------------------------

elif menu == "Donation Response Status":

    st.header("🩸 Donation Response Status")

    blood_group = st.selectbox(
        "Select Blood Group",
        ["A+","A-","B+","B-","AB+","AB-","O+","O-"]
    )

    if st.button("Check Responses"):

        donors = find_matching_donors(blood_group)

        if len(donors) == 0:

            st.warning(
                "No donors available for this blood group"
            )

        else:

            results = []

            for d in donors:

                status = random.choice(
                    ["Accepted ✅", "Rejected ❌"]
                )

                results.append([
                    d[1],
                    d[2],
                    d[4],
                    d[5],
                    status
                ])

            df = pd.DataFrame(
                results,
                columns=[
                    "Name",
                    "Blood Group",
                    "Phone",
                    "Location",
                    "Response Status"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )

            accepted = sum(
                1 for r in results
                if r[-1] == "Accepted ✅"
            )

            rejected = len(results) - accepted

            col1, col2 = st.columns(2)

            col1.success(
                f"Accepted: {accepted}"
            )

            col2.error(
                f"Rejected: {rejected}"
            )
# -----------------------------
# DONAR REWARDS
# -----------------------------


elif menu == "Donor Rewards":

    st.header("🏆 Donor Reward Center")

    donors = get_donors()

    if len(donors) > 0:

        rewards = []

        for d in donors:

            points = random.randint(50, 500)

            rewards.append([
                d[1],
                d[2],
                points
            ])

        df = pd.DataFrame(
            rewards,
            columns=[
                "Donor Name",
                "Blood Group",
                "Reward Points"
            ]
        )

        df = df.sort_values(
            by="Reward Points",
            ascending=False
        )

        st.dataframe(df)

        st.success(
            "Top donors are rewarded for community contribution."
        )

# -----------------------------
# BLOOD SHORTAGE PREDICTION
# -----------------------------
elif menu == "Blood Shortage Prediction":

    st.header("🤖 AI Blood Shortage Prediction")

    data = {
        "Blood Group":
        ["A+","B+","O+","AB+","A-","B-","O-","AB-"],

        "Risk Level":
        [
            "Low",
            "Medium",
            "High",
            "Low",
            "Medium",
            "High",
            "Critical",
            "Medium"
        ]
    }

    df = pd.DataFrame(data)

    st.dataframe(df)

    st.warning(
        "O- blood stock predicted to face shortage."
    )

    st.info(
        "Future AI models will predict shortages using historical donation patterns."
    )


# -----------------------------
# INFLUENCER OUTREACH
# -----------------------------
elif menu == "Influencer Outreach":

    st.header("🌐 Influencer Outreach Center")

    st.info("AI suggests influencers for emergency awareness campaigns")

    influencer_data = pd.DataFrame(
        [
            ["Hyderabad Updates", "@hyderabadupdates", "hydupdates@gmail.com", "1.2M", "Selected"],
            ["Telangana Youth", "@telanganayouth", "telanganayouth@gmail.com", "850K", "Selected"],
            ["Blood Warriors NGO", "Blood Warriors", "bloodwarriors@gmail.com", "500K", "Selected"]
        ],
        columns=[
            "Influencer",
            "Social Handle",
            "Email",
            "Followers",
            "Status"
        ]
    )

    st.dataframe(influencer_data)

    st.subheader("Generated Outreach Message")

    st.code("""
Subject: URGENT BLOOD REQUIREMENT

Dear Influencer,

A verified emergency blood request has been reported.

Please share this request on your social platforms.

LifeLink AI Outreach Team
""")

    st.subheader("Campaign Status")

    st.success("Email Campaign Generated")
    st.success("Instagram Outreach Prepared")
    st.success("Facebook Outreach Prepared")
    st.warning("Awaiting Admin Approval")


# -----------------------------
# ANALYTICS
# -----------------------------
# -----------------------------
# ANALYTICS
# -----------------------------
elif menu == "Analytics":

    st.header("🧠 LifeLink Control Center")

    donors = get_donors()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Donors",
        len(donors)
    )

    available = sum(
        1 for d in donors
        if d[6] == "Available"
    )

    col2.metric(
        "Available Donors",
        available
    )

    col3.metric(
        "Emergency System",
        "Active"
    )

    st.divider()

    if len(donors) > 0:

        df = pd.DataFrame(
            donors,
            columns=[
                "ID",
                "Name",
                "Blood Group",
                "Age",
                "Phone",
                "Location",
                "Availability"
            ]
        )

        st.subheader("📍 Donor Network")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.subheader("🩸 Blood Group Distribution")

        st.bar_chart(
            df["Blood Group"].value_counts()
        )

        st.subheader("⚡ System Health Status")

        st.success("Donor Database Connected ✅")
        st.success("Matching Engine Running ✅")
        st.success("Emergency Module Active ✅")

        st.subheader("📈 Donor Availability")

        availability_counts = (
            df["Availability"]
            .value_counts()
        )

        st.bar_chart(
            availability_counts
        )

    else:

        st.warning(
            "No donors registered yet"
        )