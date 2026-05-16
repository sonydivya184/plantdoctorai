from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    # INPUTS

    plant = request.form['plant']

    moisture = int(request.form['moisture'])

    nutrients = int(request.form['nutrients'])

    salt = int(request.form['salt'])


    # DEFAULT VALUES

    disease = ""
    fertilizer = ""
    amount = ""
    recovery = ""
    status = ""
    solution = ""
    risk = ""
    prevention = ""


    # ==============================
    # ADVANCED SMART AGRICULTURE AI
    # ==============================


    # 1. VERY HIGH SALT

    if salt >= 90:

        disease = "Severe Salinity Stress"

        fertilizer = "Gypsum + Organic Compost"

        amount = "45%"

        recovery = "14 Days"

        status = "Critical Salt Damage"

        solution = "Flush soil using fresh water immediately"

        risk = "Root growth may stop"

        prevention = "Avoid saline irrigation water"


    # 2. HIGH SALT

    elif salt >= 70:

        disease = "Salinity Stress"

        fertilizer = "Gypsum Fertilizer"

        amount = "30%"

        recovery = "10 Days"

        status = "High Salt Level"

        solution = "Reduce salt concentration in soil"

        risk = "Leaves may dry"

        prevention = "Maintain proper drainage"


    # 3. EXTREME LOW NUTRIENTS

    elif nutrients <= 10:

        disease = "Severe Nitrogen Deficiency"

        fertilizer = "Urea + Vermicompost"

        amount = "50%"

        recovery = "12 Days"

        status = "Very Low Nutrients"

        solution = "Apply nitrogen-rich fertilizer immediately"

        risk = "Plant growth may stop"

        prevention = "Regular soil nutrient testing"


    # 4. LOW NUTRIENTS

    elif nutrients <= 25:

        disease = "Nitrogen Deficiency"

        fertilizer = "DAP Fertilizer"

        amount = "35%"

        recovery = "7 Days"

        status = "Low Nutrient Level"

        solution = "Increase soil nutrients"

        risk = "Yellow leaves may appear"

        prevention = "Use organic manure regularly"


    # 5. VERY LOW MOISTURE

    elif moisture <= 10:

        disease = "Severe Plant Dehydration"

        fertilizer = "Potassium Nitrate"

        amount = "40%"

        recovery = "5 Days"

        status = "Critical Water Deficiency"

        solution = "Provide water twice daily"

        risk = "Plant may dry completely"

        prevention = "Use drip irrigation"


    # 6. LOW MOISTURE

    elif moisture <= 25:

        disease = "Plant Dehydration"

        fertilizer = "Organic Compost"

        amount = "25%"

        recovery = "3 Days"

        status = "Low Moisture Level"

        solution = "Increase irrigation"

        risk = "Slow growth possible"

        prevention = "Monitor soil moisture daily"


    # 7. OVER WATERING

    elif moisture >= 90:

        disease = "Root Rot Disease"

        fertilizer = "Phosphorus Fertilizer"

        amount = "20%"

        recovery = "8 Days"

        status = "Excess Water"

        solution = "Reduce watering immediately"

        risk = "Roots may decay"

        prevention = "Improve soil drainage"


    # 8. EXCESS NUTRIENTS

    elif nutrients >= 90:

        disease = "Nutrient Burn"

        fertilizer = "Bio Compost"

        amount = "15%"

        recovery = "6 Days"

        status = "Excess Nutrients"

        solution = "Reduce chemical fertilizer usage"

        risk = "Leaf burn possible"

        prevention = "Avoid over-fertilization"


    # 9. MODERATE SALT + LOW MOISTURE

    elif salt >= 50 and moisture <= 30:

        disease = "Combined Salinity and Dehydration Stress"

        fertilizer = "Gypsum + Organic Compost"

        amount = "40%"

        recovery = "11 Days"

        status = "Multiple Stress Conditions"

        solution = "Balance water and reduce salt"

        risk = "Crop yield reduction"

        prevention = "Regular soil monitoring"


    # 10. LOW NUTRIENTS + LOW MOISTURE

    elif nutrients <= 30 and moisture <= 30:

        disease = "Nutrient and Water Deficiency"

        fertilizer = "Urea + Organic Compost"

        amount = "35%"

        recovery = "9 Days"

        status = "Weak Plant Health"

        solution = "Increase nutrients and irrigation"

        risk = "Poor crop quality"

        prevention = "Balanced fertilization"


    # 11. HEALTHY CONDITION

    else:

        disease = "Healthy Plant"

        fertilizer = "No Fertilizer Needed"

        amount = "0%"

        recovery = "Excellent Growth"

        status = "Plant Healthy"

        solution = "Maintain current conditions"

        risk = "No immediate risk"

        prevention = "Continue proper maintenance"



    # FINAL RESULT PAGE

    return render_template(

        'result.html',

        plant=plant,

        disease=disease,

        fertilizer=fertilizer,

        amount=amount,

        recovery=recovery,

        status=status,

        solution=solution,

        risk=risk,

        prevention=prevention
    )


if __name__ == '__main__':
    app.run(debug=True)