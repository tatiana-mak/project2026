import json
import sqlite3
import time
from pathlib import Path


DB = Path('shop/shop.db')

MAX_ROWS = 50
TIMEOUT_S = 5



ALLOWED = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}

READ_PRAGMAS = {"table_info", "table_list", "foreign_key_list", "index_list"}


def authorizer(action, arg1, arg2, db_name, trigger):
    
    if action in ALLOWED:
        return sqlite3.SQLITE_OK
    
    if action == sqlite3.SQLITE_PRAGMA and arg1 in READ_PRAGMAS:
        return sqlite3.SQLITE_OK
    
    
    return sqlite3.SQLITE_DENY


def run_sql(query: str) -> str:
    
    connection = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    
    connection.set_authorizer(authorizer)
    
    started = time.monotonic()
    
    connection.set_progress_handler(lambda: time.monotonic() - started > TIMEOUT_S, 10_000)
    
    try:
        cursor = connection.execute(query)
        columns = [column[0] for column in cursor.description or []]
        rows = cursor.fetchmany(MAX_ROWS + 1)
    
    except sqlite3.Error as error:
        return f"error: {error}"
    
    finally:
        connection.close()
    result = {"columns": columns, "rows": rows[:MAX_ROWS]}
    
    if len(rows) > MAX_ROWS:
        result["note"] = f"показаны первые {MAX_ROWS} строк, уточните запрос"
    
    return json.dumps(result, ensure_ascii=False, default=str)