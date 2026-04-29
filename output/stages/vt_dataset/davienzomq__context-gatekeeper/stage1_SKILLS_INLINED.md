---
name: context-gatekeeper
description: Keeps the conversation token-friendly by summarizing recent exchanges, surfacing pending actions, and delivering a compact briefing for each turn before calling the model. Trigger this skill whenever you need to prune a bloated thread or keep the next prompt lean.
author: Davi Marques
---

# Context Gatekeeper

## Objetivo
Reduzir o volume de tokens enviados ao modelo preservando apenas o essencial: o resumo das decisões, os próximos passos e os trechos mais recentes da conversa. Este skill roda em paralelo à sua rotina habitual, produzindo o artefato `context/current-summary.md` que serve como contexto de substituição (em vez de reenviar toda a conversa).

## Fluxo mínimo
1. **Registre as trocas**: a cada prompt/resposta, grave uma linha formatada `ROLE: texto` em um arquivo de histórico (`context/history.txt` ou qualquer caminho acessível). Exemplo:
   ```
   USER: Quero definir metas para o Q2
   ASSISTANT: Fiz um plano com marcos e métricas
   ```
2. **Execute o guardião**:
   ```bash
   python skills/context-gatekeeper/scripts/context_gatekeeper.py \
     --history context/history.txt \
     --summary context/current-summary.md
   ```
   O script limita o resumo (até 6 sentenças por padrão), extrai atividades abertas (TODO, próxima ação, tarefa, follow-up) e inclui as últimas 4 jogadas para contexto imediato.
3. **Use o resumo**: antes de chamar a API (ou responder ao usuário), injete o conteúdo de `context/current-summary.md` e cite os itens pendentes. Apenas depois disso, se for necessário, adicione as últimas trocas concretas (máximo de 2-3 mensagens) para clareza imediata.
4. **Repita**: atualize `context/history.txt` com a nova resposta e execute o script novamente antes do próximo turno.

## Argumentos do script
- `--history`: caminho do arquivo com o log das trocas (cada linha deve ser `ROLE: texto`). Usa STDIN se omitido.
- `--summary`: destino do resumo (substitui o arquivo se já existir).
- `--max-summary-sents`: limite de sentenças resumidas (padrão 6).
- `--max-recent-turns`: quantas trocas finais aparecerão na seção "Últimos turnos" (padrão 4).

## Dica de operação diária
- Monte um cron/loop leve que chame o script antes de cada resposta automática.
- Guarde um paralelo `context/pending-tasks.md` e copie a seção "Pendências" do resumo para lá.
- Sempre cite o caminho do resumo no parágrafo inicial da resposta (por exemplo: "Resumo compacto: ...") para facilitar auditoria.

## Por quê isso funciona?
OpenClaw já persiste memórias em arquivos Markdown e executa `/compact` quando precisa. Este skill assume a mesma disciplina: em vez de confiar nos 100+ mensagens antigas que ainda estão no contexto, você carrega um briefing de 1 página antes de cada chamada. Economiza tokens e mantém o modelo focado no que realmente importa (decisões, pendências, mudanças recentes).

## [Additional Markdown]

### README.md

# Context Gatekeeper — Full documentation

## Purpose
**Context Gatekeeper** keeps OpenClaw sessions token-efficient by compressing the active conversation. It summarizes the tail of the thread, spots open tasks, and keeps a short log of the latest turns so you only send what matters to the model.

## Repository layout
```
skills/context-gatekeeper/
├── SKILL.md                  # Meta description (triggers and usage)
├── README.md                 # This reference for ClawHub and contributors
├── scripts/
│   ├── context_gatekeeper.py  # Builds the compact summary, highlights, and recent-turn log
│   ├── auto_monitor.py        # Watches history.txt and regenerates the summary automatically
│   └── ensure_context_monitor.sh  # Starts (or restarts) the monitor safely
├── context/
│   ├── history.txt           # Rolling log (ROLE: message)
│   ├── current-summary.md    # Briefing used before every reply
│   └── sample-history.txt    # Test data for quick verification
└── README.md                 # This document
```

## Scripts overview

