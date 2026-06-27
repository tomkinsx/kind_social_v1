import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import database
import time
import concurrent.futures

def format_count(num):
    if num >= 1_000_000:
       return f"{num/1_000_000:.1f}M".replace('.0', "")
    elif num >= 1_000:
        return f"{num/1_000:.1f}K".replace('.0', "")
    else:
        return str(num)


posts = [
{"name": "Chef Nneka", "handle": "@nneka_cooks", "time": "15m", "text": "Jollof rice without plantain is like HTML without CSS. Ugly. 🍛", "avatar": "👩🏾‍🍳", "likes":1000, "shares":50},
{"name": "Chinedu FX", "handle": "@chinedu_codes", "time": "30m", "text": "Just deployed my first app using Streamlit and Gemini AI! Feeling like a true Naija tech boss! 💻🚀", "avatar": "👨🏾‍💻", "likes":1500, "shares":20},
{"name": "Aisha Ibrahim", "handle": "@aisha_verses", "time": "1h", "text": "In the heart of Lagos, dreams take flight, under the moon's gentle light. 🌙✨ #NaijaNights", "avatar": "👩🏾‍🎤", "likes":400, "shares":20},
{"name": "Tunde Bolaji", "handle": "@tunde_laughs", "time": "2h", "text": "Why did the jollof rice go to therapy? Because it couldn't handle the 'beef' with the stew! 😂🍲", "avatar": "👨🏾‍🎤", "likes":10000, "shares":2374},
{"name": "Sade Explorer", "handle": "@sade_explores", "time": "3h", "text": "From the bustling streets of Lagos to the serene beaches of Calabar, Nigeria is a treasure trove of beauty. 🌍🇳🇬 #Wanderlust", "avatar": "👩🏾‍✈️", "likes":30465, "shares":3538},
]

st.set_page_config(page_title="Kind Social V1.2", page_icon="😉")

if 'last_user_input' not in st.session_state:
    st.session_state['last_user_input'] = ""

if 'last_prediction' not in st.session_state:
    st.session_state['last_prediction'] = None

if 'show_feedback' not in st.session_state:
    st.session_state['show_feedback'] = False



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
    max_retries = 1
    for attempt in range(max_retries):
        try:
            print(f"--- Attempt {attempt + 1} of {max_retries}...")
            response = model.generate_content(prompt)
            print("--- Success!")
            return response.text
            
        except Exception as e:
            print(f"--- Attempt {attempt + 1} failed. Error: {e}")
            if attempt < max_retries - 1:
                time.sleep(1) 
            else:
                return f"Network Error: Connection too weak. Please try again later. (Error: {e})"
    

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
    label="label_hidden",
    label_visibility="collapsed",
    height=100, 
    placeholder="Wetin dey your mind?...",
    max_chars=200
)

if st.button("Make We Judge", type="primary"):
    if not user_input:
        st.warning("Abeg, type something make we fit check am.")
    else:
        status_box = st.empty()

        loading_texts = [
            "Loading.",
            "Loading..",
            "Loading...",
        ]

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future = executor.submit(analyze_comment, user_input)

            idx = 0
            while not future.done():
                message = loading_texts[idx % len(loading_texts)]
                status_box.info(f"⏳ {message}")
                time.sleep(0.1)
                idx += 1
            
            result = future.result()

            st.session_state['last_user_input'] = user_input
            st.session_state['last_prediction'] = result
            st.session_state['show_feedback'] = True

            status_box.empty()

            if "TOXIC" in result.upper():
                st.error(result, icon="🚫")
            else:
                st.success(result, icon="✅")

if st.session_state['show_feedback']:
    st.write("---")
    st.markdown("Was this judgment correct?")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("E correct"):
            database.insert_feedback(st.session_state['last_user_input'], 
                st.session_state['last_prediction'], 
                True)
            st.toast("Thanks for your feedback!", icon="✅")

            st.session_state['show_feedback'] = False
            st.rerun()

    with col2:
        if st.button("E wrong"):
            database.insert_feedback(st.session_state['last_user_input'], 
                st.session_state['last_prediction'], 
                False)
            st.toast("Sorry for the wrong feedback!", icon="❌")

            st.session_state['show_feedback'] = False
            st.rerun()
st.markdown("---")
st.subheader("Recent posts for Kind Social")

for post in posts:
    with st.container(border=True):
        col1, col2 = st.columns([1,6])
        with col1:
            st.markdown(f"<h1 style='text-align: center; margin: 0;'>{post['avatar']}</h1>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"**{post['name']}** <span style='color:gray; font-size:14px;'> • {post['time']}</span>", unsafe_allow_html=True)
            st.write(post['text'])
            st.caption(f"❤️ {format_count(post['likes'])} &nbsp;&nbsp; 🔁 {format_count(post['shares'])} &nbsp;&nbsp; 💬 Reply", unsafe_allow_html=True)

query_params = st.query_params
if "mode"  in query_params and query_params["mode"] == "superuser":
    with st.sidebar:
        st.header("🔐 Admin Panel - Recent Logs")
        admin_pass = st.text_input("Enter Admin Password", type="password")
        correct_password = os.getenv("ADMIN_PASSWORD")

        if correct_password and admin_pass == correct_password:
            st.success("Access Granted! Welcome, Admin.")
    
            if st.checkbox("Show Recent Logs"):
                st.write("Recent Feedback:")
                logs = database.fetch_recent_logs()

                if logs:
                    import pandas as pd
                    df = pd.DataFrame(logs, columns=["ID", "User Input", "Prediction", "Is_correct?", "Timestamp"])
                    st.dataframe(df)
                else:
                    st.info("No data available yet.")

            if st.button("Download CSV"):
                all_logs = database.fetch_all_logs()

                import pandas as pd
                df = pd.DataFrame(all_logs, columns=["ID", "User Input", "Prediction", "Is_correct?", "Timestamp"])
                csv = df.to_csv(index=False).encode('utf-8')

                st.download_button(
                    label="Download",
                    data=csv,
                    file_name = "kind_social_feedback_logs.csv",
                    mime="text/csv"
                )


st.markdown(
    """
    <div style='text-align: center; margin-top: 50px; color: #666; font-size: 12px;'>
        <p>Kind Social v1.2 • Powered by Gemini AI</p>
    </div>
    """,
    unsafe_allow_html=True
)
