from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import json

# Initialize Gemini model
gemini_llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

# --- Streamlit Page Config ---
st.set_page_config(page_title="Animal Comparison 🐾", page_icon="🐾", layout="centered")

# --- Custom CSS for styling ---
st.markdown("""
    <style>
    body {
        background-color: #f6f9fc;
        font-family: "Segoe UI", Roboto, sans-serif;
    }
    .title {
        text-align: center;
        font-size: 2.2em;
        font-weight: 600;
        color: #333;
    }
    .subtitle {
        text-align: center;
        color: #555;
        margin-bottom: 20px;
    }
    .animal-box {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0px 3px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.markdown("<div class='title'>🐾 Animal Comparison</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Compare two amazing animals and learn their unique traits!</div>", unsafe_allow_html=True)

# --- Animal Inputs (pre-filled) ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='animal-box'>", unsafe_allow_html=True)
    animal1 = st.text_area("Animal 1 Details", 
    """Name: Lion
Type: Mammal
Habitat: African savannah
Diet: Carnivore
Interesting Fact: A lion's roar can be heard from 8 km (5 miles) away.
""")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='animal-box'>", unsafe_allow_html=True)
    animal2 = st.text_area("Animal 2 Details", 
    """Name: Elephant
Type: Mammal
Habitat: African and Asian forests and grasslands
Diet: Herbivore
Interesting Fact: Elephants are the largest land animals and can use their trunks for over 40,000 different muscle movements.
""")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Compare Button ---
st.markdown("<br>", unsafe_allow_html=True)
if st.button("🔍 Compare Animals"):
    if animal1.strip() and animal2.strip():
        prompt = f"""
        Compare the following two animals and return a JSON only response in this format:
        {{
          "animal_1": {{
            "name": "",
            "type": "",
            "habitat": "",
            "diet": "",
            "interesting_fact": ""
          }},
          "animal_2": {{
            "name": "",
            "type": "",
            "habitat": "",
            "diet": "",
            "interesting_fact": ""
          }},
          "comparison_summary": ""
        }}

        Animal 1:
        {animal1}

        Animal 2:
        {animal2}
        """

        # Invoke Gemini model
        response = gemini_llm.invoke([HumanMessage(content=prompt)])
        result = response.content

        # Display the JSON result
        st.subheader("📋 Structured JSON Result:")
        st.json(result)

        # --- Try to parse JSON for pretty table ---
        try:
            data = json.loads(result)

            st.markdown("### 🧾 Quick Comparison Table")
            st.table({
                "Feature": ["Type", "Habitat", "Diet", "Interesting Fact"],
                data["animal_1"]["name"]: [
                    data["animal_1"]["type"],
                    data["animal_1"]["habitat"],
                    data["animal_1"]["diet"],
                    data["animal_1"]["interesting_fact"]
                ],
                data["animal_2"]["name"]: [
                    data["animal_2"]["type"],
                    data["animal_2"]["habitat"],
                    data["animal_2"]["diet"],
                    data["animal_2"]["interesting_fact"]
                ]
            })

            st.markdown("### 🧠 Summary")
            st.info(data["comparison_summary"])

        except Exception as e:
            st.error("Could not parse JSON properly. Please check the model output.")
            st.write(result)
    else:
        st.warning("Please enter details for both animals before comparing.")
