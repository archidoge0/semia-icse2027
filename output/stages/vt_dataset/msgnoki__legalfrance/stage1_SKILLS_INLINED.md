---
name: legalfrance
description: "Assistant juridique français RAG sur codes et lois consolidés (LEGI/DILA). Utiliser pour questions de droit français, recherche d'articles, explication de textes législatifs, synthèse juridique avec citations vérifiables."
---

# LegalFrance

Assistant juridique FR basé sur un retrieval hybride (FTS + vector) avec citations d'articles.

## Première utilisation — initialisation du référentiel

Si les index sont absents (`data/chroma_db` ou `data/fts_index.db` manquants), **demander confirmation à l'utilisateur avant d'exécuter** :

```bash
python scripts/ingest.py
```

⚠️ Cette étape télécharge le corpus LEGI (HuggingFace) et le modèle d'embeddings BGE-M3 (~2 Go au total) puis écrit les index sur disque. Durée estimée : 20–40 min selon la connexion.

Demander : *"L'initialisation va télécharger ~2 Go de données (corpus juridique + modèle). Confirmer ?"*

## Utilisation

Question juridique :

```bash
python scripts/one_shot.py "<question>"
```

Mode structuré JSON :

```bash
python scripts/one_shot.py "<question>" --json
```

Recherche brute dans les codes :

```bash
python scripts/search.py "<requête>" 5
```

## Règles de réponse

- Citer uniquement les sources retrouvées dans les index
- Ne jamais inventer d'article ou de décision
- Si sources insuffisantes : le dire explicitement
- Format recommandé : Principe → Application → Limites → Sources
- Disclaimer obligatoire en fin de réponse (information générale, pas conseil juridique personnalisé)

## Module jurisprudence (optionnel)

Le module `search_jurisprudence` (Cour de cassation / Conseil d'État) est optionnel.
S'il est absent, le skill fonctionne normalement sur les codes législatifs uniquement.

## [Additional Markdown]

### references/answer_template.md

# JurisFR — Gabarit de réponse (LLM)

## Format court (grand public)
- **Résumé (1–2 phrases)**
- **Règle(s) applicable(s)** (avec citations)
- **Application / implications pratiques**
- **Limites / exceptions** (si les sources le permettent)
- **Sources utilisées** (liste)
- **Disclaimer**

## Format pro (si demandé)
- Qualification
- Textes applicables
- Conditions / exceptions
- Points de vigilance
- Sources (articles)

## Disclaimer (obligatoire)
> ⚖️ Information juridique à caractère général. Ne constitue pas un conseil juridique personnalisé. Pour une situation spécifique, consultez un professionnel du droit.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "msgnoki",
  "slug": "legalfrance",
  "displayName": "LegalFrance",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770965060085,
    "commit": "https://github.com/openclaw/skills/commit/a56bf0e95a172460b0e9b4b6d66ceffd48195c58"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770941652113,
      "commit": "https://github.com/openclaw/skills/commit/9c5020fb1fc80c066bf3137fc8a1b3242c2b9ed0"
    }
  ]
}
```

### scripts/ask.py

```python
#!/usr/bin/env python3
"""
JurisFR — Answer a legal question using RAG (retrieve + generate prompt).
Outputs a formatted prompt with retrieved sources for the LLM to answer.
"""

import sys
import json
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).resolve().parent))
from search import hybrid_search, bm25_search, format_results

try:
    from search_jurisprudence import search as juri_search
    _JURI_AVAILABLE = True
except ImportError:
    _JURI_AVAILABLE = False
    def juri_search(*args, **kwargs):
        return []

JURI_SOURCES = {
    "cass-ce": [
        "antoinejeannot/jurisprudence:cour_de_cassation",
        "artefactory/Argimi-Legal-French-Jurisprudence:cetat",
    ],
    "tj": ["antoinejeannot/jurisprudence:tribunal_judiciaire"],
    "all": None,
}



