# 📈 OptionVue: An Interactive Derivatives Analytics Suite

## 📌 Summary

**OptionVue** is a full-stack web application that serves as a powerful, interactive toolkit for analyzing **financial derivatives**.  

It implements industry-standard models — **Black-Scholes-Merton** (European options) and the **Binomial Tree** (American options) — to calculate option prices and **risk sensitivities (Greeks)**.  

The platform features:  
-🧾 A **Guided Analysis Mode** for detailed reports with 3D visualizations.
-🎛️ An **Interactive Sandbox** where users can adjust market parameters in real time and see instant changes in pricing & risk.

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, SciPy
- **Frontend:** React.js, Plotly.js, Chart.js, Axios  
- **Core Libraries:** NumPy  
- **Deployment:** Docker, Docker Compose  

---

## ✨ Features

- 📊 **Dual Pricing Models**:  
  - European options via Black-Scholes-Merton  
  - American options via Binomial Tree  
- 🧮 **Comprehensive Greeks Calculation**: Delta, Gamma, Vega, Theta  
- 🔍 **Implied Volatility Solver**: Reverse-engineers implied volatility with numerical root-finding (`scipy.optimize.brentq`)  
- 🖥️ **Guided Analysis Mode**: Tab-based reports for static analysis  
- 🌐 **Greeks Deep-Dive**: Interactive **3D surface plots** for visualizing risk across parameters  
- ⚡ **Interactive Sandbox Mode**: Client-side calculations with sliders to adjust volatility, stock price, and time to maturity  

---
![Tab 1](/screenshots/Tab1.png "Tab 1")

---
![Tab 2](/screenshots/Tab2.png "Tab 2")

---
![Tab 3](/screenshots/Tab3.png "Tab 3")

---

## 💡 How & Why to Use

**Why use it?**  

- Build intuition for how **Greeks behave dynamically**.
- Understand concepts like **Theta decay** or **Gamma spikes** by watching them evolve interactively.  
- Bridge the gap between **theory** and **market intuition**.  

**How to use it?**  

1. Use **Calculator Mode** for one-time pricing & risk reports.  
2. Explore the **Greeks Deep-Dive** with interactive 3D plots.  
3. Experiment in the **Sandbox Mode** — move sliders for volatility, time, strike, etc., and watch prices & Greeks update instantly.  

---

## 🔨 High-Level Build Process

1. **Core Quantitative Engine** (Python):  
   - `black_scholes.py` → Black-Scholes model  
   - `binomial_tree.py` → Binomial Tree model  
   - `volatility_tools.py` → Implied Volatility solver  

2. **API Development** (FastAPI):  
   - Endpoints for pricing, volatility, and 3D surface data  

3. **Frontend UI** (React.js):  
   - Tabbed Guided Analysis  
   - Sandbox dashboard with **Chart.js + Plotly.js**  

4. **Containerization & Deployment**:  
   - Backend + Frontend with **Docker**  
   - Orchestrated via `docker-compose.yml`  

---

## ⚡ Local Setup

Make sure you have **Git** and **Docker Desktop** installed.  

```bash
# Clone the repo
git clone https://github.com/<Your-Username>/OptionVue.git

# Navigate into project
cd OptionVue

# Build & run with Docker Compose
docker-compose up --build
```
