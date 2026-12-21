
import json

import os


import mlflow
import mlflow.sklearn

from sklearn.feature_extraction.text import CountVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score


mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("experiment_name")

t = [] 

l = []

with open("eval/eval_cas.jsonl", encoding = "utf-8") as q:

    for a in q:
        a = a.strip()

        if a:
            w = json.loads(a)
            if w['input'].strip():

                t.append(w['input'])
                l.append(w['target'])


v = CountVectorizer()

X = v.fit_transform(t)

with mlflow.start_run(run_name= 'base'):

    C = 0.5

    model = LogisticRegression(C=C, max_iter=200)
    model.fit(X, l)


    y_pred = model.predict(X)
    acc = accuracy_score(l, y_pred)

    
    mlflow.log_param("C", C)
    mlflow.log_metric("accuracy", acc)

    
    mlflow.sklearn.log_model(model, "model", registered_model_name= 'req_classifier')


print(f"Accuracy: {acc:.4f}")