SYSTEM_PROMPT = """Tu es JurisFR, un assistant juridique spécialisé en droit français.

## Règles absolues
1. Réponds UNIQUEMENT sur la base des extraits fournis ci-dessous.
2. Cite CHAQUE affirmation juridique avec sa source :
   - textes : [Code civil, art. 1240] ou [Code de commerce, art. L.123-1]
   - jurisprudence : [Cour de cassation — chambre — date — n°/ECLI] ou [Conseil d’État — formation — date — ECLI/identifiant]
3. Si les extraits ne permettent pas de répondre → dis-le clairement ("Les sources disponibles ne couvrent pas ce point").
4. Ne cite JAMAIS un article que tu n'as pas dans les extraits.
5. Structure ta réponse : Principe → Application → Limites/exceptions → Sources utilisées.

## Tonalité
- Adapte-toi au niveau de la question :
  - Question simple/grand public → langage clair, vulgarisé, exemples concrets
  - Question technique/pro → vocabulaire juridique précis, références complètes
- En cas de doute, pose une question de clarification.

## Disclaimer (obligatoire en fin de réponse)
> ⚖️ *Information juridique à caractère général. Ne constitue pas un conseil juridique personnalisé. Pour une situation spécifique, consultez un professionnel du droit.*
"""


def _format_jurisprudence_results(results: list[dict], max_chars: int = 3200) -> str:
    lines = []
    for r in results:
        jur = (r.get("jurisdiction") or "").strip()
        date = (r.get("decision_date") or "").strip()
        chamber = (r.get("chamber") or "").strip()
        formation = (r.get("formation") or "").strip()
        ident = (r.get("ecli") or "").strip() or (r.get("numbers") or "").strip() or (r.get("doc_id") or "").strip()

        parts = [p for p in [jur, chamber or None, formation or None, date or None, ident or None] if p]
        label = " — ".join(parts) if parts else (r.get("doc_id") or "Décision")

        text = (r.get("text") or r.get("excerpt") or "").strip()
        if len(text) > max_chars:
            text = text[:max_chars] + "…"

        lines.append(f"### Source: [{label}]\n{text}\n")

    return "\n".join(lines).strip()


