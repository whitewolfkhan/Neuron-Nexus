# NeuronNexus: The AI Orchestra Conductor

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-orange.svg)](LICENSE)

> **NeuronNexus is not a single AI model; it's the conductor of an AI orchestra.** It connects and manages multiple specialized AI models to solve complex problems that no single model could tackle alone.

---

## 🧠 The Core Idea: An Expert Team vs. a Single Genius

Imagine you need to plan a mission to Mars.

*   **The Old Way (Single AI):** You ask one genius to be an astrophysicist, a rocket engineer, a biologist, and a project manager all at once. They'd be overwhelmed and not an expert in everything.

*   **The NeuronNexus Way (AI Team):** You assemble a team of world-class experts:
    *   An **Astrophysics AI** to calculate the trajectory.
    *   A **Rocketry AI** to design the engines.
    *   A **Biology AI** to plan life support.
    *   A **Logistics AI** to manage the supply chain.

**NeuronNexus is the project manager that understands the overall mission and directs this team of AI specialists to work together.**

---

## ✨ Key Features

*   🎯 **Workflow Orchestration:** Define multi-step processes where the output of one AI model becomes the input for the next.
*   🔄 **Data Routing:** Automatically transforms and routes data between different models.
*   🧩 **Modular Design:** Easily swap in new or better models without rebuilding the entire system.
*   🌓 **Dark Mode:** A clean, responsive interface that works great in both light and dark themes.
*   📊 **Executive Briefing Generator:** An advanced workflow that transforms complex documents into actionable insights.
*   🖼️ **Image Analysis:** Upload images to have them analyzed by multiple specialized models (object recognition, color detection, etc.).

---

## 🏗️ How It Works: The Architecture

NeuronNexus is built on three core components:

1.  **AI Models (The "Neurons"):** These are the individual specialists. Each one is an expert at a single task (e.g., `TextClassificationModel`, `ImageRecognitionModel`). For this demo, these are "mock" models that simulate the behavior of real AI.

2.  **Workflows (The "Sheet Music"):** These are the predefined sequences of tasks. A workflow defines which models to use, in what order, and with what parameters.

3.  **The NeuronNexus (The "Conductor"):** This is the core system that executes the workflows. It manages the flow of data, handles errors, and presents the final result.




---

## 🚀 Getting Started

### Prerequisites

*   Python 3.7 or higher
*   `pip` (Python's package installer)

### Installation & Setup

Follow these steps to get the NeuronNexus application running on your local machine.

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/whitewolfkhan/Neuron-Nexus.git
    cd neuron-nexus
    ```

2.  **Create a Virtual Environment**
    This isolates the project's dependencies from your system's Python.
    ```bash
    # For Mac/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```
    You should see `(venv)` at the beginning of your terminal prompt.

3.  **Install Dependencies**
    Install all the required Python packages listed in `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Application**
    Start the Flask development server.
    ```bash
    python app.py
    ```

5.  **Open Your Browser**
    Navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000) to start using NeuronNexus!

---

## 📖 Usage Guide

### 1. Executing a Pre-defined Workflow

This is the simplest way to see NeuronNexus in action.

1.  From the homepage, select a workflow from the dropdown (e.g., `image_analysis`).
2.  Provide the required input:
    *   For text workflows, enter your text in the text area.
    *   For `image_analysis`, an image upload field will appear. Upload an image and optionally add a description.
3.  Click **"Execute Workflow"**.
4.  View the results page, which shows the output from each model in the workflow sequence.

### 2. Creating a Custom Workflow

Chain together models in any order you want.

1.  Navigate to the **"Custom Workflow"** page.
2.  Give your workflow a name.
3.  Specify the number of steps.
4.  For each step:
    *   Select a model from the dropdown.
    *   Provide parameters in JSON format (e.g., `{"task": "sentiment"}`).
5.  Optionally provide input data to execute the workflow immediately.
6.  Click **"Create Workflow"**.

### 3. Generating an Executive Briefing

This advanced feature demonstrates the true power of orchestration.

1.  From the **"Advanced Functions"** dropdown in the navigation, select **"Executive Briefing"**.
2.  Upload a document (PDF, TXT, DOCX). *Note: The current system uses a mock OCR that provides different sample content based on the filename.*
3.  Click **"Generate Briefing"**.
4.  View the comprehensive report, which includes a summary, key entities, sentiment analysis, and strategic insights.

---


