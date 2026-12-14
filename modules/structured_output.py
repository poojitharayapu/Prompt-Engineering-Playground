import json
import xml.etree.ElementTree as ET
import streamlit as st
from utils.llm import ask_gemini

def show():
    st.header("📋 Structured Output Generator")
    fmt = st.selectbox("Format", ["JSON", "Table", "List", "XML"])
    text = st.text_area("Mee text / task")
    schema = ""
    if fmt == "JSON":
        schema = st.text_input("Fields (schema)", placeholder="name, age, city")

    if st.button("🚀 Generate", type="primary"):
        if not text.strip():
            st.warning("Text enter cheyandi")
            return

        prompt = f"Return only {fmt} output, no explanation, no code fences.\n"
        if schema:
            prompt += f"Use a JSON object with exactly these keys: {schema}\n"
        prompt += f"Input: {text}"

        with st.spinner("Generating..."):
            result = ask_gemini(prompt)
        result = result.strip().removeprefix("```json").removeprefix("```xml").removeprefix("```").removesuffix("```").strip()

        if fmt == "JSON":
            st.code(result, language="json")
            try:
                data = json.loads(result)
                keys = [k.strip() for k in schema.split(",") if k.strip()]
                missing = [k for k in keys if k not in data]
                if missing:
                    st.error(f"Missing fields: {missing}")
                else:
                    st.success("✅ Valid JSON")
            except json.JSONDecodeError:
                st.error("❌ Invalid JSON")
        elif fmt == "XML":
            st.code(result, language="xml")
            try:
                ET.fromstring(result)
                st.success("✅ Valid XML")
            except ET.ParseError:
                st.error("❌ Invalid XML")
        else:
            st.markdown(result)