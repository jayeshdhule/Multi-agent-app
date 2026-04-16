🤖 Multi-Agent AI Document Generator

A powerful multi-agent AI system that generates high-quality documents by orchestrating multiple specialized AI agents such as Researcher, Writer, and Editor.

Built using CrewAI, Streamlit, Ollama, and HuggingFace, this project demonstrates how multiple AI agents can collaborate to produce structured and refined content.

🚀 Features
🧠 Multi-agent collaboration (Researcher, Writer, Editor, etc.)
🔄 Dynamic agent creation via UI
🧩 Custom workflow orchestration
🖥️ Interactive web interface using Streamlit
⚡ Support for both:
Local models (Ollama)
Cloud models (HuggingFace)
🔐 Secure API key management using .env
🏗️ Tech Stack
Python 3.11
CrewAI – Multi-agent orchestration
Streamlit – Web UI
Ollama – Local LLMs
HuggingFace – Cloud-based models
LangChain – Model integrations
📂 Project Structure
multi-agent-app/
│
├── multi-agent-app.py   # Main Streamlit application
├── .env                 # API keys (not committed)
├── requirements.txt     # Dependencies (optional)
└── README.md
⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/multi-agent-ai.git
cd multi-agent-ai
2️⃣ Create Virtual Environment
Option A: Using venv (Recommended)
python -m venv venv
venv\Scripts\activate   # Windows
Option B: Using Conda
conda create -n multiagent_env python=3.11
conda activate multiagent_env
3️⃣ Install Dependencies
pip install streamlit crewai crewai-tools langchain_community python-dotenv
4️⃣ Install Ollama (For Local Models)

Download and install from:

👉 https://ollama.com/download

Then run:

ollama serve
ollama pull llama3.2
ollama pull deepseek-r1
5️⃣ Setup Environment Variables

Create a .env file:

HUGGINGFACEHUB_API_TOKEN=your_token_here
▶️ Run the Application
streamlit run multi-agent-app.py

Open in browser:

http://localhost:8501
🧠 How It Works
User enters a topic
Adds multiple AI agents
Defines:
Role
Goal
Backstory
Task
Selects execution order (workflow)
Clicks Crew Kickoff
Agents collaborate and generate final content
👨‍💻 Example Workflow
Agent	Role	Task
Agent 1	Researcher	Gather information
Agent 2	Writer	Draft content
Agent 3	Editor	Refine and improve output
