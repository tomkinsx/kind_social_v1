# Kind Social v1.2 

**The Non-Toxic Social Platform for Nigerian Conversations.**

🔗 **Live Demo:** https://kindsocial.streamlit.app/

## The Problem
Social Media is full of toxicity, but standard AI models often fail to understand **Nigerian Pidgin** context.

* *"You dey craze"* might be friendly banter between friends. 🤝
* *"Thunder fire you"* is definitely a curse. ⚡

**Kind Social** bridges this gap. It is a social media simulator powered by an AI that understands the nuance of "Wetin dey sup" vs "Wetin dey worry you."

## 🚀 What's New in v1.2?
We have moved from a simple SQLite database to a PostgreSQL to deal with Streamlit's ephemeral system that causes SQLite data to after shutting down:

* **📱 Social Feed UI:** A realistic feed featuring mock personas like *Chinedu FX*, *Sade Explorer*, and *Chef Nneka*.
* **🛡️ Toxicity Filter:** Context-aware AI (Gemini Flash) that detects insults, sarcasm, and "Agbero" (street) language.
* **🗄️ Neon Database:** Automatically logs user inputs and AI predictions to build a dataset for future fine-tuning.

## 🛠️ Tech Stack
* **Frontend:** Streamlit (Python)
* **AI Engine:** Google Gemini API
* **Database:** NeonDB (Free Tier)
* **Data Handling:** Pandas (For Admin CSV Export)

## 💻 How to Run Locally

1.  **Clone the Repo**
    ```bash
    git clone [https://github.com/tomkinsx/kind_social_v1.git](https://github.com/tomkinsx/kind_social_v1.git)
    cd kind_social_v1
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment Variables**
    Create a `.env` file in the root folder and add your secrets:
    ```ini
    GOOGLE_API_KEY=your_gemini_key_here
    ADMIN_PASSWORD=your_secret_password_here
    DATABASE_URL=your_secret_password_here
    ```

4.  **Run the App**
    ```bash
    streamlit run kind_social_app_1.py
    ```

## 🕵🏾‍♂️ Accessing the Admin Panel
The Admin Dashboard is hidden from regular users. To access it:
1.  Add `/?mode=superuser` to the end of your URL (e.g., `http://localhost:8501/?mode=superuser`).
2.  Enter the **Admin Password** defined in your `.env` file.
3.  View logs or download the dataset as CSV.

## 🔮 Roadmap (v2.0)
* **Custom Model:** Fine-tuning DistilBERT on the collected SQLite dataset.
* **Offline Mode:** Removing dependency on the Gemini API.
* **User Interaction:** Enabling real Likes and Comments on the feed.

---
*Built by Uwais Abdulsalam.*