import json

import os


import mlflow
import mlflow.sklearn

from sklearn.feature_extraction.text import CountVectorizer

from sklearn.svm import LinearSVC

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

with mlflow.start_run(run_name= 'cand'):


    model = LinearSVC()
    model.fit(X, l)


    y_pred = model.predict(X)
    acc = accuracy_score(l, y_pred)

    
    mlflow.log_param("model", "LinearSVC")
    mlflow.log_param("vectorizer", "CountVectorizer")
    
    mlflow.log_metric("accuracy", acc)

    
    mlflow.sklearn.log_model(model, "model")


print(f"Accuracy: {acc:.4f}")