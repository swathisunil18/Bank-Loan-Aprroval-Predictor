import joblib
import numpy as np



model = joblib.load("loan_model.pkl")

age = float(input("Enter the Age: "))
inc = float(input("Enter the Income : "))
csc = float(input("Enter the Credit_Score : "))     
la = float(input("Enter the Loan_Amount : "))


res = model.predict(np.array([[age, inc, csc, la]]))
res = round(float(res[0]))
if res == 0:
    print("Loan Not Approved")
elif res == 1:
    print("Loan Approved")
