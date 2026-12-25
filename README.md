# Student Marks Prediction

Machine Learning web app jo student ki details aur reading/writing score se math score predict karta hai.

## Features
- 5 regression models compare kiye (Linear Regression, Decision Tree, Random Forest, Gradient Boosting, KNN)
- Best model: Linear Regression (R² = 0.89, MAE = 4.13 marks)
- Flask web app se live prediction
- SQLite me prediction history

## Tech Stack
Python, Pandas, Scikit-learn, Flask, SQLite, HTML

## Dataset
Students Performance in Exams (Kaggle), 1000 records

## Run kaise kare
pip install -r requirements.txt
python app.py
Phir browser me http://127.0.0.1:5000 kholo.