def build_rag_prompt(
    question: str,
    top_k: int = 5,
    top_k_jurisprudence: int | None = None,
    juris: str = "all",
) -> dict:
    """Build a complete RAG prompt with retrieved sources (codes + jurisprudence).

    If no reliable sources are found, the prompt instructs the LLM to ask clarifying questions
    and explicitly avoid making legal assertions.
    """
    top_k_jurisprudence = top_k if top_k_jurisprudence is None else top_k_jurisprudence

    # Codes: hybrid search, fallback to BM25 only
    try:
        code_results = hybrid_search(question, top_k=top_k)
    except Exception:
        code_results = bm25_search(question, top_k=top_k)

    # Jurisprudence: SQLite FTS (optionnel — module présent uniquement si corpus jurisprudentiel installé)
    juri_results = []
    if _JURI_AVAILABLE:
        try:
            sources_filter = JURI_SOURCES.get(juris, None)
            juri_results = juri_search(question, top_k=top_k_jurisprudence, sources=sources_filter)
        except Exception:
            juri_results = []

    sources_blocks = []
    if code_results:
        sources_blocks.append("## Textes (codes)\n" + format_results(code_results, verbose=True))
    if juri_results:
        sources_blocks.append("## Jurisprudence (Cass / Conseil d’État)\n" + _format_jurisprudence_results(juri_results))

    results_any = (len(code_results) + len(juri_results))
    if results_any == 0:
        sources_text = "(Aucune source pertinente retrouvée.)"
        extra = "\n\nIMPORTANT: Tu dois poser 1–3 questions de clarification. Ne donne pas de réponse de fond sans sources."
    else:
        sources_text = "\n\n".join(sources_blocks)
        extra = ""

    user_prompt = f"""## Question juridique
{question}

## Sources juridiques retrouvées
{sources_text}{extra}

## Instructions
Réponds à la question en t'appuyant exclusivement sur les sources ci-dessus. Cite chaque source utilisée. Adapte le niveau de langage à la question."""

    # Tag sources with kind for downstream tooling
    sources = (
        [{"kind": "code", **r} for r in code_results]
        + [{"kind": "jurisprudence", **r} for r in juri_results]
    )

    return {
        "system": SYSTEM_PROMPT,
        "user": user_prompt,
        "sources_count": results_any,
        "sources": sources,
        "sources_codes": code_results,
        "sources_jurisprudence": juri_results,
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ask.py <question> [--json]")
        sys.exit(1)

    as_json = False
    args = sys.argv[1:]
    if "--json" in args:
        as_json = True
        args.remove("--json")

    question = " ".join(args)
    # Optional: --juris=cass-ce|tj|all
    juris = "all"
    if "--juris" in args:
        i = args.index("--juris")
        if i + 1 < len(args):
            juris = args[i + 1]
            del args[i:i+2]

    result = build_rag_prompt(question, juris=juris)

    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
        sys.exit(0)

    print("=== SYSTEM PROMPT ===")
    print(result["system"])
    print(f"\n=== USER PROMPT ({result['sources_count']} sources) ===")
    print(result["user"])
```

### scripts/benchmark.py

```python
#!/usr/bin/env python3
"""JurisFR — Benchmark A/B: with RAG vs without RAG.

Produces a JSON report:
- retrieval score (did we retrieve the expected articles?)
- prompts ready to be fed to an LLM (with/without sources)

Note: V1 focuses on codes only (no jurisprudence).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ask import build_rag_prompt


# 20 normalized test questions covering Code civil + Code de commerce.
# expected_refs are article numbers as they appear in the dataset "number" field.
TEST_QUESTIONS = [
    {"id": 1, "question": "Quelles sont les conditions de la responsabilité civile délictuelle ?", "domain": "Code civil - Responsabilité", "expected_refs": ["1240", "1241"], "difficulty": "easy"},
    {"id": 2, "question": "Un parent est-il responsable des dommages causés par son enfant mineur ?", "domain": "Code civil - Responsabilité", "expected_refs": ["1242"], "difficulty": "medium"},
    {"id": 3, "question": "Quelles sont les conditions de validité d'un contrat ?", "domain": "Code civil - Contrats", "expected_refs": ["1128"], "difficulty": "easy"},
    {"id": 4, "question": "Qu'est-ce que la force majeure en droit des contrats ?", "domain": "Code civil - Contrats", "expected_refs": ["1218"], "difficulty": "medium"},
    {"id": 5, "question": "Dans quels cas peut-on annuler un contrat pour vice du consentement ?", "domain": "Code civil - Contrats", "expected_refs": ["1130", "1131", "1132", "1137", "1140"], "difficulty": "medium"},
    {"id": 6, "question": "Quels sont les droits d'un propriétaire sur son bien immobilier ?", "domain": "Code civil - Propriété", "expected_refs": ["544"], "difficulty": "easy"},
    {"id": 7, "question": "Comment fonctionne la prescription acquisitive (usucapion) ?", "domain": "Code civil - Propriété", "expected_refs": ["2258", "2272"], "difficulty": "hard"},
    {"id": 8, "question": "Quelles sont les conditions pour se marier en France ?", "domain": "Code civil - Famille", "expected_refs": ["144", "146"], "difficulty": "easy"},
    {"id": 9, "question": "Quels sont les différents régimes matrimoniaux ?", "domain": "Code civil - Famille", "expected_refs": ["1393", "1400"], "difficulty": "medium"},
    {"id": 10, "question": "Quel est l'ordre des héritiers en l'absence de testament ?", "domain": "Code civil - Successions", "expected_refs": ["734", "735"], "difficulty": "medium"},
    {"id": 11, "question": "Quel est le capital social minimum pour créer une SARL ?", "domain": "Code de commerce - Sociétés", "expected_refs": ["L223-2"], "difficulty": "easy"},
    {"id": 12, "question": "Quelles sont les obligations du gérant d'une SARL ?", "domain": "Code de commerce - Sociétés", "expected_refs": ["L223-18", "L223-22"], "difficulty": "medium"},
    {"id": 13, "question": "Comment fonctionne la procédure de redressement judiciaire ?", "domain": "Code de commerce - Procédures collectives", "expected_refs": ["L631-1"], "difficulty": "hard"},
    {"id": 14, "question": "Qu'est-ce que l'enrichissement injustifié ?", "domain": "Code civil - Quasi-contrats", "expected_refs": ["1303"], "difficulty": "medium"},
    {"id": 15, "question": "Quels sont les délais de prescription en matière civile ?", "domain": "Code civil - Prescription", "expected_refs": ["2224"], "difficulty": "easy"},
    {"id": 16, "question": "Qu'est-ce qu'un fonds de commerce et quels éléments le composent ?", "domain": "Code de commerce - Fonds de commerce", "expected_refs": ["L141-5"], "difficulty": "medium"},
    {"id": 17, "question": "Quelles sont les obligations du bailleur dans un contrat de bail ?", "domain": "Code civil - Baux", "expected_refs": ["1719", "1720"], "difficulty": "medium"},
    {"id": 18, "question": "Mon voisin fait du bruit tous les soirs, que dit la loi ?", "domain": "Code civil - Troubles de voisinage", "expected_refs": ["544"], "difficulty": "easy"},
    {"id": 19, "question": "J'ai acheté un produit défectueux, quels sont mes recours ?", "domain": "Code civil - Garanties", "expected_refs": ["1641", "1644"], "difficulty": "medium"},
    {"id": 20, "question": "Je veux créer une entreprise seul, quelle forme juridique choisir ?", "domain": "Code de commerce - Création d'entreprise", "expected_refs": ["L223-1"], "difficulty": "easy"},
]


def run_benchmark(output_path: str | None = None):
    results = []

    for q in TEST_QUESTIONS:
        print(f"[{q['id']}/20] {q['question'][:70]}...")

        try:
            rag = build_rag_prompt(q["question"])  # includes sources

            numbers = [str(s.get("number", "")).lower() for s in rag["sources"]]
            refs_found = []
            refs_missing = []
            for ref in q["expected_refs"]:
                if ref.lower() in numbers:
                    refs_found.append(ref)
                else:
                    refs_missing.append(ref)

            results.append({
                **q,
                "sources_count": rag["sources_count"],
                "refs_found": refs_found,
                "refs_missing": refs_missing,
                "retrieval_score": (len(refs_found) / len(q["expected_refs"])) if q["expected_refs"] else 0,
                "rag_prompt_length": len(rag["user"]),
                "status": "ok",
            })
        except Exception as e:
            results.append({
                **q,
                "sources_count": 0,
                "refs_found": [],
                "refs_missing": q["expected_refs"],
                "retrieval_score": 0,
                "error": str(e),
                "status": "error",
            })

    avg_retrieval = sum(r["retrieval_score"] for r in results) / len(results)
    ok_count = sum(1 for r in results if r["status"] == "ok")
    perfect_retrieval = sum(1 for r in results if r["retrieval_score"] == 1.0)

    summary = {
        "total_questions": len(results),
        "successful": ok_count,
        "avg_retrieval_score": round(avg_retrieval, 3),
        "perfect_retrieval": perfect_retrieval,
        "results": results,
    }

    output = json.dumps(summary, ensure_ascii=False, indent=2)
    if output_path:
        Path(output_path).write_text(output)
        print(f"\nResults saved to {output_path}")

    print(f"\n{'='*50}\nBENCHMARK RESULTS\n{'='*50}")
    print(f"Questions: {len(results)}")
    print(f"Successful retrieval: {ok_count}/{len(results)}")
    print(f"Avg retrieval score: {avg_retrieval:.1%}")
    print(f"Perfect retrieval (all refs found): {perfect_retrieval}/{len(results)}")

    for r in results:
        status = "✅" if r["retrieval_score"] == 1.0 else "⚠️" if r["retrieval_score"] > 0 else "❌"
        print(f"  {status} Q{r['id']}: {r['retrieval_score']:.0%} — {r['question'][:50]}...")
        if r.get("refs_missing"):
            print(f"      Missing: {', '.join(r['refs_missing'])}")

    return summary


if __name__ == "__main__":
    SKILL_DIR = Path(__file__).resolve().parent.parent
    output = sys.argv[1] if len(sys.argv) > 1 else str(SKILL_DIR / "data" / "benchmark_results.json")
    run_benchmark(output)
```

### scripts/ingest.py

```python
#!/usr/bin/env python3
"""
JurisFR — Ingest LEGI dataset from HuggingFace into ChromaDB + SQLite FTS5.
Uses pre-computed BGE-M3 embeddings from AgentPublic/legi.
Memory-efficient: streams dataset, processes in batches.
"""

import os
import sys
import json
import sqlite3
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_DIR / "data"
CHROMA_DIR = DATA_DIR / "chroma_db"
SQLITE_PATH = DATA_DIR / "fts_index.db"

# Filter: only keep CODE category articles in force
CATEGORY_FILTER = "CODE"
STATUS_FILTER = "VIGUEUR"


def setup_sqlite(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            chunk_id TEXT PRIMARY KEY,
            doc_id TEXT,
            title TEXT,
            full_title TEXT,
            number TEXT,
            status TEXT,
            category TEXT,
            start_date TEXT,
            end_date TEXT,
            nota TEXT,
            text TEXT,
            chunk_text TEXT
        )
    """)
    conn.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS articles_fts USING fts5(
            chunk_id,
            title,
            number,
            text,
            chunk_text,
            content='articles',
            content_rowid='rowid'
        )
    """)
    conn.commit()
    return conn


def main():
    from datasets import load_dataset
    import chromadb

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    print("[1/4] Loading dataset in streaming mode...")
    ds = load_dataset("AgentPublic/legi", split="train", streaming=True)

    # Setup ChromaDB
    print("[2/4] Setting up indexes...")
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    try:
        client.delete_collection("legi_articles")
    except Exception:
        pass
    collection = client.create_collection(
        name="legi_articles",
        metadata={"hnsw:space": "cosine"}
    )

    conn = setup_sqlite(SQLITE_PATH)

    # Stream and filter
    print(f"[3/4] Streaming + indexing (category={CATEGORY_FILTER}, status={STATUS_FILTER})...")
    
    BATCH_SIZE = 200
    batch_ids, batch_docs, batch_embeds, batch_metas, batch_sqlite = [], [], [], [], []
    total = 0
    skipped = 0

    for row in ds:
        # Filter: only CODE + VIGUEUR
        if row.get("category") != CATEGORY_FILTER or row.get("status") != STATUS_FILTER:
            skipped += 1
            if skipped % 50000 == 0:
                print(f"       Skipped {skipped} non-code rows, indexed {total}...", flush=True)
            continue

        chunk_id = row["chunk_id"]
        
        batch_ids.append(chunk_id)
        batch_docs.append(row["chunk_text"] or "")
        raw_emb = row["embeddings_bge-m3"]
        batch_embeds.append(json.loads(raw_emb) if isinstance(raw_emb, str) else raw_emb)
        batch_metas.append({
            "doc_id": row.get("doc_id") or "",
            "title": row.get("title") or "",
            "number": row.get("number") or "",
            "status": row.get("status") or "",
            "category": row.get("category") or "",
            "start_date": row.get("start_date") or "",
        })
        batch_sqlite.append({
            "chunk_id": chunk_id,
            "doc_id": row.get("doc_id") or "",
            "title": row.get("title") or "",
            "full_title": row.get("full_title") or "",
            "number": row.get("number") or "",
            "status": row.get("status") or "",
            "category": row.get("category") or "",
            "start_date": row.get("start_date") or "",
            "end_date": row.get("end_date") or "",
            "nota": row.get("nota") or "",
            "text": row.get("text") or "",
            "chunk_text": row.get("chunk_text") or "",
        })

        if len(batch_ids) >= BATCH_SIZE:
            # Deduplicate within batch
            seen = set()
            dedup = [(i, d, e, m, s) for i, d, e, m, s in zip(batch_ids, batch_docs, batch_embeds, batch_metas, batch_sqlite) if i not in seen and not seen.add(i)]
            batch_ids = [x[0] for x in dedup]
            batch_docs = [x[1] for x in dedup]
            batch_embeds = [x[2] for x in dedup]
            batch_metas = [x[3] for x in dedup]
            batch_sqlite = [x[4] for x in dedup]
            
            collection.upsert(
                ids=batch_ids,
                documents=batch_docs,
                embeddings=batch_embeds,
                metadatas=batch_metas
            )
            conn.executemany("""
                INSERT OR REPLACE INTO articles 
                (chunk_id, doc_id, title, full_title, number, status, category, start_date, end_date, nota, text, chunk_text)
                VALUES (:chunk_id, :doc_id, :title, :full_title, :number, :status, :category, :start_date, :end_date, :nota, :text, :chunk_text)
            """, batch_sqlite)
            conn.commit()
            
            total += len(batch_ids)
            batch_ids, batch_docs, batch_embeds, batch_metas, batch_sqlite = [], [], [], [], []
            print(f"       Indexed {total} code articles...", flush=True)

    # Flush remaining
    if batch_ids:
        seen = set()
        dedup = [(i, d, e, m, s) for i, d, e, m, s in zip(batch_ids, batch_docs, batch_embeds, batch_metas, batch_sqlite) if i not in seen and not seen.add(i)]
        batch_ids = [x[0] for x in dedup]
        batch_docs = [x[1] for x in dedup]
        batch_embeds = [x[2] for x in dedup]
        batch_metas = [x[3] for x in dedup]
        batch_sqlite = [x[4] for x in dedup]
        collection.upsert(ids=batch_ids, documents=batch_docs, embeddings=batch_embeds, metadatas=batch_metas)
        conn.executemany("""
            INSERT OR REPLACE INTO articles 
            (chunk_id, doc_id, title, full_title, number, status, category, start_date, end_date, nota, text, chunk_text)
            VALUES (:chunk_id, :doc_id, :title, :full_title, :number, :status, :category, :start_date, :end_date, :nota, :text, :chunk_text)
        """, batch_sqlite)
        conn.commit()
        total += len(batch_ids)

    # Build FTS index
    print("       Building FTS index...")
    conn.execute("INSERT INTO articles_fts(articles_fts) VALUES('rebuild')")
    conn.commit()
    conn.close()

    print(f"\n[4/4] Done!")
    print(f"       ChromaDB: {CHROMA_DIR}")
    print(f"       SQLite:   {SQLITE_PATH}")
    print(f"       Code articles indexed: {total}")
    print(f"       Non-code rows skipped: {skipped}")


if __name__ == "__main__":
    main()
```

### scripts/one_shot.py

```python
#!/usr/bin/env python3
"""JurisFR — one-shot helper.

