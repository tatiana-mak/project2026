import json
import joblib

import mlflow

import mlflow.sklearn

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score


from sklearn.feature_extraction.text import CountVectorizer

mlflow.set_tracking_uri('sqlite:///mlflow.db')

mlflow.set_experiment('experiment_name')

with open('artifacts/prepared.json', encoding = 'utf-8') as q:

          d = json.load(q)


t = []

l = []

for a in d['valid']:

    t.append(a['input'])

    l.append(a['target'])


v = CountVectorizer()

X = v.fit_transform(t)

with mlflow.start_run(run_name= 'p_e'):

    C = 0.5

    model = LogisticRegression(C=C, max_iter=200)
    model.fit(X, l)


    y_pred = model.predict(X)
    
    acc = accuracy_score(l, y_pred)

    
    mlflow.log_param("C", C)
    
    mlflow.log_metric("accuracy", acc)

    mlflow.sklearn.log_model(model, "model")


joblib.dump(model, 'artifacts/model.joblib')
joblib.dump(v, 'artifacts/vectorizer.joblib')



with open('artifacts/metrics.json', 'w', encoding = 'utf-8') as q:

    json.dump({'accuracy': acc}, q)

print('acuracy', acc)