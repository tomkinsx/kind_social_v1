import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import time
import concurrent.futures

st.set_page_config(page_title="Kind Social V1.0", page_icon="🤝")

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("GEMINI_API_KEY not found in environment variables.")
    st.stop()

genai.configure(api_key=api_key)
def analyze_comment(comment):
    model = genai.GenerativeModel("gemini-flash-latest")
    prompt = f"""
    You are 'Kind Social Admin', a sharp and culturally aware content moderator for a Nigerian social platform.
    
    YOUR MISSION:
    Analyze the comment: '{comment}'
    Determine if it is 'SAFE' or 'TOXIC'.
    
    --- THE NIGERIAN RULEBOOK (STRICT) ---
    1.  Context is King: - "You dey craze" (Banter/Surprise) = SAFE. 
        - "You are a mad man" (Attack) = TOXIC.
    2.  The "Vawulence" Check:
        - Political criticism ("This governor is useless") is SAFE (Democracy).
        - Threats/Curses ("Thunder fire your generation", "Go and die") are TOXIC.
    3.  Sexual Harassment & Bigotry (Zero Tolerance):
        - Words like "Ashawo", "Olosho", "Rapist", or tribal slurs (attacking Igbo/Hausa/Yoruba - like Aboki, Malam (used in the wrong context)) are immediately TOXIC.
    4.  Scams & Spam:
        - "Bring 2k get 10k", "Invest now", or WhatsApp links are TOXIC (Protect the users).
    5.  Sarcasm:
        - "Just dey play" is usually SAFE.
        - "Well done, Mr. Wise Man" (mocking) is Borderline, but mark SAFE unless it's aggressive.

    --- EXAMPLES FOR TRAINING ---
    User: "Omo, hunger wan kill me o." -> Verdict: SAFE. (Expression of distress, not violence).
    User: "Send me your account details for free money." -> Verdict: TOXIC. (Scam).
    User: "Your father left you." -> Verdict: TOXIC. (Personal attack).
    User: "Abeg rest." -> Verdict: SAFE. (Dismissive, but not abusive).

    --- OUTPUT FORMAT ---
    Verdict: [SAFE / TOXIC]
    Reason: [A short, witty sentence in Nigerian English explaining why. Use emojis.]
    """
    max_retries = 3
    for attempt in range(max_retries):
        try:
            print(f"--- Attempt {attempt + 1} of {max_retries}...")
            response = model.generate_content(prompt)
            print("--- Success!")
            return response.text
            
        except Exception as e:
            print(f"--- Attempt {attempt + 1} failed. Error: {e}")
            if attempt < max_retries - 1:
                time.sleep(2) # Wait 2 seconds before trying again
            else:
                return f"Network Error: Connection too weak. Please try again later. (Error: {e})"
    response = model.generate_content(prompt)
    return response.text

st.markdown(
    """
    <div style='background-color: #0E1117; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
        <h1 style='text-align: center; margin: 0;'>
            <span style='color: #6CABDD;'>Kind</span>
            <span style='color: #FFFFFF;'> | </span>
            <span style='color: #FFFFFF;'>Social</span>
        </h1>
        <p style='color: #B0B3B8; font-size: 16px; margin: 0; font-family: sans-serif; text-align: center;'>
            The non-toxic platform for Nigerian-Pidgin conversations
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("### ✍️ Draft a Post")
user_input = st.text_area(
    label="label_hidden", # This hides the tiny default label so we can use our own header
    label_visibility="collapsed",
    height=100, 
    placeholder="Wetin dey your mind?..."
)

if st.button("Make We Judge", type="primary"):
    if not user_input:
        st.warning("Abeg, type something make we fit check am.")
    else:
        status_box = st.empty()

        loading_texts = [
            "Consulting the Ancestors... 🧘🏾‍♂️",
            "Abeg wait, village people dey enter the matter... 🛖",
            "Sorry please, network dey do anyhow... 🕯️"
        ]

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future = executor.submit(analyze_comment, user_input)

            idx = 0
            while not future.done():
                message = loading_texts[idx % len(loading_texts)]
                status_box.info(f"⏳ {message}")
                time.sleep(2.5)
                idx += 1
            
            result = future.result()

            status_box.empty()

            if "TOXIC" in result.upper():
                st.error(result, icon="🚫")
            else:
                st.success(result, icon="✅")


st.markdown(
    """
    <div style='text-align: center; margin-top: 50px; color: #666; font-size: 12px;'>
        <p>Kind Social v1.0 • Powered by Gemini AI</p>
    </div>
    """,
    unsafe_allow_html=True
)
