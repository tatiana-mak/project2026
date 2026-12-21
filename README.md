# Агент поддержки магазина онлайн-курсов.

Проект выполнен для двух курсов "Жизненный цикл моделей ML" и "Разработка ИИ-агентов"


## Задача и пользователь

Задача: классификация обращений покупателей магазина онлайн-курсов; агент отвечает и выполняет действия (показывает заказы, показывает статус, оформляет возврат по правилам)

По курсу "Жизненный цикл моделей ML" выбран путь В (sklearn, CPU: CountVectorizer + LogisticRegression/ LinearSVC)

Агент использует локальную LLM (Ollama, qwen2.5:3b)

## Архитектура: 

"Жизненный цикл моделей ML":

shop/shop.sql, eval/eval_cas.jsonl, ml/train_base.py, ml/train_cand.py, pipeline(prepare, evaluate, validate, publish), artifacts, app/f_a.py, Docker(shop-agent:latest), CI(.github/workflows/ci.yml), Airflow DAG dags/f_dags.py

"Разработка ИИ-агентов"

agent/agent.py, инструменты agent/tools/shop.py(f_o - заказы по email, g_s - статус, ref - возврат по rules.md), eval/run_agent.py, app/chat.py

## Требования к компьютеру: 

Python 3.12, 16 ГБ RAM, CPU(GPU не нужен), Ollama (для агента)


## Установка: 

pip install -r requirements.txt

Для агента: 

ollama pull qwen2.5:3b

Получение данных: 

База (shop.db)

python -c "import sqlite3; sqlite3.connect('shop/shop.db').executescript(open('shop/shop.sql', encoding = 'utf-8').read())"



## Команды 

команды MLflow:

python ml/train_base.py
python ml/train_cand.py
mlflow ui --backend-store-uri sqlite:///mlflow.db

Pipeline:

python pipeline/prepare.py
python pipeline/evaluate.py
python pipeline/validate.py
python pipeline/publish.py


команды Airflow:

python -c "from dags.f_dags import dag; print(dag.dag_id)"


команды сервиса FastAPI:

uvicorn app.f_a:app --reload


комманды тестов и CI : 

pytest


команды Docker:

docker build -t shop-agent .
docker run -p 8000:8000 shop-agent


API-примеры: 


(.venv) PS C:\Users\HUAWEI\Desktop\project2026> python -c "import urllib.request, json; req=urllib.request.Request('http://127.0.0.1:8000/predict', json.dumps({'text':'Хочу вернуть заказ'}).encode(), {'Content-Type':'application/json'}); print(urllib.request.urlopen(req).read().decode())"
{"request_id":"58e38a5c-fd2b-4ff7-96f9-5f2257d26c67","category":"request_refund","version":"v1.0"}





## Команды агента и eval

Запуск агента (1 запрос): 

python -c "import asyncio; from agent.agent import agent; print(asyncio.run(agent.run('Покажи заказы, darya.smirnova@example.com')).output)"

eval (21 кейс * 3 = 63)

python -m eval.run_agent

Интерфейск (Streamlit):

pip install streamlit
streamlit run app/chat.py

Наблюдения за логами: artifacts/app.log - request_id, время, статус, версия

Типичные сбои и решения: 

1) ModuleNotFoundError: No module named 'app' при pytest

Решение: создано pytest.ini в корне и pythonpath

2) Ollama не отвечает

Решение: ollama serve в отдельном терминале

3) MLflow file-store недоступен на Windows/новой версии 

Решение: Использован SQLite 


4) Push отклонен: Personal Access Token without workflow scope.

Решение новый токен

5) Агент вызывает ref на запрет 

Причина: qwen2.5:3b слабая, не следует инструкции "не вызывай ref на запрет"

Решение: (усиление docstring и INSRUCTION)

6) 403 от Gemini (недоступно)

Решение: Использовала ollama (локально)
 
Известные ограничения:  ключи в .env(.gitignore), из-за 14 кейсов accuracy завышена, MLflow file-store недоступен на Windows/новой версии,
Использован SQLite, ollama на cpu нестабильно(57,9%)

## Замер

 Доля успешных прогонов: 58,7% (37/63), последний прогон; ранее 55,6% и 57,6%)

Время: в среднем 22с на прогон



## Проверка с чистого клона

git clone https://github.com/tatiana-mak/project2026.git test_clone
cd test_clone
pip install -r requirements.txt
python -c "import sqlite3; sqlite3.connect('shop/shop.db').executescript(open('shop/shop.sql', encoding='utf-8').read())"
python pipeline/prepare.py
python pipeline/evaluate.py
python pipeline/validate.py
python pipeline/publish.py
pytest

Результат: проверка прошла успешно