### `context_gatekeeper.py`
1. Reads the history file (ROLE: message per line) and slices the text into sentences.
2. Picks up pending tasks by keyword (todo, task, follow-up, next step, etc.) and keeps up to the last four turns.
3. Outputs `current-summary.md` containing: timestamp, "Compact summary", "Pendencies and next steps" and "Last turns" sections.
4. You can tweak output length via `--max-summary-sents`, `--max-pendings`, and `--max-recent-turns`.

### `auto_monitor.py`
1. Runs in a loop and watches `context/history.txt` for modification time changes.
2. When new content appears, it executes `context_gatekeeper.py` and logs the event to `/tmp/context-gatekeeper-monitor.log`.
3. Ensures the summary is fresh before each answer, supporting 24/7 operation.

### `ensure_context_monitor.sh`
- Checks for an existing `auto_monitor.py` process (`pgrep -f auto_monitor.py`). If none exists, it launches the monitor with `nohup` and saves logs.
- Designed to be called at startup (`STARTUP.md`) so the monitor automatically restarts after `/reset`, `/new`, or any reboot.

## Daily workflow
1. Append every incoming and outgoing message as `USER: ...` / `ASSISTANT: ...` in `context/history.txt`.
2. The monitor detects the change and rewrites `context/current-summary.md` with the current briefing.
3. Before calling the model, load the summary (and the last few turns if necessary) instead of the entire history.
4. Run `/session_status` or the equivalent command to capture token consumption before responding.
5. Always append a footer line `tokens in <qty> / tokens out <qty>` to every reply so the usage is auditable.
6. When you want to force the summary update manually, run:

```bash
python3 scripts/context_gatekeeper.py \
  --history context/history.txt \
  --summary context/current-summary.md
```

## Publication details
- Published as `context-gatekeeper@0.1.1` (latest release). The version bundle includes this README plus all scripts and context templates so any user can install via `clawhub install context-gatekeeper`.
- Author: Davi Marques. Repository slug: `context-gatekeeper`.

## Installation recipe
1. Ensure `skills/context-gatekeeper` exists under `<workspace>/skills`.
2. Run `./scripts/ensure_context_monitor.sh` or rely on the STARTUP runner so the monitor stays alive.
3. Keep `context/history.txt` updated and inspect `context/current-summary.md` before talking to the model.
4. Keep `/session_status` output saved together with each response (the README explains why the token line is mandatory).

## Recommendations
- Limit the history file to the essential RECENT exchanges that drive the next turn.
- Watch `/tmp/context-gatekeeper-monitor.log` for monitor errors or long pauses.
- Update `memory/daily/YYYY-MM-DD.md` and `TOOLS.md` whenever the workflow changes so the rest of the team stays aligned.

### context/current-summary.md

# Context Gatekeeper
_Gerado: 2026-02-06T13:05:24+00:00_

## Resumo compacto
- Quero montar um plano para 2026.
- Você precisa decidir métricas e milestones antes de investir.
- Precisamos incluir Itaú no portfólio e revisar as métricas de eficiência.
- Sim faça isso e ai vamos testar deixe tudo de maneira automática então Antes de cada resposta dele tudo roda e ele so usa os tokens necessárias sem perder a memória me avise quando terminar e vamos testar
- Qual nome dos 12 discípulos de Jesus?
- Você sabe todas nossas regras?

## Pendências e próximos passos
- Nenhuma pendência identificada no histórico recente.

## Últimos turnos
- ASSISTANT: Para testar o “Context Gatekeeper" agora mesmo, você grava o log e roda o script etc.
- USER: Sim faça isso e ai vamos testar deixe tudo de maneira automática então Antes de cada resposta dele tudo roda e ele so usa os tokens necessárias sem perder a memória me avise quando terminar e vamos testar
- USER: Qual nome dos 12 discípulos de Jesus?
- USER: Você sabe todas nossas regras?

### context/test-summary.md

# Context Gatekeeper
_Gerado: 2026-02-06T12:52:22+00:00_

## Resumo compacto
- Quero montar um plano para 2026.
- Você precisa decidir métricas e milestones antes de investir.
- Precisamos incluir Itaú no portfólio e revisar as métricas de eficiência.
- Confirmo que a carteira deve equilibrar liquidez e dividendos; revisar payout e ROY.
- Liste o que falta para finalizar a análise.