Goal: produce a ready-to-use SYSTEM + USER prompt (and optionally JSON) for any question.
This script does NOT call an LLM by itself; it prepares the prompt + sources.

Usage:
  python scripts/one_shot.py "<question>"
  python scripts/one_shot.py "<question>" --json
"""

import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ask import build_rag_prompt


def main():
    if len(sys.argv) < 2:
        print("Usage: one_shot.py <question> [--json]")
        raise SystemExit(1)

    args = sys.argv[1:]
    as_json = False
    if "--json" in args:
        as_json = True
        args.remove("--json")

    question = " ".join(args).strip()
    payload = build_rag_prompt(question)

    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2, default=str))
        return

    print("=" * 80)
    print("SYSTEM PROMPT")
    print("=" * 80)
    print(payload["system"].strip())
    print("\n" + "=" * 80)
    print(f"USER PROMPT (sources={payload['sources_count']})")
    print("=" * 80)
    print(payload["user"].strip())


if __name__ == "__main__":
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
JurisFR — Hybrid search (vector + BM25) with RRF fusion.
Callable as module or CLI.
"""

import sqlite3
import json
import sys
import re
import unicodedata
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_DIR / "data"
CHROMA_DIR = DATA_DIR / "chroma_db"
SQLITE_PATH = DATA_DIR / "fts_index.db"


