import sys
import streamlit as st
from streamlit import runtime
from streamlit.web import cli

# ▶ button nokkina Streamlit lo open avvadaniki
if __name__ == "__main__" and not runtime.exists():
    sys.argv = ["streamlit", "run", __file__]
    sys.exit(cli.main())

from utils.llm import ask_gemini

st.set_page_config(page_title="Prompt Playground", page_icon="🤖")

st.markdown("""
<div style="background:linear-gradient(90deg,#6a11cb,#2575fc);
            padding:25px;border-radius:15px;text-align:center;">
    <h1 style="color:white;">🤖 AI Prompt Engineering Playground ✨</h1>
    <p style="color:#ffe66d;font-size:18px;">Write • Test • Improve your prompts</p>
</div>
""", unsafe_allow_html=True)

robot = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400">
<rect width="600" height="400" rx="25" fill="#fff3b0"/>
<line x1="220" y1="90" x2="190" y2="40" stroke="#333" stroke-width="6"/>
<circle cx="188" cy="36" r="15" fill="#ff5252"/>
<rect x="120" y="90" width="220" height="170" rx="55" fill="#4fc3f7" stroke="#333" stroke-width="6"/>
<circle cx="185" cy="155" r="42" fill="white" stroke="#333" stroke-width="5"/>
<circle cx="280" cy="155" r="28" fill="white" stroke="#333" stroke-width="5"/>
<circle cx="198" cy="165" r="16" fill="#222"/>
<circle cx="272" cy="150" r="9" fill="#222"/>
<path d="M170 210 Q230 265 295 205 Z" fill="#7b1f3a" stroke="#333" stroke-width="5"/>
<path d="M225 232 Q235 280 262 250 L258 225 Z" fill="#ff8a9a" stroke="#333" stroke-width="4"/>
<rect x="160" y="270" width="140" height="90" rx="25" fill="#ab47bc" stroke="#333" stroke-width="6"/>
<circle cx="230" cy="315" r="18" fill="#ffe66d"/>
<path d="M160 295 Q90 290 80 230" stroke="#333" stroke-width="14" fill="none" stroke-linecap="round"/>
<path d="M300 295 Q370 320 390 270" stroke="#333" stroke-width="14" fill="none" stroke-linecap="round"/>
<text x="45" y="225" font-size="60">☕</text>
<ellipse cx="465" cy="110" rx="115" ry="65" fill="white" stroke="#333" stroke-width="5"/>
<path d="M390 158 L345 195 L425 172 Z" fill="white" stroke="#333" stroke-width="4"/>
<text x="465" y="105" font-size="24" text-anchor="middle" fill="#333">Prompt ivvu</text>
<text x="465" y="138" font-size="24" text-anchor="middle" fill="#333">Boss! 😜</text>
<text x="430" y="320" font-size="70">💡</text>
</svg>"""

left, middle, right = st.columns([1, 2, 1])
middle.image(robot, width="stretch")

from modules import basic_lab, advanced_lab, structured_output, document_assistant, security_tester

pages = {
    "Basic Playground": basic_lab,
    "Advanced Lab": advanced_lab,
    "Structured Output": structured_output,
    "RAG Assistant": document_assistant,
    "Security Tester": security_tester,
}
page = st.sidebar.radio("📚 Modules", list(pages))
pages[page].show()