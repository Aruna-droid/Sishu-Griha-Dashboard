import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

st.title("📊 Sishu Griha School Impact Dashboard")

# =========================================================
# LOAD ASSET DATA
# =========================================================
asset = pd.read_excel("asset_data.xlsx")
asset.columns = ["Class","Subject","Skill","Class_Perf","National_Perf"]

# =========================================================
# LOAD MINDSPARK DATA
# =========================================================
remedial = pd.read_excel("mindspark_data.xlsx", sheet_name="Remedial")
higher = pd.read_excel("mindspark_data.xlsx", sheet_name="Higher")
gain = pd.read_excel("mindspark_data.xlsx", sheet_name="Learning_Gain")
questions = pd.read_excel("mindspark_data.xlsx", sheet_name="Questions")

# =========================================================
# SIDEBAR SELECT
# =========================================================
view = st.sidebar.selectbox(
    "Select Review Type",
    ["Mindspark Review","ASSET Review"]
)

# =========================================================
# 🟦 MINDSAPRK DASHBOARD
# =========================================================
if view == "Mindspark Review":

    st.header("Mindspark Implementation & Learning Impact")

    # =====================================
    # SHOW EXACT EXCEL GRAPHS
    # =====================================
    st.subheader("Overall Usage & Login Trend")
    st.image("usage_graph.png", use_container_width=True)

    st.subheader("Monthly Usage by Class")
    st.image("monthly_usage_graph.png", use_container_width=True)

    # =====================================
    # QUESTIONS TABLE (clear class wise)
    # =====================================
    st.subheader("Total Questions Attempted (Class-wise)")
    st.dataframe(questions, use_container_width=True)

    # =====================================
    # LEARNING DEPTH
    # =====================================
    st.subheader("Learning Depth")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Higher Order Learning**")
        st.dataframe(higher, use_container_width=True)

    with col2:
        st.markdown("**Remedial Needed**")
        st.dataframe(remedial, use_container_width=True)

    # =====================================
    # LEARNING GAIN TABLE ONLY
    # =====================================
    st.subheader("Learning Gain (Pre vs Post)")
    st.dataframe(gain, use_container_width=True)

# =========================================================
# 🟨 ASSET DASHBOARD
# =========================================================
else:

    st.header("ASSET Skill Performance")

    selected_class = st.sidebar.selectbox(
        "Select Class",
        sorted(asset["Class"].unique())
    )

    selected_subject = st.sidebar.selectbox(
        "Select Subject",
        asset["Subject"].unique()
    )

    df = asset[
        (asset["Class"] == selected_class) &
        (asset["Subject"] == selected_subject)
    ].copy()

    # =====================================================
    # COLOR TAGGING: HIGH = GREEN | LOW = RED
    # =====================================================
    avg_perf = df["Class_Perf"].mean()

    def highlight(row):
        if row["Class_Perf"] >= avg_perf:
            return ['background-color:#c6f7c6']*len(row)
        else:
            return ['background-color:#f7c6c6']*len(row)

    st.subheader(f"Class {selected_class} - {selected_subject} Skill Performance")

    styled = df.style.apply(highlight, axis=1)
    st.dataframe(styled, use_container_width=True)
