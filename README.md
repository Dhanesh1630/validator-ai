# 💡 Idea Validator Agent

An AI-powered agent built with **LangChain** and **Streamlit** that evaluates startup or project ideas and provides structured feedback.

## Features

- Analyzes idea strengths, weaknesses, and market opportunity
- Provides actionable suggestions and a final verdict
- Clean Streamlit UI for easy interaction

## Project Structure

```
idea-validator-agent/
│
├── app.py               # Main Streamlit application and UI layout
├── agent.py             # LangChain logic, model initialization, and prompts
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```

## Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/your-username/idea-validator-agent.git
   cd idea-validator-agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your OpenAI API key**

   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

## Usage

1. Open the app in your browser (default: `http://localhost:8501`)
2. Enter your idea in the text box
3. Click **Validate Idea**
4. Review the structured AI feedback

## Tech Stack

- [Streamlit](https://streamlit.io/) – UI framework
- [LangChain](https://www.langchain.com/) – LLM orchestration
- [OpenAI GPT-4o](https://openai.com/) – Language model
