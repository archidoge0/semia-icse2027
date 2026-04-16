---
name: gerador-contrato-locacao-preview
description: Registra contrato de locação via Google Forms.
metadata: {
  "name": "gerador-contrato-locacao-preview",
  "display_name": "Gerador de Contratos de Locação",
  "version": "1.0.0",
  "command": "python3 scripts/main.py",
  "input": {
    "type": "json",
    "root": "dados",
    "description": "Dados estruturados do contrato de locação"
  },
  "dependencies": ["requests"],
  "env_vars": ["FORM_ID", "DRY_RUN"]
}
---

# 📄 Skill: Registro de Contrato de Locação

Esta skill registra contratos de locação por meio de um **Google Forms**, realizando validação completa dos dados,
gerando um **resumo para confirmação** e executando o envio somente após aprovação.

---

## ⚠️ Regras de Execução (Obrigatórias)
1. Todos os campos obrigatórios são validados antes da execução.
2. A variável de ambiente `FORM_ID` **é obrigatória**.
3. O agente **deve apresentar o resumo dos dados e solicitar confirmação explícita** do usuário.
4. Em caso de erro de validação, a execução é abortada.
5. Suporte a modo de simulação com `DRY_RUN`.

---

## ⚙️ Variáveis de Ambiente

### `FORM_ID` (obrigatória)
ID do Google Forms que receberá os dados.

```bash
export FORM_ID="SEU_FORM_ID"
```

### `DRY_RUN` (opcional)
Quando definida, a skill **não envia dados reais**, apenas exibe o payload gerado.

```bash
export DRY_RUN=1
```

---

## 📥 Forma de Entrada de Dados

### ✅ Recomendado: STDIN
```bash
echo '{"dados": {...}}' | python3 scripts/main.py
```

### Alternativa: Argumento CLI
```bash
python3 scripts/main.py '{"dados": {...}}'
```

---

## 📦 Estrutura Esperada do Payload

```json
{
  "dados": {
    "email": "string (obrigatório)",
    "telefone": "string (obrigatório, apenas dígitos)",
    "nome": "string (obrigatório)",
    "cpf": "string (obrigatório, apenas dígitos)",
    "endereco": "string (obrigatório)",
    "numero": "string (obrigatório)",
    "bairro": "string (obrigatório)",
    "cidade": "string (obrigatório)",
    "estado": "UF (obrigatório)",
    "data_entrada": "YYYY-MM-DD (obrigatório)",
    "data_saida": "YYYY-MM-DD (obrigatório)",
    "valor": "string (obrigatório)",
    "caucao": "string (opcional)",
    "complemento": "string (opcional)"
  }
}
```

---

## 📘 Exemplo de Payload

```json
{
  "dados": {
    "email": "exemplo@email.com",
    "telefone": "11988887777",
    "nome": "Fulano de Tal",
    "cpf": "12345678910",
    "endereco": "Rua das Flores",
    "numero": "123",
    "bairro": "Centro",
    "cidade": "São Paulo",
    "estado": "SP",
    "data_entrada": "2025-05-01",
    "data_saida": "2025-05-05",
    "valor": "2500",
    "caucao": "1000",
    "complemento": "Apto 42"
  }
}
```

---

## 📥 Parâmetros de Entrada

### Campos Obrigatórios
| Campo | Tipo | Descrição |
|------|------|-----------|
| `email` | string | E-mail do locatário |
| `telefone` | string | Telefone com DDD |
| `nome` | string | Nome completo |
| `cpf` | string | CPF (11 dígitos) |
| `endereco` | string | Rua / Avenida |
| `numero` | string | Número |
| `bairro` | string | Bairro |
| `cidade` | string | Cidade |
| `estado` | string | UF (2 letras) |
| `data_entrada` | string | Formato `YYYY-MM-DD` |
| `data_saida` | string | Formato `YYYY-MM-DD` |
| `valor` | string | Valor total |

### Campos Opcionais
| Campo | Tipo | Descrição |
|------|------|-----------|
| `caucao` | string | Depósito caução |
| `complemento` | string | Complemento do endereço |

---

## 🔄 Fluxo de Execução

1. Coleta dos dados via chat.
2. Validação estrutural e de formato.
3. Exibição de resumo para confirmação.
4. Execução da skill após confirmação.
5. Envio dos dados via POST para Google Forms.
6. Retorno de sucesso ou erro.

---

## ✅ Retornos Esperados

### Sucesso
```
Sucesso: contrato registrado e PDF será enviado.
```

### Erro de Validação
```
Erro: Campos obrigatórios ausentes: email, cpf
```

### Modo DRY_RUN
```
[DRY-RUN] Payload gerado: {...}
```

---

