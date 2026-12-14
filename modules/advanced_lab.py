import streamlit as st
from utils.llm import ask_gemini

def show():
    st.header("🧠 Advanced Prompt Lab")
    technique = st.selectbox("Technique", [
        "Step-by-step", "Chain-of-Thought", "Self-Consistency",
        "ReAct", "Prompt Optimization", "Iterative Refinement"])
    task = st.text_area("Mee task / prompt")

    if st.button("🚀 Run", type="primary"):
        if not task.strip():
            st.warning("Task enter cheyandi")
            return

        with st.spinner("Generating..."):
            if technique == "Step-by-step":
                result = ask_gemini(f"Solve step by step:\n{task}")
            elif technique == "Chain-of-Thought":
                result = ask_gemini(f"Give a short explanation of the key reasoning steps, then the final answer:\n{task}")
            elif technique == "Self-Consistency":
                answers = [ask_gemini(task) for _ in range(3)]
                result = ask_gemini(f"Question: {task}\nAnswers: {answers}\nPick the most consistent answer.")
            elif technique == "ReAct":
                result = ask_gemini(f"Use the format Thought, Action, Observation, Final Answer. You have no real tools, so mark actions as simulated.\nTask: {task}")
            elif technique == "Prompt Optimization":
                better = ask_gemini(f"Rewrite this prompt to be clear and specific. Return only the prompt:\n{task}")
                st.code(better, language=None)
                result = ask_gemini(better)
            else:
                first = ask_gemini(task)
                st.subheader("First draft")
                st.write(first)
                result = ask_gemini(f"Task: {task}\nDraft: {first}\nFind weaknesses and return only an improved answer.")

        st.subheader("Result")
        st.write(result)