# MediCost — Medical Insurance Cost Prediction

A Flask web application that predicts annual medical insurance costs using a Random Forest Regressor trained on real insurance data. The app features a redesigned editorial UI, a smart prediction form with a built-in BMI calculator, and a full prediction history and comparison system.

---

## Features

**Smart Prediction Form**
- Clean dropdowns for gender, smoker status, dependants, and region — no manual coding required
- Built-in BMI calculator: enter weight (kg) and height (cm) to get your BMI instantly, then apply it to the form with one click
- BMI category badge (Underweight / Normal / Overweight / Obese)
- Risk level scoring (Low / Moderate / High / Very High) based on age, BMI, and smoking status
- Async prediction — results animate in without a page reload
- Inline validation with field-level error highlights

**History & Comparison**
- Save any prediction with a custom label
- View all saved predictions in a sortable history list
- Select 2 or 3 predictions to compare side-by-side in a live comparison table
- Cost bars show relative expense across selected profiles
- Lowest cost highlighted green, highest in red
- Stored in browser localStorage — no backend needed

**UI**
- Unified design system across all screens using CSS custom properties
- DM Serif Display (headings) + DM Sans (body) typography
- Ink/paper colour palette with red accent
- Sticky navigation, toast notifications, smooth animations

---

## Tech Stack

- **Backend** — Python, Flask
- **ML Model** — Random Forest Regressor (scikit-learn), 86% accuracy
- **Frontend** — HTML, CSS, Vanilla JS (no frameworks)
- **Storage** — localStorage for prediction history

---

## Project Structure

```
medical-app/
├── app.py                  # Flask routes and prediction logic
├── rf_tuned.pkl            # Trained Random Forest model
├── insurance.csv           # Training dataset
├── requirements.txt
├── templates/
│   ├── base.html           # Shared nav, footer, toast system
│   ├── home.html           # Prediction form + result panel
│   ├── op.html             # Server-rendered result page
│   └── history.html        # History list + comparison table
└── static/
    └── css/
        └── custom.css      # Full design system
```

---

## Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/inbarasanjpcse2023-stack/medical-cost-prediction.git
cd medical-cost-prediction
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the app**

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

---

## Model

The Random Forest Regressor was trained on the [Kaggle Medical Cost dataset](https://www.kaggle.com/mirichoi0218/insurance) with the following input features:

| Feature | Description |
|---|---|
| Age | Patient age in years |
| Gender | Male / Female |
| BMI | Body Mass Index |
| Children | Number of dependants |
| Smoker | Smoker / Non-smoker |
| Region | US region (NW / NE / SE / SW) |

Model accuracy: **86%**

---

## API

The `/predict` endpoint accepts both form submissions and JSON POST requests.

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"age":35,"gender":0,"bmi":26.5,"children":1,"smoker":0,"region":1}'
```

Response:

```json
{
  "amount": 5420.31,
  "formatted": "$5,420.31",
  "age": 35,
  "gender": "Male",
  "bmi": 26.5,
  "bmi_category": "Overweight",
  "children": 1,
  "smoker": "No",
  "region": "Northeast",
  "risk": "Low"
}
```

---

## Disclaimer

Estimates are based on a machine learning model trained on insurance data. Results are indicative only and should not replace professional medical or financial advice.

---

## License

MIT
