# AI Prompt Engineering Playground

A Streamlit app to practise and test prompting techniques using the Gemini API.

## Modules
- **Basic Playground:** system prompt, role, context, zero/one/few-shot
- **Advanced Lab:** step-by-step, reasoning explanation, self-consistency, simulated ReAct, optimization, refinement
- **Structured Output:** JSON, table, list, XML with validation
- **RAG Assistant:** PDF question answering with page citations
- **Security Tester:** prompt injection demo with input and output checks

## Tech Stack
Python, Streamlit, Gemini API, Sentence Transformers, FAISS, PyPDF

## Run Locally
1. `pip install -r requirements.txt`
2. Create a `.env` file with `GEMINI_API_KEY=your_key`
3. `streamlit run app.py`