Задача: классификация обращений поккупателей магазина онлайн курсов (категории: find_orders, get_status, request_refund, support, answer_course, issue_certificate, invalid)

Пользователь: покупатель магазина онлайн-курсов

Выбранный вариант: Путь В (sklearn, CPU; CountVectorizer + LogisticRegression/LinearSVC)

Версия проекта: 1.0 (21.12.2026)

Ссылка на репозиторий: (https://github.com/tatiana-mak/project2026)

Ссылка на commit/tag: (035ebfb (HEAD -> master) 3)

Версия окружения: Python 3.12, requirements.txt (scikit-learn, pandas, mlflow, fastapi, uvicorn, pytest, httpx, pydantic-ai, python-dotenv, pydantic-evals, streamlit)

Версия данных: shop/shop.sql

Версия eval: eval/eval_cas.jsonl (14 кейсов)

Версия модели: CountVectorizer + LogisticRegression(baseline), LinearSVC (candidate)

Версия признаков: CountVectorizer

Главная метрика: accuracy

Порог: 0.7 (обоснование порога: 0.7 выбрала потому что классов 7, случайное угадывание составляет примерно 14%. 70% лучше случайного угадывания)

Результат baseline: 1.0 


Результат кандитата: 1.0

Ошибочные случаи: на 14 кейах ошибочных случаев нет


MLflow experiment: experiment_name

MLflow run baseline: base (run_id: 2435664c12c54c439529df842d07ab6f)

MLflow run candidate: cand (run_id: 2fb26e67358a4e1cb183ddc034d1b4a5)

Зарегестрированная версия: [('req_classifier', 1)]

артефакты: model(sklearn), artifacts/model.joblib, artifacts/vectorizer.joblib, artifacts/metrics.json, artifacts/prepared.json, artifacts/published.json

Trace/log: artifacts/app.log (request_id, время, статус, версия)

Шаги pipeline: 1) prepare, 2)evaluate, 3) validate, 4) publish

Имя DAG: d (dags/f_dags.py)

Успешный запуск: запустила pipeline вручную(prepare, evaluate, validate, publish).pipeline прошел все шаги   

Заблокированный запуск: При T = 1.5 validate вернул fail, publish не запускается

Поведение при повторе: создается новвый run в MLflow, артефакты перезаписываются, но не ломаются(тот же результат)


Маршруты API: GET /health, GET /version, POST /predict (app.f_a.py)

тег Docker-образа: shop-agent:latest (Dockerfile, .dockerignore)

Тесты: tests/test_api.py (4 passed: health, version, пустой 422, успешный 200)

CI: .github/workflows/ci.yml

smoke-test: /health, /predict 

метрики эксплуатации: artifacts/app.log

реакция на сбой: если accuracy < 0.7, validate fail и publish не выполняется, error/warning в логах, пустой ввод (422)

шаги rollback: docker tag shop-agent:latest shop-agent:prev и smoke-test /health. Для MLflow вернуться к run base

Ограничения: CPU (без GPU), ключи в .env(.gitignore), из-за 14 кейсов accuracy завышена