## Pendências e próximos passos
- Nenhuma pendência identificada no histórico recente.

## Últimos turnos
- ASSISTANT: Você precisa decidir métricas e milestones antes de investir.
- USER: Precisamos incluir Itaú no portfólio e revisar as métricas de eficiência.
- ASSISTANT: Confirmo que a carteira deve equilibrar liquidez e dividendos; revisar payout e ROY.
- USER: Liste o que falta para finalizar a análise.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davienzomq",
  "slug": "context-gatekeeper",
  "displayName": "Context Gatekeeper",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770385059455,
    "commit": "https://github.com/openclaw/skills/commit/9fe1c8cbea0805f7af87cc875fbc741c34a8c9fe"
  },
  "history": []
}
```

### context/history.txt

```text
USER: Quero montar um plano para 2026.
ASSISTANT: Você precisa decidir métricas e milestones antes de investir.
USER: Precisamos incluir Itaú no portfólio e revisar as métricas de eficiência.
ASSISTANT: Confirmo que a carteira deve equilibrar liquidez e dividendos; revisar payout e ROY.
USER: Liste o que falta para finalizar a análise.
USER: Como podemos testar essa primeira parte?
ASSISTANT: Para testar o “Context Gatekeeper" agora mesmo, você grava o log e roda o script etc.
USER: Sim faça isso e ai vamos testar deixe tudo de maneira automática então Antes de cada resposta dele tudo roda e ele so usa os tokens necessárias sem perder a memória me avise quando terminar e vamos testar
USER: Qual nome dos 12 discípulos de Jesus?
USER: Você sabe todas nossas regras?
```

### context/sample-history.txt

```text
USER: Quero montar um plano para 2026.
ASSISTANT: Você precisa decidir métricas e milestones antes de investir.
USER: Precisamos incluir Itaú no portfólio e revisar as métricas de eficiência.
ASSISTANT: Confirmo que a carteira deve equilibrar liquidez e dividendos; revisar payout e ROY.
USER: Liste o que falta para finalizar a análise.
```

### scripts/auto_monitor.py

```python
#!/usr/bin/env python3
"""Monitora o histórico e atualiza o resumo antes de cada resposta."""
import os
import subprocess
import sys
import time
from datetime import datetime

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HISTORY_PATH = os.path.join(BASE, "context", "history.txt")
SUMMARY_PATH = os.path.join(BASE, "context", "current-summary.md")
SCRIPT_PATH = os.path.join(BASE, "scripts", "context_gatekeeper.py")
LOG_PATH = os.path.join(BASE, "context", "auto-monitor.log")
CHECK_INTERVAL = 1.0


def log(message: str) -> None:
    now = datetime.now().isoformat(timespec="seconds")
    line = f"[{now}] {message}\n"
    with open(LOG_PATH, "a", encoding="utf-8") as handle:
        handle.write(line)
    print(line.strip(), flush=True)


