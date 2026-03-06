# EcoTrack Project Rules

This project builds a prototype called EcoTrack.

Goal:
Create a simple web application where users describe daily activities in natural language and receive an estimated carbon footprint.

Technical stack:
- Python
- Streamlit
- Modular architecture

Code structure:
- app.py → UI
- parser.py → text parsing
- emissions.py → CO2 estimation

Guidelines:
- Keep the code simple and readable.
- Prefer rule-based logic over complex AI pipelines.
- Avoid unnecessary libraries.
- Ensure the app runs with `streamlit run app.py`.

UI requirements:
- One text input for natural language
- One button to calculate emissions
- Show estimated CO2 in kg
- Show activity breakdown

Development philosophy:
This is a rapid MVP prototype. Prioritize functionality and clarity over perfect optimization.