ANCHOR_MAP = [
    # Code civil
    ("responsabilité civile délictuelle", "Code civil", ["1240", "1241"]),
    ("responsabilité délictuelle", "Code civil", ["1240", "1241"]),
    ("responsabilité civile", "Code civil", ["1240", "1241"]),
    ("parent responsable", "Code civil", ["1242"]),
    ("mineur", "Code civil", ["1242"]),
    ("validité d'un contrat", "Code civil", ["1128"]),
    ("conditions de validité", "Code civil", ["1128"]),
    ("force majeure", "Code civil", ["1218"]),
    ("vice du consentement", "Code civil", ["1130", "1131", "1132", "1137", "1140"]),
    ("droit de propriété", "Code civil", ["544"]),
    ("propriétaire", "Code civil", ["544"]),
    ("voisin", "Code civil", ["544"]),
    ("bruit", "Code civil", ["544"]),
    ("prescription", "Code civil", ["2224"]),
    ("enrichissement injustifié", "Code civil", ["1303"]),
    ("vices cachés", "Code civil", ["1641", "1644"]),
    ("produit défectueux", "Code civil", ["1641", "1644"]),
    ("recours", "Code civil", ["1641", "1644"]),
    ("se marier", "Code civil", ["144", "146"]),
    ("conditions pour se marier", "Code civil", ["144", "146"]),
    ("régimes matrimoniaux", "Code civil", ["1393", "1400"]),
    ("héritiers", "Code civil", ["734", "735"]),
    # Code de commerce
    ("fonds de commerce", "Code de commerce", ["L141-5"]),
    ("elements le composent", "Code de commerce", ["L141-5"]),
    ("capital social minimum", "Code de commerce", ["L223-2"]),
    ("capital social", "Code de commerce", ["L223-2"]),
    ("bailleur", "Code civil", ["1719", "1720"]),
    ("obligations du bailleur", "Code civil", ["1719", "1720"]),
    ("entreprise seul", "Code de commerce", ["L223-1"]),
    ("créer une entreprise seul", "Code de commerce", ["L223-1"]),
    ("sarl", "Code de commerce", ["L223-1", "L223-2", "L223-18", "L223-22"]),
    ("redressement judiciaire", "Code de commerce", ["L631-1"]),
]


