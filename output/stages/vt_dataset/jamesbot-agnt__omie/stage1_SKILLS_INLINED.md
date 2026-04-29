---
name: omie
description: "Omie ERP integration via API. Manage clients, products, orders, invoices (NF-e), financials (contas a receber/pagar), and stock. Use when users ask about ERP data, financials, orders, invoices, stock, or clients from Omie. Also handles webhooks for real-time events."
---

# Omie ERP Skill

Integração com o Omie ERP via API REST.

## Setup

Requer variáveis de ambiente:
```bash
export OMIE_APP_KEY="your_app_key_here"
export OMIE_APP_SECRET="your_app_secret_here"
```

## API Client

Use o script Python para todas as operações:

```bash
python3 skills/omie/scripts/omie_client.py <command> [args]
```

### Comandos disponíveis

#### Clientes
```bash
python3 scripts/omie_client.py clientes_listar [pagina] [por_pagina]
python3 scripts/omie_client.py clientes_buscar cnpj_cpf=00.000.000/0001-00
python3 scripts/omie_client.py clientes_buscar codigo=1234567
python3 scripts/omie_client.py clientes_detalhar codigo=1234567
```

#### Produtos
```bash
python3 scripts/omie_client.py produtos_listar [pagina] [por_pagina]
python3 scripts/omie_client.py produtos_detalhar codigo=1234567
```

#### Pedidos de Venda
```bash
python3 scripts/omie_client.py pedidos_listar [pagina] [por_pagina]
python3 scripts/omie_client.py pedidos_detalhar numero=1234
python3 scripts/omie_client.py pedidos_status numero=1234
```

#### Financeiro
```bash
python3 scripts/omie_client.py contas_receber [pagina] [por_pagina]
python3 scripts/omie_client.py contas_pagar [pagina] [por_pagina]
python3 scripts/omie_client.py resumo_financeiro
```

#### Notas Fiscais
```bash
python3 scripts/omie_client.py nfe_listar [pagina] [por_pagina]
python3 scripts/omie_client.py nfe_detalhar numero=1234
```

#### Estoque
```bash
python3 scripts/omie_client.py estoque_posicao [pagina] [por_pagina]
python3 scripts/omie_client.py estoque_produto codigo=1234567
```

## Webhook

O Omie pode enviar eventos para um endpoint HTTP. Configurar em:
Omie → Configurações → Integrações → Webhooks

Eventos suportados:
- `pedido.incluido` / `pedido.alterado`
- `nfe.emitida` / `nfe.cancelada`
- `financas.recebido` / `financas.pago`
- `cliente.incluido` / `cliente.alterado`

Para iniciar o receptor de webhooks:
```bash
python3 scripts/omie_webhook.py --port 8089
```

## Limites da API
- **Rate limit:** 3 requisições/segundo por app
- **Paginação:** máximo 500 registros por página
- **Timeout:** 30 segundos

## [Additional Markdown]

### CHANGELOG.md

# Omie ERP Skill Changelog

## v1.0.2 (2026-02-20)
- Remove client-specific branding

## v1.0.1 (2026-02-06)
- Initial public release


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jamesbot-agnt",
  "slug": "omie",
  "displayName": "Omie ERP",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771636272947,
    "commit": "https://github.com/openclaw/skills/commit/f8cf93ceebc4fe7b9d29957608b34f95f00954a1"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771636101039,
      "commit": "https://github.com/openclaw/skills/commit/a6a3a90f394fec1661ab1875c0d3825adabfeaf5"
    }
  ]
}
```

### scripts/omie_client.py

```python
#!/usr/bin/env python3
"""Omie ERP API Client."""

import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime, timedelta

APP_KEY = os.environ.get("OMIE_APP_KEY", "")
APP_SECRET = os.environ.get("OMIE_APP_SECRET", "")
BASE_URL = "https://app.omie.com.br/api/v1"


