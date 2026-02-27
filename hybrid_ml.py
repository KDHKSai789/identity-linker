import numpy as np
from sklearn.linear_model import LogisticRegression
from rapidfuzz import fuzz

X_train=[[95,1,4,2],[85,1,3,2],[70,0,2,1],[50,0,1,0]]
y_train=[1,1,0,0]

model=LogisticRegression()
model.fit(X_train,y_train)

def predict(input_name,username,email_verified,platform_count,email_count):

    similarity=fuzz.ratio(input_name,username)

    features=np.array([[
        similarity,
        int(email_verified),
        platform_count,
        email_count
    ]])

    prob=model.predict_proba(features)[0][1]

    return round(prob*100,2)
