import logging

import uuid

import joblib

from fastapi import FastAPI, HTTPException

from pydantic import BaseModel

from app.lc import a_logging

a_logging()

l = logging.getLogger('main')


app = FastAPI()

v = 'v1.0'

class PrA(BaseModel):

    text: str

@app.get('/health')

def health():

    return {'status': 'ok'}

@app.get('/version')

def version():

    return {'version': v}

@app.post('/predict')

def pr(req: PrA):

    request_id = str(uuid.uuid4())

    if not req.text.strip():

        l.warning('пусстой ввод request_id = %s', request_id)

        raise HTTPException(status_code= 422, detail = 'пустой текст')

    model = joblib.load('artifacts/model.joblib')

    vec = joblib.load('artifacts/vectorizer.joblib')

    ct = model.predict(vec.transform([req.text]))[0]

    l.info('result request_id=%s, category= %s, version= %s', request_id, ct, v)

    return {'request_id': request_id, 'category': ct, 'version': v}
