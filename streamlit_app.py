import json
import os
import pandas as pd
import requests
import streamlit as st
import streamlit.components.v1 as components

GOOGLE_SHEETS_IMPORT_ERROR = None

st.markdown(
    """
    <style>
    .stApp {
        background: #000000 !important;
    }

    .block-container {
        background: #000000 !important;
        color: #ffffff !important;
    }

    .vision-footer {
        position: fixed;
        right: 20px;
        bottom: 10px;
        z-index: 1000;
        font-size: 0.95rem;
        font-style: italic;
        font-weight: 500;
        color: #f1f5f9;
        background: rgba(15,23,42,0.95);
        padding: 8px 12px;
        border-radius: 10px;
        box-shadow: 0 6px 18px rgba(2,6,23,0.6);
    }
    </style>
    <div class="vision-footer">MORNING STAR 🌟 : MOVING 🚶 TOGETHER 🤝</div>
    """,
    unsafe_allow_html=True,
)
st.set_page_config(page_title="💫Ⓜ︎Ⓞ︎Ⓡ︎Ⓝ︎Ⓘ︎Ⓝ︎Ⓖ︎ Ⓢ︎Ⓣ︎Ⓐ︎Ⓡ︎💫", page_icon="✨")

st.title("💫Ⓜ︎Ⓞ︎Ⓡ︎Ⓝ︎Ⓘ︎Ⓝ︎Ⓖ︎ Ⓢ︎Ⓣ︎Ⓐ︎Ⓡ︎💫")
st.write("Welcome to your Morning Star ERP system dashboard.")


def parse_credentials(uploaded_file):
    if uploaded_file is None:
        return None
    try:
        return json.loads(uploaded_file.read().decode("utf-8"))
    except Exception as exc:
        st.error(f"Could not parse uploaded credentials JSON: {exc}")
        return None


