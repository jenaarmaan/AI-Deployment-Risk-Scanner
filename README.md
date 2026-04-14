# AI Deployment Risk Scanner 🛡️

Part of the **50-Day AI Challenge (Day 42)**.

## 🔴 Pain Point
AI models are often deployed without structured risk analysis, leading to unexpected failures, security vulnerabilities, or ethical biases in production.

## 🧠 Solution
An automated risk scoring engine and checklist that ensures all safety guardrails are in place before a single user touches the model.

## 🚀 Features
- **Categorized Risk Checklist**: Security, Ethical, and Operational checks.
- **Dynamic Risk Gauge**: See your deployment risk level in real-time.
- **Visual Risk Breakdown**: Stacked bar charts showing mitigated vs unmitigated risks.
- **Safety Reports**: Mock-up generation of deployment safety audits.

## 🛠️ Tech Stack
- **Dashboard**: Streamlit
- **Visualization**: Plotly
- **Data Handling**: Pandas & Numpy

## 📈 Scoring Logic
Each check has an assigned "Risk Weight".
- **Risk Score** = 100 - (Passed Points / Total Points * 100)
- **0-15%**: Low Risk (Safe to Launch)
- **15-40%**: Moderate Risk (Proceed with monitoring)
- **>40%**: High/Critical Risk (Launch Blocked)
