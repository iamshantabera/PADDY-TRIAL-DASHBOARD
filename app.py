import streamlit as st
import google.generativeai as genai

# 1. Configuration & Security
# Replace this with your actual key or use Streamlit Secrets for production
API_KEY = "YOUR_GEMINI_API_KEY_HERE" 

if API_KEY == "YOUR_GEMINI_API_KEY_HERE":
    st.error("Please enter a valid Gemini API Key in the code.")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. Embedded Rice Trial Guidelines (SOP Context)
SOP_CONTEXT = """
You are an expert Rice Trial Agronomy Assistant. Answer queries strictly using these guidelines:

1. TRIAL CONFIGURATIONS & SEEDLING AGE:
   - PAS4 / PAS5 / Demo: Full code name must be written (e.g., K26P4 C1-UP-01 for PAS4, 26P5S1-01 for PAS5, PAN 890 for Demo).
   - Seedling Age (Optimum situation): 20-25 days for maximum performance.
   - Gap-filling: Must be completed within 7 to 10 days after transplanting to ensure uniform plant population.

2. NURSERY & TRANSPLANTING PROTOCOLS:
   - Seedbed: Both wet and dry methods are used based on land type. Proper water management is critical.
   - Transplanting Method: Can use random or line transplanting as designated by the plot trial design.

3. SEASONAL FERTILIZATION SCHEDULES:
   - Basal and top-dressing fertilization includes accurate dosages of Urea, Single Super Phosphate (SSP), Muriate of Potash (MOP), and Zinc Sulfate (ZnSO4).
   - Rules differ strictly by season: Kharif vs Boro configurations.

4. DATA COLLECTION TIMELINES:
   - Germination percentage must be updated on the designated Google Sheet within 10 days of sowing.
   - Flowering data must be updated by October-end for the Kharif trial and April 1st week for the Boro trial.
   - Yield data must be updated by the 2nd week of December for the Kharif trial and May 2nd week for the Boro trial.
   - Harvested area measurements: PAS3 = 2 SQM (all replications), PAS4 = 5 SQM, PAS5 = 25 SQM.
   - Post-Harvest Storage: Seed moisture must be below 12% before laboratory dispatch to R&D Burdwan.
"""

# 3. Dashboard Interface Layout
st.set_page_config(page_title="Paddy Trial SOP Assistant", page_icon="🌾", layout="centered")

st.title("🌾 Paddy Trial SOP Dashboard")
st.write("Real-time agronomy field support for checking layouts, schedules, and data timelines.")
st.divider()

# Initialize session state for persistent chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous chat logs
for entry in st.session_state.chat_history:
    with st.chat_message(entry["role"]):
        st.markdown(entry["text"])

# Handle user input queries
if user_query := st.chat_input("Ask about seedling age, fertilizer, data deadlines..."):
    # Show user question
    st.chat_message("user").markdown(user_query)
    st.session_state.chat_history.append({"role": "user", "text": user_query})
    
    # Construct structured system instruction prompt
    full_prompt = f"{SOP_CONTEXT}\n\nUser Question: {user_query}\nAnswer:"
    
    with st.spinner("Consulting trial guidelines..."):
        try:
            response = model.generate_content(full_prompt)
            output_text = response.text
        except Exception as e:
            output_text = f"Error generating answer: {str(e)}"
            
    # Show assistant response
    with st.chat_message("assistant"):
        st.markdown(output_text)
    st.session_state.chat_history.append({"role": "assistant", "text": output_text})