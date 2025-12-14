
from flask import Flask, render_template, request
import pandas as pd
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

data = pd.read_csv("grades.csv")
X = data[['Hours Studied']]
y = data['Grade']
model = LinearRegression()
model.fit(X, y)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    hours = float(request.form['hours'])
    predicted_grade = model.predict([[hours]])[0]
    return f"Predicted grade: {predicted_grade:.2f}"

if __name__ == '__main__':
    app.run(debug=True)