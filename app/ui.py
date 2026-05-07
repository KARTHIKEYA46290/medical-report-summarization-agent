import streamlit as st
import requests
import json
from datetime import datetime
import time

# ------------------ ENTITY PARSER ------------------
def parse_entities(text):
    sections = {
        "symptoms": [],
        "diagnosis": [],
        "treatment": []
    }

    current = None

    for line in text.split("\n"):
        line = line.strip()

        if line.lower().startswith("symptoms"):
            current = "symptoms"
        elif line.lower().startswith("diagnosis"):
            current = "diagnosis"
        elif line.lower().startswith("treatment"):
            current = "treatment"
        elif line.startswith("-") and current:
            sections[current].append(line[1:].strip())

    return sections


# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Medical Report Summarizer",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Medical Report Summarizer")
st.divider()

# ------------------ SESSION STATE ------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "sample_text" not in st.session_state:
    st.session_state.sample_text = ""

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "last_entities" not in st.session_state:
    st.session_state.last_entities = ""


# ------------------ BUTTONS ------------------
col_btn1, col_btn2 = st.columns(2)

with col_btn1:
    if st.button("📄 Load Sample Report"):
        st.session_state.sample_text = """The patient is a 45-year-old male with chest pain and elevated troponin levels."""

with col_btn2:
    if st.button("🧹 Clear History"):
        st.session_state.history = []


# ------------------ INPUT ------------------
text = st.text_area(
    "Enter Medical Report",
    value=st.session_state.sample_text,
    height=200
)

st.caption(f"Characters: {len(text)}")


# ------------------ MAIN ACTION ------------------
if st.button("🚀 Summarize"):

    if not text.strip():
        st.warning("Please enter a medical report.")
    else:
        with st.spinner("Analyzing medical report..."):

            try:
                start = time.time()

                response = requests.post(
                    "http://127.0.0.1:8000/summarize",
                    json={"text": text}
                )

                end = time.time()

                if response.status_code != 200:
                    st.error("API Error. Please check backend.")
                else:
                    data = response.json()
                    summary = data.get("summary", {})
                    entities = data.get("entities", "")

                    # SAVE TO SESSION STATE
                    st.session_state.last_result = summary
                    st.session_state.last_entities = entities

                    # SAVE HISTORY
                    st.session_state.history.append({
                        "time": datetime.now().strftime("%H:%M:%S"),
                        "input": text,
                        "summary": summary.get("summary", "")
                    })

            except:
                st.error("⚠️ API not running. Please start FastAPI server.")


# ------------------ DISPLAY OUTPUT (PERSISTENT) ------------------
if st.session_state.last_result:

    summary = st.session_state.last_result
    entities = st.session_state.last_entities

    st.divider()

    # ------------------ SUMMARY ------------------
    st.markdown("### 🧾 Summary")
    st.markdown(f"""
    <div style="background-color:#1e3a2f;padding:15px;border-radius:10px;">
    {summary.get("summary", "")}
    </div>
    """, unsafe_allow_html=True)

    # ------------------ ENTITIES (PREMIUM CARDS) ------------------
    st.markdown("### 🧬 Extracted Entities")

    parsed_entities = parse_entities(entities)

    col1, col2, col3 = st.columns(3)

    def render_card(title, items, color):
        content = "<br>".join([f"• {item}" for item in items]) if items else "No data"
        st.markdown(f"""
        <div style="
            background-color:{color};
            padding:15px;
            border-radius:12px;
            min-height:140px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.2);
        ">
            <h4 style="margin-bottom:10px;">{title}</h4>
            <p style="margin:0;">{content}</p>
        </div>
        """, unsafe_allow_html=True)

    with col1:
        render_card("🩺 Symptoms", parsed_entities["symptoms"], "#1e3a5f")

    with col2:
        render_card("🧠 Diagnosis", parsed_entities["diagnosis"], "#3a1e5f")

    with col3:
        render_card("💊 Treatment", parsed_entities["treatment"], "#5f3a1e")

    # ------------------ FINDINGS + FOLLOWUPS ------------------
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔍 Key Findings")
        for f in summary.get("findings", []):
            st.markdown(f"- {f}")

    with col2:
        st.markdown("### 📌 Suggested Follow-ups")
        for f in summary.get("followups", []):
            st.markdown(f"- {f}")

    # ------------------ PROCESS TIME ------------------
    st.caption("⏱ Process completed")

    # ------------------ DOWNLOAD ------------------
    st.download_button(
        label="⬇️ Download JSON",
        data=json.dumps(summary, indent=2),
        file_name="summary.json",
        mime="application/json"
    )


# ------------------ HISTORY ------------------
st.divider()
st.subheader("📜 History")

if st.session_state.history:
    for item in reversed(st.session_state.history[-5:]):
        st.markdown(f"**⏱ {item['time']}**")
        st.caption(item["input"][:100] + "...")

        st.markdown(f"""
        <div style="background-color:#1e3a2f;padding:10px;border-radius:8px;">
        {item["summary"]}
        </div>
        """, unsafe_allow_html=True)
else:
    st.caption("No history yet.")


# ------------------ FOOTER ------------------
st.markdown("---")
st.caption("Built with ❤️ using LangGraph + Groq + FastAPI")