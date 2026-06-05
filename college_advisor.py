import streamlit as st

st.set_page_config(
    page_title="AI College Advisor",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI College Advisor")

# Inputs
gpa = st.number_input(
    "Enter GPA",
    min_value=0.0,
    max_value=4.0,
    step=0.1
)

sat = st.number_input(
    "Enter SAT Score",
    min_value=400,
    max_value=1600
)

ielts = st.number_input(
    "Enter IELTS Score",
    min_value=0.0,
    max_value=9.0,
    step=0.5
)

major = st.text_input("Desired Major")

country = st.selectbox(
    "Country",
    ["Qatar", "Saudi Arabia", "UAE", "libya", "Other"]
)

budget = st.number_input(
    "Annual Budget ($)",
    min_value=0
)

scholarship = st.checkbox(
    "I Need Financial Aid"
)

activities = st.text_area(
    "Extracurricular Activities"
)

# Analyze Button
if st.button("Analyze"):

    score = 0

    # SAT
    if sat >= 1500:
        score += 40
    elif sat >= 1400:
        score += 30
    elif sat >= 1300:
        score += 20

    # IELTS
    if ielts >= 7.5:
        score += 20
    elif ielts >= 6.5:
        score += 10

    # GPA
    if gpa >= 3.8:
        score += 40
    elif gpa >= 3.5:
        score += 30
    elif gpa >= 3.0:
        score += 20

    st.subheader("📊 Profile Strength")

    st.progress(score)

    st.metric(
        "Admission Score",
        f"{score}/100"
    )

    st.subheader("📈 Academic Analysis")

    if score >= 80:
        st.success("Excellent profile for top universities.")
    elif score >= 60:
        st.info("Strong profile with good opportunities.")
    else:
        st.warning("Focus on improving SAT, IELTS, and GPA.")

    st.subheader("🎯 Recommended Universities")

    universities = []

    if score >= 80:
        universities = [
            "National University of Singapore (NUS)",
            "Imperial College London",
            "Carnegie Mellon University Qatar",
            "University of Toronto",
            "University of Edinburgh"
        ]

    elif score >= 60:
        universities = [
            "Carnegie Mellon University Qatar",
            "University of Doha for Science and Technology",
            "Qatar University",
            "University of Birmingham Dubai"
        ]

    else:
        universities = [
            "Focus on improving your profile before applying."
        ]

    for uni in universities:
        st.info(uni)

    st.subheader("💰 Scholarship Opportunities")

    if scholarship:
        st.success(
            "You should focus on merit scholarships and financial aid programs."
        )

    else:
        st.info(
            "You indicated that financial aid is not required."
        )

    st.subheader("🧠 AI Summary")

    st.write(
        f"""
        You are interested in {major}.

        Your current admission score is {score}/100.

        Country: {country}

        GPA: {gpa}

        SAT: {sat}

        IELTS: {ielts}

        Continue improving your academic profile and extracurricular activities.
        """
    )
