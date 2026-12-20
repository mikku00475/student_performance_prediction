import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓",
    layout="wide"
)

# Student sample data
x = [2, 3, 4, 5, 6, 7, 1, 8]
y = [45, 55, 65, 75, 50, 60, 70, 80]

# Linear Regression calculation
n = len(x)
mean_x = sum(x) / n
mean_y = sum(y) / n

slope = sum(
    (x[i] - mean_x) * (y[i] - mean_y)
    for i in range(n)
) / sum((x[i] - mean_x) ** 2 for i in range(n))

intercept = mean_y - slope * mean_x

# Page navigation
if "page" not in st.session_state:
    st.session_state.page = "Home"

# CSS design and animations
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(-45deg, #080d27, #17134b, #25105a, #101d49);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
    color: white;
    font-family: 'Poppins', sans-serif;
}

@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

h1, h2, h3, p, label {
    color: white !important;
}

.hero {
    background: linear-gradient(120deg, #252b91, #762bd1, #3938b9);
    background-size: 200% 200%;
    animation: heroGlow 6s ease infinite, fadeIn 1.2s ease;
    padding: 65px 30px;
    border-radius: 25px;
    text-align: center;
    margin-top: 25px;
    box-shadow: 0 10px 35px #0005;
}

@keyframes heroGlow {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(20px);}
    to {opacity: 1; transform: translateY(0);}
}

.card {
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(255,255,255,0.18);
    padding: 22px;
    border-radius: 18px;
    margin: 12px 0;
    animation: fadeIn 0.8s ease;
}

.result {
    background: linear-gradient(120deg, #5b32cf, #a044df);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    animation: fadeIn 1s ease;
    box-shadow: 0 8px 30px #0005;
}

div.stButton > button {
    background: linear-gradient(90deg, #5540dc, #a23cdb);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 25px;
    font-weight: 600;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 5px 18px #8748ff88;
    color: white;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.09);
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #ffffff22;
}

footer {visibility: hidden;}
#MainMenu {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    "<h1 style='text-align:center;'>🎓 STUDENT PERFORMANCE AI</h1>",
    unsafe_allow_html=True
)

# Navigation
c1, c2, c3, c4 = st.columns(4)

if c1.button("🏠 Home", use_container_width=True):
    st.session_state.page = "Home"

if c2.button("📖 About", use_container_width=True):
    st.session_state.page = "About"

if c3.button("📊 Dashboard", use_container_width=True):
    st.session_state.page = "Dashboard"

if c4.button("🎯 Prediction", use_container_width=True):
    st.session_state.page = "Prediction"

st.markdown("---")

# HOME PAGE
if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🎓 Student Performance Prediction</h1>
        <h3>Predict. Analyze. Improve.</h3>
        <p>Discover how study hours can influence student academic performance.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("✨ Welcome to our project")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="card">
        <h3>📚 Study</h3>
        <p>Understand the importance of study hours.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="card">
        <h3>📈 Analyze</h3>
        <p>Explore student performance through charts.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="card">
        <h3>🎯 Predict</h3>
        <p>Estimate marks based on study hours.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info("Use the navigation buttons above to explore the project.")

# ABOUT PAGE
elif st.session_state.page == "About":

    st.title("📖 About Our Project")

    st.markdown("""
    <div class="card">
    <h3>Student Performance Prediction</h3>
    <p>This project predicts student marks based on the number
    of study hours using Linear Regression.</p>
    <h3>🎯 Objective</h3>
    <p>To understand the relationship between study time
    and academic performance.</p>
    <h3>⚙️ Technologies Used</h3>
    <p>Python | Streamlit | Linear Regression | Data Visualization</p>
    </div>
    """, unsafe_allow_html=True)

# DASHBOARD PAGE
elif st.session_state.page == "Dashboard":

    st.title("📊 Student Data Dashboard")
    st.write("Explore the sample student performance data.")

    df = pd.DataFrame({
        "Study Hours": x,
        "Marks": y
    })

    avg_marks = sum(y) / len(y)

    a, b, c, d = st.columns(4)

    a.metric("👨‍🎓 Students", len(x))
    b.metric("📊 Average Marks", f"{avg_marks:.1f}")
    c.metric("🏆 Highest Marks", max(y))
    d.metric("📉 Lowest Marks", min(y))

    st.markdown("---")
    st.subheader("📈 Study Hours vs Marks")
    st.scatter_chart(
        df,
        x="Study Hours",
        y="Marks",
        color="#A78BFA"
    )

    st.subheader("📊 Marks Comparison")
    st.bar_chart(
        df,
        x="Study Hours",
        y="Marks",
        color="#8B5CF6"
    )

    st.subheader("📋 Student Data")
    st.dataframe(df, use_container_width=True)

# PREDICTION PAGE
elif st.session_state.page == "Prediction":

    st.title("🎯 Predict Student Performance")
    st.write("Enter the number of study hours to estimate marks.")

    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)

        hours = st.number_input(
            "⏰ Enter Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=2.0,
            step=0.5
        )

        predict = st.button(
            "✨ Predict Marks",
            use_container_width=True
        )

        st.markdown('</div>', unsafe_allow_html=True)

    if predict:
        prediction = slope * hours + intercept
        prediction = max(0, min(100, prediction))

        st.balloons()

        st.markdown(f"""
        <div class="result">
            <h2>🎉 Prediction Result</h2>
            <h1>{prediction:.2f} / 100</h1>
            <h3>Estimated Marks</h3>
            <p>Study Hours: {hours}</p>
        </div>
        """, unsafe_allow_html=True)

        st.progress(int(prediction))

        st.success("Prediction completed successfully!")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>🎓 Student Performance Prediction Project</p>",
    unsafe_allow_html=True
)