# Agentic AI Systems using Phidata and Groq

This repository contains a collection of AI agent-based systems built using Phidata and Groq. Each project explores a different aspect of agent design, including basic agents, tool integration, multi-agent collaboration, and pipeline-based analysis.

## Overview

The goal of this repository is to demonstrate how intelligent systems can be built using agent architectures. The projects range from simple single-agent setups to more complex multi-agent workflows.

The focus is on:

* Understanding agent design
* Integrating external tools
* Managing multi-agent coordination
* Building structured AI pipelines

## Tech Stack

* Python
* Phidata (Agent Framework)
* Groq API (LLaMA 3.3 70B)
* yFinance (for stock data)
* dotenv (environment management)

## Installation

Install dependencies:

pip install phidata groq yfinance python-dotenv

## Environment Setup

Create a `.env` file in the root directory:

GROQ_API_KEY=your_api_key_here

---

## Projects Included

### 1. Basic AI Agent

A simple agent that generates responses using the Groq model.

**File:** `phi_data.py`

**Purpose:**
To understand the fundamentals of initializing and running an AI agent.

---

### 2. AI Stock Analyst

An agent that retrieves and analyzes stock data using external tools.

**File:** `groq_agent1.py`

**Features:**

* Fetches stock prices
* Retrieves analyst recommendations
* Compares company fundamentals
* Uses a custom function for symbol lookup

**Example Task:**
Compare analyst recommendations and fundamentals for Amazon and Google.

---

### 3. Multi-Agent Stock System

A system where multiple agents collaborate to perform financial analysis.

**File:** `groq_multi_agent.py`

**Agents:**

* Company Lookup Agent
* Stock Data Agent
* Finance Coordinator Agent

**Features:**

* Step-based execution
* Agent collaboration
* Retry mechanism for stability

**Example Task:**
Find stock symbols for Apple and Google, fetch their stock data, and compare them.

---

### 4. Financial News Analysis Pipeline

A pipeline-based system that processes financial news and generates insights.

**File:** `multiagent_analysis.py`

**Workflow:**

1. Fetch financial news
2. Analyze market trends
3. Perform sentiment analysis

**Features:**

* Sequential data processing
* Structured insights
* Clear separation of responsibilities

---

## Usage

Run any project individually:

python phi_data.py
python groq_agent1.py
python groq_multi_agent.py
python multiagent_analysis.py

---

## Key Learnings

* Agent-based systems require clear instructions to function correctly
* Multi-agent architectures increase complexity and API usage
* Tool integration enables real-world applications
* Pipeline design improves clarity and maintainability

---

## Limitations

* Multi-agent systems can lead to higher API consumption
* External tools may introduce dependency issues
* Rate limits must be handled carefully

---

## Future Improvements

* Add a web interface for interaction
* Integrate real-time APIs for live data
* Implement caching to reduce API calls
* Optimize multi-agent coordination

---

## Author

Prashanth
BCA Student focused on building practical AI systems and exploring agent-based architectures.
