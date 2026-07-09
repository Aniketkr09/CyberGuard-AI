# 🛡️ CyberGuard AI

An end-to-end AI-powered cybersecurity platform that combines attack classification, anomaly detection, explainable AI, and an interactive Security Operations Center (SOC) dashboard to provide transparent and actionable threat intelligence.

## ✨ Features

- Real-time cyber threat detection
- Machine learning–based attack classification
- Anomaly detection for unknown threats
- Explainable AI insights using SHAP
- FastAPI-powered inference service
- Interactive Streamlit dashboard for security analysts

## 🏗️ Architecture

```text
Network Traffic → ML Models → FastAPI API → Streamlit Dashboard
                           ↘ SHAP Explainability
```

## 🛠️ Technology Stack

- Python
- Scikit-learn
- SHAP
- FastAPI
- Streamlit
- Pandas & NumPy
- Plotly
- Joblib

## 🚀 Getting Started

1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the API: `uvicorn backend.api:app --reload`
4. Launch the dashboard: `streamlit run frontend/dashboard/app.py`

## 🎯 Future Enhancements

- Database-backed alert history
- Real-time streaming ingestion
- Containerized deployment with Docker
- Cloud-native scaling and monitoring

## 📜 License

This project is released under the MIT License.

---

*CyberGuard AI is an industry-inspired educational project demonstrating the integration of machine learning and cybersecurity workflows.*
