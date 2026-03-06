# EcoTrack – Carbon Footprint Prototype

## Overview

EcoTrack is a simple web application prototype designed to estimate a user's daily carbon footprint using natural language input.

The goal of this project is to validate the concept of quickly capturing environmentally relevant behaviors (such as transportation or food consumption) and converting them into an approximate CO₂ emission estimate.

Instead of traditional line-by-line programming, this prototype was developed using a **Vibe Coding approach**, where AI agents assist in generating and refining the code while the developer focuses on architecture, instructions, and product vision.

Example input:

```
Today I ate beef and traveled 20 km by bus
```

The application processes the sentence, identifies activities, and returns an estimated carbon footprint with a simple breakdown.

---

## Technologies Used

* **Python**
* **Streamlit** – Web interface
* **Cursor IDE** – AI-assisted development
* **Replit** – Cloud execution and deployment

---

## Project Structure

```
EcoTrack
│
├─ app.py              # Streamlit user interface
├─ parser.py           # Extracts activities from natural language input
├─ emissions.py        # Calculates estimated CO₂ emissions
├─ requirements.txt    # Python dependencies
├─ README.md           # Project documentation
├─ .cursorrules        # AI coding rules for Cursor
└─ .cursor/
    └─ rules/
        └─ ecotrack.md
```

---

## How the Application Works

1. The user enters a natural language description of daily activities.
2. The parser extracts recognizable actions (transportation, food consumption).
3. The emissions module estimates carbon emissions using simple rule-based factors.
4. The interface displays:

   * Total estimated CO₂ emissions
   * Breakdown by activity
   * Basic explanation of the estimate.

This prototype prioritizes **simplicity and clarity** over scientific precision.

---

## Installation

Clone the repository:

```bash
git clone <REPOSITORY_URL>
cd EcoTrack
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Run the Streamlit application with:

```bash
python -m streamlit run app.py
```

The application will open automatically in your browser.

If it does not open, visit:

```
http://localhost:8501
```

---

## Example Inputs

```
Today I ate beef and traveled 20 km by bus
```

```
Hoy comí carne y viajé 15 km en carro
```

```
Today I rode my bike and did not eat meat
```

---

## Development Approach (Vibe Coding)

This project was developed using a **Vibe Coding workflow**, where the developer focuses on describing the system's architecture and desired behavior while AI tools generate and refine the implementation.

The workflow included:

* Defining AI coding rules using `.cursorrules`
* Using Cursor to generate the project structure
* Iterating through prompts instead of manual debugging
* Delegating syntax corrections to the AI agent

This approach shifts development from **writing code** to **orchestrating AI-assisted software creation**.

---

## Deployment

The prototype can be deployed using **Replit** to provide a publicly accessible URL for testing and validation.

---

## Disclaimer

The carbon emission estimates used in this prototype are simplified approximations intended only for demonstration purposes and early product validation.

They should not be considered scientifically accurate environmental measurements.

---

## Evidences

**UI**
<img width="1887" height="948" alt="image" src="https://github.com/user-attachments/assets/ae353e67-81e6-4bab-9152-2abe809d23d0" />

**REPLIT**
<img width="1881" height="948" alt="image" src="https://github.com/user-attachments/assets/4abdbf02-6f7b-4c11-bc7c-2550c44c4cee" />
Link: https://replit.com/@emilynorena-c/EcoTrack


