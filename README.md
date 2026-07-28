# FarmAssist-Pro 🌾

**AI-powered decision support system for farmers**

FarmAssist-Pro is a web application built to provide farmers with instant, reliable agricultural guidance. It leverages Google's Gemini AI to answer crop-related queries, suggest best practices, and help optimize farm operations.

## ✨ Key Features

- **Intelligent Crop Advisory**  
  Get real-time answers on crop selection, soil health, irrigation, and fertilizers.
- **Pest & Disease Guidance**  
  Describe symptoms and receive possible causes with treatment recommendations.
- **Simple Web Interface**  
  Clean, mobile-friendly UI built with Flask and HTML. No complex setup required.
- **Secure API Integration**  
  Uses environment variables to keep API keys secure.

## 🛠️ Tech Stack

| Category | Technology |
| --- | --- |
| Backend | Python 3.10+ , Flask |
| AI Engine | Google Gemini 1.5 Flash API |
| Frontend | HTML5, CSS3, Jinja2 |
| Environment | python-dotenv |

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- A Google Gemini API Key

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/your-username/FarmAssist-Pro.git
cd FarmAssist-Pro

# Create virtual environment
python -m venv
venv\Scripts\activate  # For Windows

# Install dependencies
pip install -r requirements.txt
pip install python-dotenv