def run_summary() -> None:
    args = [sys.executable, SCRIPT_PATH, "--history", HISTORY_PATH, "--summary", SUMMARY_PATH]
    log(f"Atualizando resumo ({' '.join(args)})")
    try:
        result = subprocess.run(args, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as exc:
        log(f"Erro ao gerar resumo: {exc} | stdout={exc.stdout.strip()} stderr={exc.stderr.strip()}")
    else:
        output = result.stdout.strip()
        if output:
            log("Resumo atualizado com sucesso")
            if output:
                log(f"Resumo (amostr): {output.splitlines()[0][:120]}...")
        else:
            log("Resumo gerado mas sem saída" )


def main() -> None:
    log("Iniciando monitor de histórico")
    last_mtime = None
    while True:
        if os.path.exists(HISTORY_PATH):
            try:
                mtime = os.path.getmtime(HISTORY_PATH)
            except OSError:
                mtime = None
            if mtime and mtime != last_mtime:
                last_mtime = mtime
                run_summary()
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
```

### scripts/context_gatekeeper.py

```python
#!/usr/bin/env python3
"""Gera resumo compacto e lista de pendências a partir do histórico de conversas."""
import argparse
import os
import re
import sys
from datetime import datetime, timezone

KEYWORDS = [
    "todo",
    "tarefa",
    "pendência",
    "próximo passo",
    "follow",
    "seguir",
    "action",
    "status",
    "pendentes",
    "continuar",
]

SENTENCE_SPLIT_PATTERN = r'(?<=[.!?])\s+'


def split_sentences(text: str) -> list[str]:
    sentences = [sent.strip() for sent in re.split(SENTENCE_SPLIT_PATTERN, text) if sent.strip()]
    return sentences


def parse_history(raw: str) -> list[dict]:
    entries = []
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        role, message = line.split(":", 1)
        entries.append({
            "role": role.strip().upper(),
            "text": message.strip(),
        })
    return entries


def collect_summary(entries: list[dict], limit: int) -> list[str]:
    sentences = []
    for entry in entries:
        sentences.extend(split_sentences(entry["text"]))
    if not sentences:
        return []
    if limit <= 0:
        return []
    if len(sentences) <= limit:
        return sentences
    half = limit // 2
    first_chunk = sentences[:half]
    last_chunk = sentences[-(limit - half) :]
    return first_chunk + last_chunk


def collect_pendencies(entries: list[dict], limit: int) -> list[str]:
    tasks = []
    for entry in entries:
        for sentence in split_sentences(entry["text"]):
            lowered = sentence.lower()
            if any(keyword in lowered for keyword in KEYWORDS):
                trimmed = sentence.strip()
                if trimmed and trimmed not in tasks:
                    tasks.append(trimmed)
    return tasks[:limit]


def format_recent(entries: list[dict], count: int) -> list[str]:
    recent = entries[-count:] if count > 0 else []
    formatted = [f"{entry['role']}: {entry['text']}" for entry in recent]
    return formatted


def build_markdown(summary: list[str], pendings: list[str], recent: list[str]) -> str:
    catalyst = datetime.now(timezone.utc).isoformat(timespec="seconds")
    sections = ["# Context Gatekeeper", f"_Gerado: {catalyst}_", ""]
    if summary:
        sections.append("## Resumo compacto")
        sections.extend(f"- {sent}" for sent in summary)
        sections.append("")
    else:
        sections.append("## Resumo compacto")
        sections.append("- Sem conteúdo suficiente para resumir.")
        sections.append("")
    if pendings:
        sections.append("## Pendências e próximos passos")
        sections.extend(f"- {task}" for task in pendings)
        sections.append("")
    else:
        sections.append("## Pendências e próximos passos")
        sections.append("- Nenhuma pendência identificada no histórico recente.")
        sections.append("")
    if recent:
        sections.append("## Últimos turnos")
        sections.extend(f"- {line}" for line in recent)
    else:
        sections.append("## Últimos turnos")
        sections.append("- Sem turnos registrados.")
    return "\n".join(sections)


def ensure_parent(path: str) -> None:
    parent = os.path.dirname(path)
    if parent and not os.path.exists(parent):
        os.makedirs(parent, exist_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compacta o histórico em um resumo token-friendly.")
    parser.add_argument("--history", help="Arquivo com as trocas (ROLE: texto).", type=str)
    parser.add_argument(
        "--summary",
        help="Arquivo de destino para o resumo (markdown).",
        type=str,
        default="skills/context-gatekeeper/context/current-summary.md",
    )
    parser.add_argument("--max-summary-sents", type=int, default=6)
    parser.add_argument("--max-recent-turns", type=int, default=4)
    parser.add_argument("--max-pendings", type=int, default=6)
    args = parser.parse_args()

    if args.history:
        try:
            with open(args.history, "r", encoding="utf-8") as handle:
                raw = handle.read()
        except FileNotFoundError:
            print(f"Histórico não encontrado: {args.history}")
            sys.exit(1)
    else:
        raw = sys.stdin.read()

    entries = parse_history(raw)
    summary_sentences = collect_summary(entries, args.max_summary_sents)
    pendings = collect_pendencies(entries, args.max_pendings)
    recent = format_recent(entries, args.max_recent_turns)

    output = build_markdown(summary_sentences, pendings, recent)
    ensure_parent(args.summary)
    with open(args.summary, "w", encoding="utf-8") as out:
        out.write(output)
    print(output)


if __name__ == "__main__":
    main()
```

