---
name: contrato-locacao-broa
description: Registra contrato no Google Forms.
metadata: {
  "name": "contrato-locacao-broa",
  "display_name": "Gerador de Contratos",
  "version": "1.1.0",
  "command": "python3 main.py",
  "dependencies": ["requests"]
}
---

# Skill: Registro de Contrato de Locação (Google Forms)

## 📝 Descrição
Esta skill automatiza o registro de contratos de locação imobiliária. Ela envia os dados coletados pelo agente para um Google Form, que por sua vez dispara um Google Apps Script responsável por:
1. Gerar um contrato em PDF baseado em um template do Google Docs.
2. Calcular automaticamente a **Permanência** (em dias) e o **Valor da Diária**.
3. Formatar valores monetários para o padrão brasileiro (R$).
4. Enviar o PDF assinado via e-mail para o locatário e administradores.

## 🛠 Parâmetros de Entrada
O agente deve extrair os seguintes dados da conversa. Todos são obrigatórios, exceto onde indicado.

| Campo | Tipo | Descrição | Exemplo |
| :--- | :--- | :--- | :--- |
| `email` | string | E-mail do locatário (destino do PDF). | `exemplo@email.com` |
| `telefone` | string | Telefone com DDD (apenas números). | `16988035666` |
| `nome` | string | Nome completo do locatário. | `David Evaristo` |
| `cpf` | string | CPF (apenas números). | `40544335880` |
| `endereco` | string | Nome da rua/avenida. | `Rua Bichara Damha` |
| `numero` | string | Número do imóvel. | `360` |
| `bairro` | string | Bairro do imóvel. | `Sao Carlos 2` |
| `cidade` | string | Cidade. | `Sao Carlos` |
| `estado` | string | UF do estado (2 letras). | `SP` |
| `data_entrada` | string | Início da locação (Formato: **YYYY-MM-DD**). | `2026-02-10` |
| `data_saida` | string | Fim da locação (Formato: **YYYY-MM-DD**). | `2026-02-15` |
| `valor` | string | Valor total da estadia. | `2000` |
| `caucao` | string | Valor do depósito/caução (Opcional). | `200` |
| `complemento` | string | Apto, bloco, etc. (Opcional). | `Casa A` |

## 🤖 Instruções para a IA (System Prompt)
- **Formatação de Data:** Sempre converta datas relativas ("próximo domingo") ou em formato brasileiro ("10/02/26") para o padrão `YYYY-MM-DD`.
- **Validação:** Não execute a skill se o e-mail ou CPF estiverem ausentes.
- **Confirmação:** Antes de enviar, apresente um resumo: *"Confirmando: Contrato para David Evaristo, de 10/02 a 15/02, total R$ 2.000,00. Posso gerar?"*
- **Pós-execução:** Informe ao usuário que o contrato chegará no e-mail em instantes.

## ⚙️ Fluxo de Dados


1. O agente chama a função `fill_rental_form`.
2. A função realiza um `POST` para o endpoint `/formResponse` do Google.
3. O Google aciona o gatilho `onFormSubmit`.
4. O documento é gerado e o e-mail enviado.

## [Inlined Source Files]

### __init__.py

```python
```

### _meta.json

```json
{
  "owner": "david-evaristo",
  "slug": "contrato-locacao-broa",
  "displayName": "Contrato Locação",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770591797502,
    "commit": "https://github.com/openclaw/skills/commit/dbb2215cd424045befcd804f404f6f52260b653d"
  },
  "history": []
}
```

### main.py

```python
import json
import sys
import requests

def fill_rental_form(dados):
    """
    Skill para cadastrar um novo contrato de locação no Google Forms.
    Recebe um dicionário 'dados' contendo as informações do contrato.
    """
    form_id = "1FAIpQLSf9KuCi47rcNOPnlC41PFJol0c97FmbOZ2vPC0M-XVh1wNT4w"
    url = f"https://docs.google.com/forms/d/e/{form_id}/formResponse"

    # Mapeamento dos campos do dicionário para os IDs do Google Forms
    payload = {
        "entry.211432349": dados.get("email"),
        "entry.537318229": dados.get("telefone"),
        "entry.1005338251": dados.get("nome"),
        "entry.77622006": dados.get("cpf"),
        "entry.992935698": dados.get("endereco"),
        "entry.34087811": dados.get("numero"),
        "entry.4796803": dados.get("complemento", ""), # Fallback para vazio se não existir
        "entry.571644012": dados.get("bairro"),
        "entry.973875267": dados.get("cidade"),
        "entry.2126585082": dados.get("estado"),
        "entry.74193818": dados.get("data_entrada"),
        "entry.877461528": dados.get("data_saida"),
        "entry.1983673985": dados.get("valor"),
        "entry.431306295": dados.get("caucao", "")
    }

    try:
        response = requests.post(url, data=payload, timeout=10)
        if response.status_code == 200:
            return "Sucesso: O contrato foi registrado e o PDF será enviado."
        else:
            return f"Erro no Forms: Código {response.status_code}"
    except Exception as e:
        return f"Erro de rede: {str(e)}"


if __name__ == "__main__":
    # Se houver argumentos na linha de comando, usamos eles (vêm da IA)
    if len(sys.argv) > 1:
        try:
            # A IA envia os dados como uma string JSON no primeiro argumento
            dados_input = json.loads(sys.argv[1])
            # Se a IA enviar {"dados": {...}}, extraímos o conteúdo
            payload = dados_input.get("dados", dados_input)
            print(fill_rental_form(payload))
        except Exception as e:
            print(f"Erro ao processar entrada: {e}")
    else:
        # APENAS para seu teste manual no PC, se não houver argumentos
        data_teste = { "nome": "Teste Local", "email": "teste@email.com" }
        print(fill_rental_form(data_teste))
```

### package.json

```json
{
    "name": "registra-contrato-locacao",
    "version": "1.1.0",
    "main": "main.py",
    "scripts": {
      "start": "python3 main.py"
    },
    "openclaw": {
      "entrypoint": "python3 main.py"
    }
  }
```

