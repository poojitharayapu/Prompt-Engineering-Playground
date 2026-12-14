import streamlit as st
from utils.llm import ask_gemini

def show():
    st.header("🧩 Basic Prompt Playground")
    technique = st.radio("Technique", ["Zero-shot", "One-shot", "Few-shot"], horizontal=True)
    system = st.text_input("System Prompt", placeholder="Always answer in simple English")
    role = st.text_input("Role", placeholder="You are a review classifier")
    context = st.text_area("Context", placeholder="Online shopping reviews")
    task = st.text_area("Task", placeholder="Review: Delivery was very late")
    instructions = st.text_input("Instructions", placeholder="Reply Positive or Negative only")

    examples = ""
    if technique == "One-shot":
        examples = st.text_area("Example", placeholder="Review: Great phone -> Positive")
    elif technique == "Few-shot":
        examples = st.text_area("Examples", placeholder="Review: Great phone -> Positive\nReview: Bad battery -> Negative")

    if st.button("🚀 Generate", type="primary"):
        if not task.strip():
            st.warning("Task enter cheyandi")
            return

        prompt = f"Role: {role}\nContext: {context}\nInstructions: {instructions}\n"
        if examples.strip():
            prompt += f"Examples:\n{examples}\n"
        prompt += f"Task: {task}"

        st.subheader("Final Prompt")
        st.code(prompt, language=None)

        with st.spinner("Generating..."):
            answer = ask_gemini(prompt, system or None)
        st.subheader("Response")
        st.write(answer)