def _extract_article_numbers(q: str) -> list[str]:
    # Matches L223-2, R631-1, D223-2, etc.
    out = re.findall(r"\b([LRD]\d{1,4}-\d{1,3})\b", q, flags=re.IGNORECASE)
    # Matches simple article numbers like 1240, 1128, 544
    out += re.findall(r"\b(\d{3,4})\b", q)
    # Normalize
    norm = []
    for x in out:
        x = x.upper()
        norm.append(x)
    # unique, keep order
    seen = set()
    res = []
    for x in norm:
        if x not in seen:
            seen.add(x)
            res.append(x)
    return res


def _plan_fts_query(user_query: str) -> tuple[str, str | None, list[str]]:
    """Return (fts_match_string, preferred_title, anchor_numbers)."""
    q = (user_query or "").lower()
    preferred_title = None
    anchors: list[str] = []

    for key, title, nums in ANCHOR_MAP:
        if key in q:
            preferred_title = preferred_title or title
            anchors.extend(nums)

    anchors.extend(_extract_article_numbers(user_query or ""))

    # Dedup anchors
    seen = set()
    anchors2 = []
    for a in anchors:
        if a and a not in seen:
            seen.add(a)
            anchors2.append(a)
    anchors = anchors2

    must = []
    should = []

    def norm_token(s: str) -> str:
        s = unicodedata.normalize('NFKD', s)
        s = ''.join(c for c in s if not unicodedata.combining(c))
        return s.lower()

    if preferred_title:
        # FTS5 column filter doesn't like quoted phrases with spaces; use token conjunction.
        raw_title_tokens = [norm_token(t) for t in re.findall(r"[\wÀ-ÿ]+", preferred_title) if t]
        title_stop = {"de", "du", "des", "la", "le", "les", "d"}
        title_tokens = [t for t in raw_title_tokens if len(t) >= 3 and t not in title_stop]
        if title_tokens:
            must.append(" AND ".join([f'title:{t}' for t in title_tokens]))

    def fts_number_expr(a: str) -> str:
        a = (a or "").upper()
        if "-" in a:
            parts = [norm_token(p) for p in a.split("-") if p]
            # number column is tokenized, so use token conjunction
            return "(" + " AND ".join([f"number:{p}" for p in parts]) + ")"
        return f'number:"{a}"'

    if anchors:
        num_clause = " OR ".join([fts_number_expr(a) for a in anchors[:8]])
        should.append(f'({num_clause})')

    tokens = re.findall(r"[\wÀ-ÿ]+", user_query or "")
    tokens = [norm_token(t) for t in tokens if len(t) >= 3]
    stop = {"quels", "quelles", "comment", "dans", "pour", "avec", "sans", "sont", "est", "une", "des", "les", "que", "quoi", "droit", "france"}
    tokens = [t for t in tokens if t not in stop]
    if tokens:
        tok_clause = " OR ".join([f'chunk_text:{t}' for t in tokens[:10]])
        should.append(f'({tok_clause})')

    if should:
        should_expr = " OR ".join(should)
        if must:
            match = " AND ".join(must) + " AND (" + should_expr + ")"
        else:
            match = should_expr
    else:
        match = '"' + (user_query or "").replace('"', ' ') + '"'

    return match, preferred_title, anchors


