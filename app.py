import streamlit as st
import random

# Page configuration
st.set_page_config(page_title="Unique ID Lookup", page_icon="🔍", layout="centered")

# Custom styling
st.markdown("""
    <style>
        .main {
            background-color: #f4f4f4;
            padding: 20px;
            border-radius: 10px;
        }
        .title {
            color: #2C3E50;
            font-size: 36px;
            text-align: center;
        }
        .description {
            color: #34495E;
            font-size: 16px;
            text-align: center;
            margin-bottom: 30px;
        }
        .stButton>button {
            background-color: #2E86C1;
            color: white;
            font-weight: bold;
            border-radius: 8px;
            padding: 10px 24px;
        }
    </style>
""", unsafe_allow_html=True)

# Page title and description
st.markdown('<div class="main">', unsafe_allow_html=True)
st.markdown('<div class="title">🔍 Unique ID Lookup Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="description">This dashboard allows you to enter a unique ID (1 to 10) and retrieve the associated result, including marks and rank.</div>', unsafe_allow_html=True)

# Input section
st.subheader("Enter Unique ID")
unique_id = st.text_input("Unique ID", placeholder="Enter your unique ID (e.g., 1, 2, ..., 10)")

# Create mock data for IDs 1 to 10
statuses = ["Approved", "Pending", "Rejected"]
mock_database = {}

for i in range(1, 11):
    id_str = str(i)
    marks = random.randint(40, 100)
    rank = random.randint(1, 10)
    status = random.choice(statuses)
    mock_database[id_str] = {
        "marks": marks,
        "status": status,
        "rank": rank
    }

# Button to trigger result
if st.button("Get Result"):
    if unique_id.strip() == "":
        st.warning("Please enter a Unique ID.")
    else:
        result = mock_database.get(unique_id.strip())
        if result:
            st.success(f"✅ Result found for ID {unique_id.strip()}")
            st.write(f"**Marks:** {result['marks']} / 100")
            st.write(f"**Status:** {result['status']}")
            st.write(f"**Rank:** {result['rank']} / 10")
        else:
            st.error("❌ No result found for the entered ID.")

st.markdown("</div>", unsafe_allow_html=True)

