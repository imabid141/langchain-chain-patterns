<div align="center">

# 🦜🔗 LangChain Chain Patterns (LCEL)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-orange)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Inference-yellow)
![Status](https://img.shields.io/badge/Status-Learning%20Project-success)

### Developed by **[Ghulam Muhammad]**
*Building the foundation for Agentic AI in 2026*

---
</div>

This repository documents my hands-on learning journey with **LangChain Expression Language (LCEL)** and core **agentic chain patterns** used in modern LLM applications.

The focus of this project is to understand how different chain architectures behave, how data flows between components, and how to build structured, debuggable, and extensible LLM pipelines using LangChain.

---

## 🚀 What This Repository Covers

This repo demonstrates four foundational LangChain chain patterns:

1. **Simple Chain**
2. **Sequential Chain**
3. **Parallel Chain**
4. **Conditional (Branching) Chain**

Each example is implemented using:
- LangChain Core (LCEL)
- HuggingFace LLM endpoints
- Structured output parsing
- Runnable abstractions
- Chain graph visualization

---

## 🧠 Chain Implementations

### 1️⃣ Simple Chain (`simple-chain.py`)

A basic linear chain demonstrating:
- Prompt → LLM → Output Parser
- LCEL pipe (`|`) syntax
- Chain graph visualization

**Use case:**  
Single-step generation tasks (facts, summaries, explanations).

---

### 2️⃣ Sequential Chain (`sequential-chain.py`)

A multi-step chain where:
- Output of one LLM call becomes input to the next
- Prompts are composed sequentially

**Use case:**  
Report → Summary pipelines, refinement workflows, reasoning chains.

---

### 3️⃣ Parallel Chain (`parallel-chain.py`)

A concurrent execution pattern using `RunnableParallel`:
- Same input processed by multiple LLMs/prompts simultaneously
- Results merged into a final response

**Use case:**  
Notes + Quiz generation, multi-perspective analysis, ensemble workflows.

---

### 4️⃣ Conditional Chain (`conditional-chain.py`)

A branching chain using:
- Sentiment classification with `PydanticOutputParser`
- Conditional routing via `RunnableBranch`

**Use case:**  
Agent routing, feedback handling, decision-based workflows.

---

## 🧩 Tech Stack

- **LangChain Core (LCEL)**
- **HuggingFace Inference Endpoints**
- **Pydantic (Structured Outputs)**
- **Python 3.10+**
- **dotenv (Environment Variables)**

---

## 📂 Project Structure

```

langchain-chain-patterns
├── simple-chain.py        # Basic LCEL chain
├── sequential-chain.py    # Multi-step sequential chain
├── parallel-chain.py      # Concurrent execution with RunnableParallel
├── conditional-chain.py   # Branching logic with RunnableBranch
└── README.md

````

---

## 🔍 Visualizing Chains

Each script includes:
```python
chain.get_graph().print_ascii()
````

This allows inspection of:

* Execution flow
* Data movement
* Branching and merging logic

---

## 🎯 Learning Goals

* Master LangChain Expression Language (LCEL)
* Understand agentic execution patterns
* Build reliable, structured LLM pipelines
* Prepare for advanced agent frameworks (tool calling, planners, memory)

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/imabid141/langchain-chain-patterns.git
cd langchain-chain-patterns
```

---

### 2️⃣ Create a Virtual Environment (Recommended)

```bash
python -m venv langchain-env
source langchain-env/bin/activate   # Linux / macOS
# langchain-env\Scripts\activate    # Windows
```

---

### 3️⃣ Install Dependencies

Create a `requirements.txt` file:

```txt
langchain
langchain-core
langchain-huggingface
python-dotenv
pydantic
```

Then install:

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
HUGGINGFACEHUB_API_TOKEN=your_huggingface_api_key_here
```

🔐 **Important:**

* Get your API key from: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
* Never commit `.env` to GitHub

Add `.env` to `.gitignore`:

```gitignore
.env
```

---

### 5️⃣ Run Any Chain Example

```bash
python simple-chain.py
```

or

```bash
python parallel-chain.py
```

Each script prints:

* Model output
* ASCII visualization of the chain execution graph

---


## 🛣️ Next Steps (Planned)

* Tool-calling agents
* Multi-agent collaboration
* Memory integration
* Retrieval-augmented chains (RAG)
* Custom routers and planners

---

## 📜 License

This repository is created for **learning and experimentation purposes**.
Feel free to explore, fork, and adapt.

## 📜 Disclaimer

This repository is intended for **educational and experimental purposes** and reflects my personal learning journey with LangChain and agentic AI systems.
