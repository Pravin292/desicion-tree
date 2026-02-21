import streamlit as st
import pandas as pd
import pickle
import os
import time

# --- Page Configuration ---
st.set_page_config(
    page_title="DESICON TREE | Elite Decision Engine",
    page_icon="🌳",
    layout="wide",
)

# --- Custom CSS for Elite UI ---
st.markdown("""
<style>
    /* Main Background with animated gradient */
    .stApp {
        background: radial-gradient(circle at 50% 50%, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: #e94560;
    }

    /* Glassmorphism Sidebar */
    [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Glassmorphism Main Content Area */
    .main-container {
        padding: 2rem;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.5);
        margin: 2rem;
    }

    /* Titles and Header Styling */
    h1, h2, h3 {
        color: #e94560 !important;
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 2px;
        text-shadow: 0 0 10px rgba(233, 69, 96, 0.5);
    }

    .stButton>button {
        background: linear-gradient(135deg, #e94560 0%, #bc1e3e 100%);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        border-radius: 30px;
        font-weight: 700;
        text-transform: uppercase;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(233, 69, 96, 0.4);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(233, 69, 96, 0.6);
        background: linear-gradient(135deg, #bc1e3e 0%, #e94560 100%);
    }

    /* Input Fields Styling */
    .stNumberInput input, .stSelectbox select {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: #e94560 !important;
        border: 1px solid rgba(233, 69, 96, 0.3) !important;
    }

    /* Result Container */
    .prediction-card {
        padding: 2rem;
        border-radius: 15px;
        background: rgba(233, 69, 96, 0.1);
        border: 2px solid #e94560;
        text-align: center;
        animation: fadeIn 0.8s ease-out;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)

# --- Hero Section ---
st.markdown('<div class="main-container">', unsafe_allow_html=True)
st.title("🌳 DESICON TREE")
st.markdown("### PREMIUM DECISION INTELLIGENCE SYSTEM")
st.markdown("---")

# --- Application Logic ---
def load_model():
    if not os.path.exists('decision_tree_model.pkl'):
        st.warning("Model not found. Running training script...")
        import train_model
        train_model.train()
    
    with open('decision_tree_model.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# --- Input Section ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Input Parameters")
    hungry = st.selectbox("Am I Hungry?", options=["Yes", "No"], index=0)
    weekend = st.selectbox("Is It Weekend?", options=["Yes", "No"], index=0)

# Map inputs
hungry_val = 1 if hungry == "Yes" else 0
weekend_val = 1 if weekend == "Yes" else 0

with col2:
    st.markdown("#### Execution")
    if st.button("EXECUTE PREDICTION"):
        with st.spinner("Analyzing decision nodes..."):
            time.sleep(1) # Simulate complex computation
            
            input_data = pd.DataFrame([[hungry_val, weekend_val]], columns=['Am_I_Hungry', 'Is_It_Weekend'])
            prediction = model.predict(input_data)[0]
            
            st.markdown('<div class="prediction-card">', unsafe_allow_html=True)
            if prediction == 1:
                st.markdown("## 🍕 RECOMMENDATION: EAT OUT!")
                st.markdown("The decision tree suggests it's a perfect time for a treat.")
            else:
                st.markdown("## 🏠 RECOMMENDATION: EAT AT HOME")
                st.markdown("Stay in and relax. Minimalist choice.")
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# --- Footer ---
st.markdown("""
<div style="text-align: center; color: rgba(255, 255, 255, 0.3); padding: 2rem;">
    DESICON TREE ELITE v1.0.0 | Powered by Advanced Decision Logic
</div>
""", unsafe_allow_html=True)