from flask import Flask, request, url_for, redirect, render_template, json
import pickle
import numpy as np
import json
import math
import sys

import sklearn.ensemble._forest as _forest
import sklearn.tree._classes as _tree

sys.modules['sklearn.ensemble.forest'] = _forest
sys.modules['sklearn.tree.tree'] = _tree
app = Flask(__name__, template_folder='./templates', static_folder='./static')
app.secret_key = 'medical-cost-secret-key'

Pkl_Filename = "rf_tuned.pkl"
with open(Pkl_Filename, 'rb') as file:
    model = pickle.load(file)

REGION_MAP = {'northwest': 0, 'northeast': 1, 'southeast': 2, 'southwest': 3}
REGION_REVERSE = {v: k for k, v in REGION_MAP.items()}

@app.route('/')
def hello_world():
    return render_template('home.html')

@app.route('/predict', methods=['POST', 'GET'])
def predict():
    if request.is_json:
        data = request.get_json()
        age = int(data['age'])
        gender = int(data['gender'])
        bmi = float(data['bmi'])
        children = int(data['children'])
        smoker = int(data['smoker'])
        region = int(data['region'])
    else:
        age = int(request.form['age'])
        gender = int(request.form['gender'])
        bmi = float(request.form['bmi'])
        children = int(request.form['children'])
        smoker = int(request.form['smoker'])
        region = int(request.form['region'])

    features = [age, gender, bmi, children, smoker, region]
    final = np.array(features).reshape((1, 6))
    pred = model.predict(final)[0]

    # BMI category
    if bmi < 18.5:
        bmi_cat = 'Underweight'
    elif bmi < 25:
        bmi_cat = 'Normal'
    elif bmi < 30:
        bmi_cat = 'Overweight'
    else:
        bmi_cat = 'Obese'

    # Risk level
    risk_score = 0
    if smoker == 1: risk_score += 3
    if bmi >= 30: risk_score += 2
    if age >= 50: risk_score += 2
    if age >= 40: risk_score += 1
    if children >= 3: risk_score += 1
    if risk_score <= 1:
        risk = 'Low'
    elif risk_score <= 3:
        risk = 'Moderate'
    elif risk_score <= 5:
        risk = 'High'
    else:
        risk = 'Very High'

    result = {
        'amount': round(pred, 2),
        'formatted': '${:,.2f}'.format(pred),
        'age': age,
        'gender': 'Male' if gender == 0 else 'Female',
        'bmi': bmi,
        'bmi_category': bmi_cat,
        'children': children,
        'smoker': 'Yes' if smoker == 1 else 'No',
        'region': REGION_REVERSE.get(region, 'Unknown').title(),
        'risk': risk
    }

    if request.is_json:
        return jsonify(result)

    return render_template('op.html', result=result)

@app.route('/history', methods=['GET'])
def history():
    return render_template('history.html')

if __name__ == '__main__':
    app.run(debug=True)
