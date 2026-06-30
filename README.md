# 🌿 BioSphere-Agentic

**An Autonomous Multi-Agent Management System optimizing resource deployment patterns across localized agrarian nodes via Model Context Protocol (MCP).**

## 📖 Overview
Managing dynamic ecosystems usually requires extensive, hardcoded logic workflows. **BioSphere-Agentic** replaces rigid systems with a declarative, vibe-coded multi-agent architecture. By decoupling high-level ecological strategies (The Brain) from low-level deterministic execution routines (The Muscle) using the **Model Context Protocol (MCP)**, this system autonomously analyzes, predicts, and stabilizes regional biological environments. 

Specifically localized for Indian agro-climatic zones, the agent dynamically monitors soil moisture, nutrient compositions, and population trajectories to recommend sustainable environmental interventions.

## ✨ Key Features

* 🧠 **Multi-Agent Decoupling:** Separates the LLM-driven `BioSphereStrategist` from the deterministic `BioSphereExecutor` for zero-hallucination math.

* 🛠️ **MCP Server Integration:** Utilizes the FastMCP SDK to sandbox biological tools and execute them dynamically based on AI context routing.

* 🌍 **Localized Ecological Modeling:** Tuned for real-world environments like the Mahanadi Basin Paddy Fields, Thar Desert Fringes, and Sundarbans Mangroves.

* 📈 **Real-Time Data Visualization:** Interactive Plotly charts and metrics tracking token efficiency, inference latency, and ecosystem stability indices.

* 📱 **Mobile-First UI:** A highly responsive, clinical light-themed Streamlit dashboard built for cross-device evaluation.

---

## 🏗️ System Architecture & Traceability

The execution loop operates on a strictly decoupled Request-Response cycle to ensure deterministic outcomes:

```text
[ User UI Input: Parameters Set ] 
       │
       ▼
[ BioSphereStrategist (Gemini 2.5 Flash) ] ── (System Prompting & Context Parsing)
       │
       ├─> Analyzes regional constraints.
       ├─> Identifies required mathematical models.
       │
       ▼
[ MCP Trigger: Function Call Initiated ]
       │
       ▼
[ BioSphereExecutor (Core/skills.py) ] ── (Deterministic Python 3.13 Execution)
       │
       ├─> Runs Logistic Population Growth.
       ├─> Calculates Shannon Diversity Index.
       │
       ▼
[ JSON Output Dispatched back to Strategist ]
       │
       ▼
[ LLM Synthesis & UI Render ] ── (Final Markdown Report & Dynamic Chart Updates)
 ```
 
---

## 🧑‍💻Local Setup InstructionsPrerequisites: 
strictly requires *Python 3.13* to ensure stability with core underlying execution libraries.

1. Clone the repository and navigate to the directory:

    `git clone [https://github.com/yourusername/BioSphere-Agentic.git(https://github.com/yourusername/BioSphere-Agentic.git)`

    `cd BioSphere-Agentic`

2. Set up the virtual environment:
`python -m venv venv`

```
    On Windows:
    venv\Scripts\activate

    On Mac/Linux:
    source `venv/bin/activate`
```

3. Install dependencies:

    `pip install -r requirements.txt`

4. Environment Variables Setup: Create a `.env` file in the root directory and add your Google Gemini API key:

    `GEMINI_API_KEY="your_api_key_here"`


5. Launch the Application:

    `streamlit run app.py`

## ☁️ Cloud Run Deployment:
This project is containerized and ready for serverless deployment via Google Cloud Run. 
1. Ensure Google Cloud SDK is installed and authenticated.

2. Build and deploy using the GCP CLI.

    `gcloud run deploy biosphere-agentic --source . --region us-central1 --allow-unauthenticated`

Add the `GEMINI_API_KEY` to the Cloud Run service via the Variables & Secrets configuration tab in the GCP Console.

## 📚 Sources & Mathematical Models
To ensure scientific accuracy within the execution sandboxes, the following standard ecological formulas and frameworks were utilized:

1. **Logistic Population Growth Model:** Used for tracking carrying capacity saturation.Formula implemented: 

    `P_{t+1} = P_t + r P_t (1 - P_t / K)` 

    **Source:** Verhulst, P. F. (1838). Notice sur la loi que la population poursuit dans son accroissement.

2. **Shannon-Wiener Diversity Index:** Used as the foundational logic for the biodiversity threshold checks.Formula implemented:

    `H' = -\sum p_i \ln(p_i)`

    **Source:** Shannon, C. E. (1948). A Mathematical Theory of Communication.

3. **Core Technologies:** `Google AI Python SDK`

    `Model Context Protocol (MCP)`

    `Streamlit Documentation`

Developed for the Advanced Agent Systems Hackathon Track.

---
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Gemini API](https://img.shields.io/badge/Google-Gemini_2.5_Flash-orange)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![Deployment](https://img.shields.io/badge/Deployed-Google_Cloud_Run-green)