# Animated refresh banner styles
st.markdown(
    """
    <style>
    .refresh-banner {
        position: fixed;
        left: 50%;
        transform: translateX(-50%);
        top: 12px;
        background: rgba(2,6,23,0.95);
        color: #fff;
        padding: 12px 22px;
        border-radius: 999px;
        font-style: normal;
        font-size: 1.8rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        box-shadow: 0 8px 24px rgba(0,0,0,0.5);
        z-index: 2000;
        animation: pulse 1.6s ease-in-out infinite;
    }

    .right-toolbar {
        position: fixed !important;
        top: 88px !important;
        right: 18px !important;
        z-index: 2147483647 !important;
        display: flex !important;
        align-items: center !important;
        gap: 8px !important;
        padding: 10px 12px !important;
        pointer-events: auto !important;
        background: rgba(15, 23, 42, 0.94) !important;
        border-radius: 999px !important;
        box-shadow: 0 16px 40px rgba(0,0,0,0.55) !important;
        flex-wrap: wrap !important;
        justify-content: flex-end !important;
        min-width: 260px !important;
        max-width: min(90vw, 420px) !important;
    }

    .right-tabs {
        display: flex !important;
        gap: 8px !important;
        flex-wrap: wrap !important;
        justify-content: flex-end !important;
        min-width: 0 !important;
    }

    .right-tab-button {
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        padding: 8px 12px !important;
        border-radius: 999px !important;
        background: rgba(255,255,255,0.08) !important;
        color: #fff !important;
        font-size: 0.88rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.06em !important;
        text-decoration: none !important;
        border: 1px solid rgba(255,255,255,0.16) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.18) !important;
        white-space: nowrap !important;
        min-width: 72px !important;
    }

    .right-tab-button.active {
        background: rgba(255,255,255,0.18) !important;
        border-color: rgba(255,255,255,0.28) !important;
    }

    .settings-pill {
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        width: 42px !important;
        height: 42px !important;
        border-radius: 50% !important;
        background: rgba(255,255,255,0.08) !important;
        color: #fff !important;
        font-size: 1.3rem !important;
        text-decoration: none !important;
        border: 1px solid rgba(255,255,255,0.16) !important;
        box-shadow: 0 4px 16px rgba(0,0,0,0.2) !important;
        flex-shrink: 0 !important;
    }

    .refresh-banner {
        position: fixed;
        left: 50%;
        top: 88px;
        transform: translateX(-50%);
        background: rgba(2,6,23,0.95);
        color: #fff;
        padding: 14px 28px;
        border-radius: 999px;
        font-style: normal;
        font-size: 1.9rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        box-shadow: 0 10px 28px rgba(0,0,0,0.6);
        z-index: 2000;
        animation: pulse 1.6s ease-in-out infinite;
    }

    @keyframes pulse {
        0% { transform: translateX(-50%) scale(0.98); opacity: 0.8 }
        50% { transform: translateX(-50%) scale(1.03); opacity: 1 }
        100% { transform: translateX(-50%) scale(0.98); opacity: 0.8 }
    }

    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.12; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)



st.markdown(
    """
    <div class="right-toolbar">
      <div class="right-tabs">
        <a class="right-tab-button active" href="#">Contacts</a>
        <a class="right-tab-button" href="#">Members</a>
        <a class="right-tab-button" href="#">Table</a>
        <a class="right-tab-button" href="#">Vision-Star</a>
      </div>
      <a class="settings-pill" href="#">⋮</a>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("💫Ⓜ︎Ⓞ︎Ⓡ︎Ⓝ︎Ⓘ︎Ⓝ︎Ⓖ︎ Ⓢ︎Ⓣ︎Ⓐ︎Ⓡ︎💫")
    st.header("Sheet Actions")

    apps_script_url = st.text_input(
        "Apps Script deployment URL",
        value=os.getenv("APPS_SCRIPT_URL", ""),
        placeholder="https://script.google.com/macros/s/.../exec",
    )

    st.subheader("Send Record")
    name = st.text_input("Customer / Name", placeholder="Enter name")
    month = st.text_input("Month", placeholder="e.g. July")
    amount = st.number_input("Amount", min_value=0.0, step=1.0, format="%.2f")

    if st.button("Send to Apps Script", use_container_width=True):
        if not apps_script_url:
            st.error("Please provide your Apps Script deployment URL.")
        else:
            payload = {
                "name": name,
                "month": month,
                "amount": amount,
            }
            try:
                response = requests.post(apps_script_url, json=payload, timeout=15)
                response.raise_for_status()
                data = response.json()
                if data.get("status") == "ok":
                    st.success("Saved to sheet through Apps Script.")
                    st.json(data)
                else:
                    st.error(f"Apps Script error: {data}")
            except Exception as exc:
                st.error(f"Apps Script request failed: {exc}")

    st.markdown("---")
    if st.button("Refresh table"):
        st.session_state["reload_table"] = True

# If a refresh has been requested, show an animated typing banner with the system name
if st.session_state.get("reload_table"):
    # HTML+JS types the name word-by-word, then shows full phrase briefly and disappears
    typing_html = """
    <div id="ms-typing" style="display:flex;justify-content:center;">
      <div class="refresh-banner" id="ms-banner"></div>
    </div>
    <script>
    const banner = document.getElementById('ms-banner');
    const phrase = "💫Ⓜ︎Ⓞ︎Ⓡ︎Ⓝ︎Ⓘ︎Ⓝ︎Ⓖ︎ Ⓢ︎Ⓣ︎Ⓐ︎Ⓡ︎💫";
    const words = phrase.split(' ');

    async function typeWord(word, el){
        for(let i=0;i<word.length;i++){
            el.textContent += word[i];
            await new Promise(r=>setTimeout(r,50));
        }
    }
    async function deleteWord(el){
        while(el.textContent.length>0){
            el.textContent = el.textContent.slice(0,-1);
            await new Promise(r=>setTimeout(r,24));
        }
    }

    (async function(){
        for(let w=0; w<words.length; w++){
            await typeWord(words[w], banner);
            await new Promise(r=>setTimeout(r,520));
            await deleteWord(banner);
            await new Promise(r=>setTimeout(r,180));
        }
        banner.textContent = phrase;
        await new Promise(r=>setTimeout(r,1000));
        banner.style.transition = 'opacity 400ms ease';
        banner.style.opacity = '0';
    })();
    </script>
    """
    components.html(typing_html, height=140)
    st.session_state["reload_table"] = False

st.markdown("---")

st.header("Name / Month / Amount")
summary_data = pd.DataFrame(
    [
        {"name": "Client A", "month": "January", "amount": 1200.00},
        {"name": "Client B", "month": "February", "amount": 1800.00},
        {"name": "Client C", "month": "March", "amount": 950.00},
    ],
    columns=["name", "month", "amount"],
)
st.dataframe(
    summary_data,
    use_container_width=True,
    hide_index=True,
    column_config={
        "amount": st.column_config.NumberColumn("Amount", format="USD %.2f"),
    },
)
st.markdown("---")

# Append-only mode: the Google Sheet is the authoritative database.
# We intentionally do not load or recall records here; data is appended
# to the configured spreadsheet and should be viewed/queried directly
# from Google Sheets when needed.
st.info(
    "Append-only mode: records you send are written to the configured "
    "Google Sheet and the sheet acts as the primary database. This app will not "
    "automatically load or recall entries. To review data, open the sheet in Google Sheets."
)
configured_url = os.getenv("GOOGLE_SPREADSHEET_URL", "")
if configured_url:
    st.markdown(f"[Open configured sheet in Google Sheets]({configured_url})")

st.info(
    "To connect to Google Sheets, place your service-account JSON file somewhere on this machine "
    "and set GOOGLE_APPLICATION_CREDENTIALS to its full path. Then share the target sheet with the service account email."
)

st.markdown("---")
