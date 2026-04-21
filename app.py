import streamlit as st
import pandas as pd 
import pickle as pkl
import base64

# ---------- Background Function ----------
def set_bg():
    image_path = r"C:\Users\Alokshi Mane\Downloads\car.jpg"

    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(img_file.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    /* Dark overlay */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.6);
        z-index: -1;
    }}

    /* Title */
    h1 {{
        color: white;
        text-align: center;
        font-size: 45px;
        font-weight: bold;
    }}

    /* Labels */
    label {{
        color: white !important;
        font-size: 18px;
    }}

    


    /* Transparent Selectbox */
.stSelectbox > div > div {{
    background-color: transparent !important;
    border: 1px solid rgba(255,255,255,0.6) !important;
    border-radius: 10px;
    color: white !important;
}}

/* Dropdown options */
.stSelectbox div[data-baseweb="select"] > div {{
    background-color: rgba(0,0,0,0.7) !important;
    color: white !important;
}}

/* Number input */
.stNumberInput input {{
    background-color: transparent !important;
    border: 1px solid rgba(255,255,255,0.6) !important;
    border-radius: 10px;
    color: white !important;
}}

    



    /* Button */
    .stButton>button {{
        background-color: #ff4b4b;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        padding: 10px 20px;
        border: none;
    }}

    .stButton>button:hover {{
        background-color: #ff1c1c;
    }}

    </style>
    """, unsafe_allow_html=True)

# Apply background
set_bg()

# ---------- Load Model ----------
pipe = pkl.load(open("CPP.pkl","rb"))
ds = pd.read_csv("clean_data.csv")

# ---------- UI ----------
st.title("🚗 Car Price Predictor")

companies = sorted(ds["company"].unique())
company = st.selectbox("Select Company", companies)

names = sorted(ds[ds["company"] == company]["name"].unique())
name = st.selectbox("Select Car Model", names)

year = st.number_input("Enter Year", min_value=1995, max_value=2025)

kms_driven = st.number_input("Kilometers Driven")

fuel_types = sorted(ds["fuel_type"].unique())
fuel_type = st.selectbox("Fuel Type", fuel_types)

# ---------- Prediction ----------
if st.button("🚀 Predict Price"):
    input_data = pd.DataFrame(
        [[name, company, year, kms_driven, fuel_type]],
        columns=['name', 'company', 'year', 'kms_driven', 'fuel_type']
    )
    
    result = pipe.predict(input_data)
    st.success(f"💰 Estimated Price: ₹ {int(result[0]):,}")