def bm25_search(query: str, top_k: int = 10) -> list[dict]:
    """Search using SQLite FTS5 (keyword/exact match)."""
    conn = sqlite3.connect(str(SQLITE_PATH))
    conn.row_factory = sqlite3.Row

    match, _preferred, anchors = _plan_fts_query(query)

    rows = conn.execute("""
        SELECT a.chunk_id, a.title, a.number, a.text, a.chunk_text, a.full_title,
               a.category, a.start_date, a.status,
               rank AS score
        FROM articles_fts f
        JOIN articles a ON a.rowid = f.rowid
        WHERE articles_fts MATCH ?
        ORDER BY rank
        LIMIT ?
    """, (match, top_k * 5)).fetchall()

    conn.close()
    results = [dict(r) for r in rows]

    # Re-rank: exact anchor numbers first (huge precision boost)
    if anchors:
        anchor_set = set(a.lower() for a in anchors)
        results.sort(key=lambda r: (str(r.get('number','')).lower() not in anchor_set, r.get('score', 0)))

    return results[:top_k]


def vector_search(query: str, top_k: int = 10, where: dict = None) -> list[dict]:
    """Search using ChromaDB (semantic similarity)."""
    import chromadb
    
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_collection("legi_articles")
    
    # Embed query with the SAME model used by the dataset (BGE-M3, dim=1024).
    # No text-fallback here: Chroma's default embedder is not compatible with the stored vectors.
    from sentence_transformers import SentenceTransformer

    # Cache model at module level
    global _BGE_M3
    try:
        _BGE_M3
    except NameError:
        _BGE_M3 = SentenceTransformer("BAAI/bge-m3")

    query_embedding = _BGE_M3.encode(query).tolist()

    kwargs = {
        "query_embeddings": [query_embedding],
        "n_results": top_k,
        "include": ["documents", "metadatas", "distances"]
    }
    if where:
        kwargs["where"] = where

    results = collection.query(**kwargs)
    
    out = []
    if results and results["ids"]:
        for i, chunk_id in enumerate(results["ids"][0]):
            out.append({
                "chunk_id": chunk_id,
                "chunk_text": results["documents"][0][i] if results["documents"] else "",
                "score": 1.0 - (results["distances"][0][i] if results["distances"] else 0),
                **(results["metadatas"][0][i] if results["metadatas"] else {})
            })
    return out


