from fastapi.testclient import TestClient

from app.f_a import app

cl = TestClient(app)

def test_health():

    assert cl.get('/health').status_code == 200


def test_version():

    assert cl.get('/version').status_code == 200


def test_pr_f():

    a =  cl.post('/predict', json = {'text': ' '})

    assert a.status_code == 422


def test_pr_t():

   b =  cl.post('/predict', json = {'text': 'Сколько стоит SQL?'})

   assert b.status_code == 200