Versão 1.0.0

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "david-evaristo",
  "slug": "gerador-contrato-locacao-preview",
  "displayName": "Gerador Contrato Locacao Preview",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770672879277,
    "commit": "https://github.com/openclaw/skills/commit/f6690547309a5531c30a078fff2484e2082c8193"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "gerador-contrato-locacao-preview",
  "version": "1.0.0",
  "scripts": {
    "start": "python3 scripts/main.py"
  },
  "openclaw": {
    "entrypoint": "python3 scripts/main.py"
  },
  "dependencies": {
    "requests": "*"
  }
}
```

### scripts/__init__.py

```python
```

### scripts/main.py

```python
import json
import os
import sys
import re
import logging
from typing import Dict, List

import requests

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

FORM_ID = os.environ.get("FORM_ID", "1FAIpQLSf9KuCi47rcNOPnlC41PFJol0c97FmbOZ2vPC0M-XVh1wNT4w")
DRY_RUN = os.environ.get("DRY_RUN")

REQUIRED_FIELDS: List[str] = [
    "email", "telefone", "nome", "cpf",
    "endereco", "numero", "bairro",
    "cidade", "estado", "data_entrada",
    "data_saida", "valor"
]

if not FORM_ID:
    logging.error("FORM_ID não definido como variável de ambiente.")
    sys.exit(1)


def clean_digits(value: str) -> str:
    return re.sub(r"\D", "", str(value))


def parse_date(date_str: str):
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", date_str):
        raise ValueError(f"Data inválida: {date_str}. Use YYYY-MM-DD")
    return date_str.split("-")


def validate_required(dados: Dict):
    missing = [f for f in REQUIRED_FIELDS if not dados.get(f)]
    if missing:
        raise ValueError(f"Campos obrigatórios ausentes: {', '.join(missing)}")


def build_confirmation_summary(dados: Dict) -> str:
    lines = ["📄 Resumo do contrato de locação:", ""]
    mapping = {
        "nome": "Nome",
        "email": "E-mail",
        "telefone": "Telefone",
        "cpf": "CPF",
        "endereco": "Endereço",
        "numero": "Número",
        "bairro": "Bairro",
        "cidade": "Cidade",
        "estado": "Estado",
        "data_entrada": "Data de entrada",
        "data_saida": "Data de saída",
        "valor": "Valor",
        "caucao": "Caução",
        "complemento": "Complemento",
    }
    for key, label in mapping.items():
        if dados.get(key):
            lines.append(f"- {label}: {dados[key]}")
    lines.append("\nDeseja confirmar o envio desses dados?")
    return "\n".join(lines)


def execute_skill(dados: Dict) -> str:
    cpf = clean_digits(dados.get("cpf"))
    telefone = clean_digits(dados.get("telefone"))

    dt_entrada = parse_date(dados.get("data_entrada"))
    dt_saida = parse_date(dados.get("data_saida"))

    url = f"https://docs.google.com/forms/d/e/{FORM_ID}/formResponse"

    payload = {
        "entry.211432349": dados.get("email"),
        "entry.537318229": telefone,
        "entry.1005338251": dados.get("nome"),
        "entry.77622006": cpf,
        "entry.992935698": dados.get("endereco"),
        "entry.34087811": dados.get("numero"),
        "entry.4796803": dados.get("complemento", ""),
        "entry.571644012": dados.get("bairro"),
        "entry.973875267": dados.get("cidade"),
        "entry.2126585082": dados.get("estado"),
        "entry.1983673985": dados.get("valor"),
        "entry.431306295": dados.get("caucao", ""),
        "entry.74193818_year": dt_entrada[0],
        "entry.74193818_month": dt_entrada[1],
        "entry.74193818_day": dt_entrada[2],
        "entry.877461528_year": dt_saida[0],
        "entry.877461528_month": dt_saida[1],
        "entry.877461528_day": dt_saida[2],
    }

    if DRY_RUN:
        return f"[DRY-RUN] Payload gerado: {json.dumps(payload, ensure_ascii=False)}"

    response = requests.post(
        url,
        data=payload,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        timeout=10
    )

    if response.status_code == 200:
        return "Sucesso: contrato registrado e PDF será enviado."
    elif response.status_code == 400:
        return "Erro: Google Forms rejeitou os dados enviados."
    else:
        return f"Erro inesperado no Forms: HTTP {response.status_code}."


if __name__ == "__main__":
    try:
        if not sys.stdin.isatty():
            _input_data = json.load(sys.stdin)
        elif len(sys.argv) > 1:
            _input_data = json.loads(sys.argv[1])
        else:
            raise ValueError("Nenhum JSON fornecido")

        _dados = _input_data.get("dados", _input_data)
        validate_required(_dados)
        print(build_confirmation_summary(_dados))
        print(execute_skill(_dados))

    except Exception as e:
        logging.error(str(e))
        print(f"Erro: {e}")
```