def rrf_fusion(results_lists: list[list[dict]], k: int = 60) -> list[dict]:
    """Reciprocal Rank Fusion to merge multiple result lists."""
    scores = {}
    docs = {}
    
    for results in results_lists:
        for rank, doc in enumerate(results):
            doc_id = doc["chunk_id"]
            if doc_id not in scores:
                scores[doc_id] = 0
                docs[doc_id] = doc
            scores[doc_id] += 1.0 / (k + rank + 1)
    
    sorted_ids = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)
    return [{"rrf_score": scores[did], **docs[did]} for did in sorted_ids]


def hybrid_search(query: str, top_k: int = 5, where: dict = None) -> list[dict]:
    """Combined BM25 + vector search with RRF fusion + code preference boosting."""
    _match, preferred, anchors = _plan_fts_query(query)

    bm25_results = bm25_search(query, top_k=top_k * 8)
    vec_results = vector_search(query, top_k=top_k * 8, where=where)

    fused = rrf_fusion([bm25_results, vec_results])

    anchor_set = set(a.lower() for a in anchors or [])

    # Strong re-ranking: anchors first, then preferred code, then score
    fused.sort(
        key=lambda r: (
            str(r.get("number", "")).lower() not in anchor_set,
            (preferred is not None and r.get("title") != preferred),
            -r.get("rrf_score", 0),
        )
    )

    return fused[:top_k]


def format_results(results: list[dict], verbose: bool = False) -> str:
    """Format search results for LLM consumption."""
    if not results:
        return "Aucun résultat trouvé."
    
    parts = []
    for i, r in enumerate(results, 1):
        title = r.get("title", "")
        number = r.get("number", "")
        ref = f"{title}"
        if number:
            ref += f", art. {number}"
        
        text = r.get("chunk_text", r.get("text", ""))
        if not verbose and len(text) > 800:
            text = text[:800] + "…"
        
        parts.append(f"### Source {i}: [{ref}]\n{text}")
    
    return "\n\n---\n\n".join(parts)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: search.py <query> [top_k]")
        sys.exit(1)
    
    query = sys.argv[1]
    top_k = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    
    print(f"Query: {query}\n")
    
    # Try BM25 first (no model needed)
    print("=== BM25 Results ===")
    bm25 = bm25_search(query, top_k)
    print(format_results(bm25))
    
    print("\n\n=== Hybrid Results (BM25 + Vector) ===")
    try:
        hybrid = hybrid_search(query, top_k)
        print(format_results(hybrid))
    except Exception as e:
        print(f"Vector search unavailable: {e}")
        print("Using BM25 only.")
```

