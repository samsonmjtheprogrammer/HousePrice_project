import streamlit as st
import joblib
import numpy as np
import os

# Set page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
    }
    .prediction-box {
        padding: 20px;
        background-color: #f0f2f6;
        border-radius: 10px;
        text-align: center;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and Description
st.title("🏠 House Price Prediction System")
st.markdown("Enter the house details below to get an estimated price.")

# Load Model
@st.cache_resource
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), 'model', 'house_price_model.pkl')
    try:
        model = joblib.load(model_path)
        return model
    except FileNotFoundError:
        st.error(f"Model file not found at {model_path}. Please ensure the model is trained.")
        return None
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

model = load_model()

if model:
    # Input Form
    with st.form("prediction_form"):
        st.subheader("Property Features")
        
        col1, col2 = st.columns(2)
        
        with col1:
            overall_qual = st.slider("Overall Quality (1-10)", 1, 10, 5, help="Rates the overall material and finish of the house")
            gr_liv_area = st.number_input("Living Area (sq ft)", min_value=500, max_value=10000, value=1500, step=50)
            year_built = st.number_input("Year Built", min_value=1800, max_value=2026, value=2000, step=1)
            
        with col2:
            garage_cars = st.selectbox("Garage Capacity (Cars)", [0, 1, 2, 3, 4], index=2)
            full_bath = st.selectbox("Full Bathrooms", [1, 2, 3, 4], index=1)
            bedroom_abv_gr = st.selectbox("Bedrooms Above Grade", [1, 2, 3, 4, 5, 6], index=2)
            
        submitted = st.form_submit_button("Predict Price")
        
        if submitted:
            # Prepare input array matches the order of training features:
            # ['OverallQual', 'GrLivArea', 'GarageCars', 'FullBath', 'YearBuilt', 'BedroomAbvGr']
            features = np.array([[overall_qual, gr_liv_area, garage_cars, full_bath, year_built, bedroom_abv_gr]])
            
            try:
                prediction = model.predict(features)[0]
                
                # Display Result
                st.markdown("---")
                st.markdown(f"""
                    <div class="prediction-box">
                        <h3>Estimated House Price</h3>
                        <h1 style="color: #2e7d32; font-size: 3rem;">${prediction:,.2f}</h1>
                    </div>
                """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"Error making prediction: {e}")

else:
    st.warning("Model could not be loaded. Please check the model file.")

# Footer
st.markdown("---")
st.markdown("Project by Omeike")