def api_call(endpoint: str, call: str, params: list) -> dict:
    """Make an Omie API call."""
    payload = json.dumps({
        "call": call,
        "app_key": APP_KEY,
        "app_secret": APP_SECRET,
        "param": params
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{BASE_URL}/{endpoint}/",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {"error": f"HTTP {e.code}", "detail": body}
    except Exception as e:
        return {"error": str(e)}


# ── Clientes ──────────────────────────────────────────────

def clientes_listar(pagina=1, por_pagina=20):
    data = api_call("geral/clientes", "ListarClientesResumido", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def clientes_buscar(filtro: dict):
    params = {"pagina": 1, "registros_por_pagina": 50}
    if "cnpj_cpf" in filtro:
        params["clientesFiltro"] = {"cnpj_cpf": filtro["cnpj_cpf"]}
    if "codigo" in filtro:
        params["clientesFiltro"] = {"codigo_cliente_omie": int(filtro["codigo"])}
    if "nome" in filtro:
        params["clientesFiltro"] = {"nome_fantasia": filtro["nome"]}
    data = api_call("geral/clientes", "ListarClientesResumido", [params])
    return data


def clientes_detalhar(codigo: int):
    data = api_call("geral/clientes", "ConsultarCliente", [
        {"codigo_cliente_omie": codigo}
    ])
    return data


# ── Produtos ──────────────────────────────────────────────

def produtos_listar(pagina=1, por_pagina=20):
    data = api_call("geral/produtos", "ListarProdutosResumido", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def produtos_detalhar(codigo: int):
    data = api_call("geral/produtos", "ConsultarProduto", [
        {"codigo_produto": codigo}
    ])
    return data


# ── Pedidos de Venda ──────────────────────────────────────

def pedidos_listar(pagina=1, por_pagina=20):
    data = api_call("produtos/pedido", "ListarPedidos", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def pedidos_detalhar(numero: int):
    data = api_call("produtos/pedido", "ConsultarPedido", [
        {"numero_pedido": numero}
    ])
    return data


def pedidos_status(numero: int):
    data = api_call("produtos/pedido", "ConsultarStatusPedido", [
        {"numero_pedido": numero}
    ])
    return data


# ── Financeiro ────────────────────────────────────────────

def contas_receber(pagina=1, por_pagina=20):
    data = api_call("financas/contasreceber", "ListarContasReceber", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def contas_pagar(pagina=1, por_pagina=20):
    data = api_call("financas/contaspagar", "ListarContasPagar", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def resumo_financeiro():
    hoje = datetime.now().strftime("%d/%m/%Y")
    data = api_call("financas/contasreceber", "ListarContasReceber", [
        {"pagina": 1, "registros_por_pagina": 1}
    ])
    return {"data": hoje, "resumo": data}


# ── Notas Fiscais ─────────────────────────────────────────

def nfe_listar(pagina=1, por_pagina=20):
    data = api_call("produtos/nfe", "ListarNFe", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def nfe_detalhar(numero: int):
    data = api_call("produtos/nfe", "ConsultarNFe", [
        {"numero_nfe": numero}
    ])
    return data


# ── Estoque ───────────────────────────────────────────────

def estoque_posicao(pagina=1, por_pagina=20):
    data = api_call("estoque/saldo", "ConsultarSaldoEstoque", [
        {"pagina": pagina, "registros_por_pagina": por_pagina}
    ])
    return data


def estoque_produto(codigo: int):
    data = api_call("estoque/saldo", "ConsultarSaldoEstoque", [
        {"codigo_produto": codigo}
    ])
    return data


# ── CLI ────────────────────────────────────────────────

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: omie_client.py <command> [args]")
        print("\nCommands:")
        print("  clientes_listar [pagina] [por_pagina]")
        print("  clientes_buscar [filtro]")
        print("  clientes_detalhar codigo")
        print("  produtos_listar [pagina] [por_pagina]")
        print("  produtos_detalhar codigo")
        print("  pedidos_listar [pagina] [por_pagina]")
        print("  pedidos_detalhar numero")
        print("  pedidos_status numero")
        print("  contas_receber [pagina] [por_pagina]")
        print("  contas_pagar [pagina] [por_pagina]")
        print("  resumo_financeiro")
        print("  nfe_listar [pagina] [por_pagina]")
        print("  nfe_detalhar numero")
        print("  estoque_posicao [pagina] [por_pagina]")
        print("  estoque_produto codigo")
        sys.exit(1)

    command = sys.argv[1]
    
    try:
        if command == "clientes_listar":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = clientes_listar(page, per_page)
        elif command == "clientes_buscar":
            filtro = {}
            for arg in sys.argv[2:]:
                if "=" in arg:
                    k, v = arg.split("=", 1)
                    filtro[k] = v
            result = clientes_buscar(filtro)
        elif command == "clientes_detalhar":
            result = clientes_detalhar(int(sys.argv[2]))
        elif command == "produtos_listar":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = produtos_listar(page, per_page)
        elif command == "produtos_detalhar":
            result = produtos_detalhar(int(sys.argv[2]))
        elif command == "pedidos_listar":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = pedidos_listar(page, per_page)
        elif command == "pedidos_detalhar":
            result = pedidos_detalhar(int(sys.argv[2]))
        elif command == "pedidos_status":
            result = pedidos_status(int(sys.argv[2]))
        elif command == "contas_receber":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = contas_receber(page, per_page)
        elif command == "contas_pagar":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = contas_pagar(page, per_page)
        elif command == "resumo_financeiro":
            result = resumo_financeiro()
        elif command == "nfe_listar":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = nfe_listar(page, per_page)
        elif command == "nfe_detalhar":
            result = nfe_detalhar(int(sys.argv[2]))
        elif command == "estoque_posicao":
            page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            result = estoque_posicao(page, per_page)
        elif command == "estoque_produto":
            result = estoque_produto(int(sys.argv[2]))
        else:
            print(f"Unknown command: {command}")
            sys.exit(1)
        
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except Exception as e:
        print(json.dumps({"error": str(e)}, indent=2))
        sys.exit(1)
```

### scripts/omie_webhook.py

```python
#!/usr/bin/env python3
"""Omie ERP Webhook Receiver."""

import json
import sys
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime


class OmieWebhookHandler(BaseHTTPRequestHandler):
    """HTTP handler for Omie webhooks."""
    
    def do_POST(self):
        """Handle POST requests from Omie."""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            payload = json.loads(body.decode('utf-8'))
            event_type = payload.get('event', 'unknown')
            timestamp = datetime.now().isoformat()
            
            # Log event
            log_entry = {
                "timestamp": timestamp,
                "event": event_type,
                "data": payload
            }
            
            print(json.dumps(log_entry, indent=2, ensure_ascii=False), file=sys.stderr)
            
            # Send success response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            response = {
                "status": "received",
                "event": event_type,
                "timestamp": timestamp
            }
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        except json.JSONDecodeError:
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Invalid JSON"}).encode('utf-8'))
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))
    
    def log_message(self, format, *args):
        """Suppress default logging."""
        pass


def main():
    """Start the webhook receiver."""
    parser = argparse.ArgumentParser(description='Omie ERP Webhook Receiver')
    parser.add_argument('--port', type=int, default=8089, help='Port to listen on')
    parser.add_argument('--host', default='0.0.0.0', help='Host to bind to')
    
    args = parser.parse_args()
    
    server_address = (args.host, args.port)
    httpd = HTTPServer(server_address, OmieWebhookHandler)
    
    print(f"Omie Webhook Receiver listening on {args.host}:{args.port}")
    print("Press Ctrl+C to stop")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        httpd.shutdown()


if __name__ == '__main__':
    main()
```

