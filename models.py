import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = {

    'moisture':[20,80,30,90,40,85,25,95],

    'nutrients':[25,90,35,95,40,88,20,92],

    'salt':[80,20,70,10,60,15,75,12],

    'result':[

'''
Plant: Tomato

Disease:
Nitrogen Deficiency

Fertilizer:
Urea Fertilizer

Fertilizer Amount:
40%

Water Level:
Medium Water Required

Recovery Time:
7 Days
''',

'''
Plant: Rice

Status:
Healthy Plant

Growth:
Excellent

Fertilizer:
No Need
''',

'''
Plant: Chilli

Disease:
Low Water Stress

Solution:
Add More Water Daily

Recovery Time:
3 Days
''',

'''
Plant: Wheat

Status:
Healthy Plant

Growth:
Very Good
''',

'''
Plant: Cotton

Disease:
High Salt Damage

Solution:
Add Organic Compost

Fertilizer Amount:
30%

Recovery Time:
10 Days
''',

'''
Plant: Tomato

Status:
Healthy Plant

Growth:
Excellent
''',

'''
Plant: Potato

Disease:
Nutrient Deficiency

Fertilizer:
NPK Fertilizer

Fertilizer Amount:
50%

Recovery Time:
5 Days
''',

'''
Plant: Rice

Status:
Healthy Plant

Growth:
Fast Growing
'''
    ]
}

df = pd.DataFrame(data)

X = df[['moisture','nutrients','salt']]

y = df['result']

model = DecisionTreeClassifier()

model.fit(X,y)

joblib.dump(model,'models/crop_model.pkl')

print("AI Model Trained Successfully")