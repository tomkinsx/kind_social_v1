# Kind Social v1.0

**The Non-Toxic Social Platform for Nigerian Conversations.**

Streamlit app (https://kindsocial.streamlit.app/)

## The Problem

Social Media is full of toxicity. Standard AI models often find it difficult to distinguish between a banter in Pigdin (Nigerian English spoken with a mix of indigeneous languages) and a toxic statement because Pidgin deals with context. "You dey craze" may be a friendly banter and "Thunder fire you" may be toxic. 

## Key Features (v1.0)

* **Context-aware AI:** Trained (via prompting) to understand Nigerian Pidgin and cultural context 
* **Smart Verdicts:** Classifies post as "SAFE" or "TOXIC" with reasons in Pidgin.
* **Clean UI:** Minimalist "Dark Mode" interface with a focus on usability.

## Tech Stack

* **Frontend:** Streamlit
* **Engine:** Google Gemini API (Flash Model)
* **Language(s):** Python 3.10+

## 💻 How to Run Locally

1.  **Clone the Repo**
    ```bash
    git clone [https://github.com/tomkinsx/kind-social-v1.git](https://github.com/tomkinsx/kind-social-v1.git)
    cd kind-social-v1
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Key**
    * Create a `.env` file in the root folder.
    * Add your Gemini Key: `GEMINI_API_KEY=your_key_here`

4.  **Run the App**
    ```bash
    streamlit run kind_social_app_1.py
    ```

## 🤝 Contributing
This is **Version 1.0**.
Upcoming features for V1.1 include:
* SQLite Database Integration 🗄️
* Admin Dashboard 📊
* Bot Simulation Mode 🤖