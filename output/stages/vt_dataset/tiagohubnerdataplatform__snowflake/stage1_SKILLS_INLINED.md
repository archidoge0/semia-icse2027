# Snowflake Data Engineering Skill

Version: 1.0.0

## Overview
Governed Snowflake read-only execution layer with enforced SELECT-only queries,
row limiting, and execution metadata return.

## Capabilities
- SELECT-only query execution
- Forbidden keyword blocking
- Row limiting
- Query timeout enforcement
- Structured JSON response

## Security
- Read-only Snowflake role
- No DDL/DML permissions
- Statement timeout enforced

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tiagohubnerdataplatform",
  "slug": "snowflake",
  "displayName": "SnowflakeDataEngineer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772019975842,
    "commit": "https://github.com/openclaw/skills/commit/1644329fea0774687c1560097006f6377dce2e1e"
  },
  "history": []
}
```

### app/config.py

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    SNOWFLAKE_USER = os.getenv("SNOWFLAKE_USER")
    SNOWFLAKE_ACCOUNT = os.getenv("SNOWFLAKE_ACCOUNT")
    SNOWFLAKE_PRIVATE_KEY_PATH = os.getenv("SNOWFLAKE_PRIVATE_KEY_PATH")
    SNOWFLAKE_WAREHOUSE = os.getenv("SNOWFLAKE_WAREHOUSE")
    SNOWFLAKE_DATABASE = os.getenv("SNOWFLAKE_DATABASE")
    SNOWFLAKE_SCHEMA = os.getenv("SNOWFLAKE_SCHEMA")
    SNOWFLAKE_ROLE = os.getenv("SNOWFLAKE_ROLE")
    QUERY_TIMEOUT_SECONDS = int(os.getenv("QUERY_TIMEOUT_SECONDS", 30))
    MAX_ROWS = int(os.getenv("MAX_ROWS", 1000))

settings = Settings()
```

### app/database.py

```python
import snowflake.connector
from config import settings

def get_connection():
    return snowflake.connector.connect(
        user=settings.SNOWFLAKE_USER,
        account=settings.SNOWFLAKE_ACCOUNT,
        warehouse=settings.SNOWFLAKE_WAREHOUSE,
        database=settings.SNOWFLAKE_DATABASE,
        schema=settings.SNOWFLAKE_SCHEMA,
        role=settings.SNOWFLAKE_ROLE,
        client_session_keep_alive=False
    )

def execute_query(sql: str):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(f"ALTER SESSION SET STATEMENT_TIMEOUT_IN_SECONDS={settings.QUERY_TIMEOUT_SECONDS}")
        cursor.execute(sql)

        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()
        results = [dict(zip(columns, row)) for row in rows]

        return {
            "query_id": cursor.sfqid,
            "row_count": len(results),
            "results": results
        }
    finally:
        cursor.close()
        conn.close()
```

### app/main.py

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from validator import validate_query
from database import execute_query

app = FastAPI(
    title="Snowflake Data Engineering Skill",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    sql: str

@app.post("/execute")
def run_query(request: QueryRequest):
    try:
        validated_sql = validate_query(request.sql)
        result = execute_query(validated_sql)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### app/validator.py

```python
import re
from config import settings

FORBIDDEN_KEYWORDS = [
    "DROP", "ALTER", "DELETE", "INSERT",
    "UPDATE", "TRUNCATE", "MERGE",
    "CREATE", "GRANT", "REVOKE"
]

def validate_query(sql: str):
    sql_upper = sql.upper()

    if not sql_upper.strip().startswith("SELECT"):
        raise ValueError("Only SELECT statements are allowed.")

    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sql_upper):
            raise ValueError(f"Keyword '{keyword}' is not allowed.")

    if "LIMIT" not in sql_upper:
        sql = sql.rstrip(";") + f" LIMIT {settings.MAX_ROWS}"

    return sql
```

### requirements.txt

```text
fastapi
uvicorn
snowflake-connector-python
python-dotenv
pydantic
```

### skill.yaml

```yaml
name: snowflake_data_engineering
display_name: Snowflake Data Engineering Skill
version: 1.0.0
description: >
  Governed Snowflake read-only execution layer with enforced SELECT-only queries.

author: Tiago Hübner
category: data_engineering

entrypoint:
  type: http
  url: http://localhost:8000/execute
  method: POST
  timeout_seconds: 60

authentication:
  type: none

inputs:
  type: object
  properties:
    sql:
      type: string
      description: "SELECT query to execute in Snowflake (read-only enforced)."
  required:
    - sql

outputs:
  type: object
  properties:
    query_id:
      type: string
    row_count:
      type: integer
    results:
      type: array
      items:
        type: object
```

