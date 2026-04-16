# multi-agent-app.py
# Create a '.env' file in the same folder as this python file and store your API tokens and keys in this file

import streamlit as st
import os
from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from langchain_community.llms import HuggingFaceHub

load_dotenv(override=True)
HUGGINGFACEHUB_API_TOKEN = os.getenv('HUGGINGFACEHUB_API_TOKEN')

# Initialize session state variables
if 'agents' not in st.session_state:
    st.session_state.agents = []
if 'topic' not in st.session_state:
    st.session_state.topic = ""
if 'tasks' not in st.session_state:
    st.session_state.tasks = []
if 'process_flow' not in st.session_state:
    st.session_state.process_flow = []
if 'content_generated' not in st.session_state:
    st.session_state.content_generated = False
if 'generated_content' not in st.session_state:
    st.session_state.generated_content = ""

st.title("Generic Multi-Agent Document Generation ")

# Topic Input
st.session_state.topic = st.text_input("Enter the 'topic':")

# Add Agent Button
if st.button("Add Agent"):
    st.session_state.agents.append({})

# Agent Input Forms
for i, agent in enumerate(st.session_state.agents):
    st.subheader(f"Agent {i + 1}")
    agent['role'] = st.text_input(f"Role for Agent {i + 1}", key=f"role_{i}")
    agent['goal'] = st.text_area(f"Goal for Agent {i + 1}", key=f"goal_{i}")
    agent['backstory'] = st.text_area(f"Backstory for Agent {i + 1}", key=f"backstory_{i}")
    agent['task_description'] = st.text_area(f"Task Description for Agent {i + 1}", key=f"task_desc_{i}")
    agent['task_expected_output'] = st.text_input(f"Task Expected Output for Agent {i + 1}", key=f"task_exp_{i}")
    agent['llm_model'] = st.selectbox(
                                    f"LLM Model for Agent {i + 1}",
                                        ["ollama/llama3.2", 
                                        "ollama/llama3.2:1b", 
                                        "ollama/gemma:2b", 
                                        "ollama/mistral", 
                                        "ollama/deepseek-r1:1.5b", 
                                        "ollama/deepseek-r1:latest",
                                        "ollama/qwen:0.5b",
                                        "ollama/qwen:4b",
                                        "huggingface/Mistral-7B-Instruct-v0.3" 
                                        ], # Add more models here
                                    key=f"llm_{i}"
                                    )
    if st.button(f"Remove Agent {i + 1}", key=f"remove_agent_{i}"):
        del st.session_state.agents[i]
        
# Process Flow Definition
if st.session_state.agents:
    st.subheader("Define Process Flow")
    st.session_state.process_flow = st.multiselect(
        "Select Agent Order",
        [agent['role'] for agent in st.session_state.agents],
        default=[agent['role'] for agent in st.session_state.agents]
    )

# Crew Kickoff Button
if st.button("Crew Kickoff") and st.session_state.agents and st.session_state.process_flow:
    # Create Agents and Tasks
    crew_agents = []
    crew_tasks = []

    for agent_data in st.session_state.agents:
        
        llm_model = None
        if agent_data['llm_model'].startswith("ollama/"):
            llm_model = LLM(model=agent_data['llm_model'], base_url="http://localhost:11434")
        elif agent_data['llm_model'].startswith("huggingface/"):
            llm_model = LLM(
                        model="huggingface/Mistral-7B-Instruct-v0.3",
                        api_base="https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3", 
                        temperatur=0.7, 
                        api_key = HUGGINGFACEHUB_API_TOKEN
                    )
        else:
            st.error("Please check the model and environment variables.")
            st.stop()
            
        if llm_model:
            agent = Agent(
                role=agent_data['role'],
                goal=agent_data['goal'].format(topic=st.session_state.topic),
                backstory=agent_data['backstory'].format(topic=st.session_state.topic),
                llm=llm_model,
                allow_delegation=False,
                verbose=True,
            )
            crew_agents.append(agent)

            task = Task(
                description=agent_data['task_description'].format(topic=st.session_state.topic),
                expected_output=agent_data['task_expected_output'],
                agent=agent,
            )
            crew_tasks.append(task)

    # Organize tasks based on process flow
    ordered_tasks = []
    for role in st.session_state.process_flow:
        for task in crew_tasks:
            if task.agent.role == role:
                ordered_tasks.append(task)
                break

    # Create and Kickoff Crew
    crew = Crew(
        agents=crew_agents,
        tasks=ordered_tasks,
        verbose=True,
    )

    result = crew.kickoff()
    st.session_state.generated_content = result
    st.session_state.content_generated = True

# Display Generated Content
if st.session_state.content_generated:
    st.subheader("Generated Content:")
    st.write(st.session_state.generated_content)
