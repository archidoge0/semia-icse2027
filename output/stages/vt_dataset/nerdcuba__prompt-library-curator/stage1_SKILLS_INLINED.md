---
name: prompt-library-curator
description: "Curate multi-category prompt libraries in EN/ES with basic/pro levels and export in Markdown/JSON/CSV. Use when users want prompt packs, prompt catalogs, or reusable prompt templates across popular categories (marketing, sales, dev, design, SEO, productivity, HR, finance). Include a note to request more categories or improvements."
---

# Prompt Library Curator

## What this skill does
- Curates prompt packs by **category** and **level** (Basic/Pro).
- Outputs in **Markdown, JSON, CSV**.
- Supports **EN/ES**.

## Default categories (most demanded)
- Marketing, Sales, Development, Design, SEO, Productivity, HR, Finance.

> Tell users: “If you want more categories or improvements, ask and I’ll expand the library.”

## How to use
1) Ask for target categories (or use defaults).
2) Ask for languages (EN/ES) and level (Basic/Pro or both).
3) Generate outputs using references:
   - Markdown: `references/prompts.md`
   - JSON: `references/prompts.json`
   - CSV: `references/prompts.csv`

## Output guidance
- Keep prompts short and reusable.
- Include placeholders like {product}, {audience}, {tone}.
- Provide both Basic and Pro versions.

## [Additional Markdown]

### references/prompts.md

# Prompt Library (EN/ES) — Basic/Pro

## Marketing
**EN • Basic**
- Write a short product description for {product} aimed at {audience} in a {tone} tone.
**EN • Pro**
- Create a 3‑section landing page outline for {product} targeting {audience}. Include hero, benefits, and CTA.

**ES • Básico**
- Escribe una breve descripción de {product} para {audience} con tono {tone}.
**ES • Pro**
- Crea un esquema de landing de 3 secciones para {product} dirigido a {audience}. Incluye hero, beneficios y CTA.

## Sales
**EN • Basic**
- Draft a first‑touch sales email for {product} to {audience}.
**EN • Pro**
- Create a 3‑email outreach sequence for {product} with subject lines and follow‑ups.

**ES • Básico**
- Redacta un email de primer contacto para {product} dirigido a {audience}.
**ES • Pro**
- Crea una secuencia de 3 emails para {product} con asuntos y follow‑ups.

## Development
**EN • Basic**
- Explain how to implement {feature} in {language} with a short example.
**EN • Pro**
- Design a robust architecture for {app} including auth, storage, and deployment.

**ES • Básico**
- Explica cómo implementar {feature} en {language} con un ejemplo corto.
**ES • Pro**
- Diseña una arquitectura robusta para {app} incluyendo auth, storage y despliegue.

## Design
**EN • Basic**
- Suggest a color palette for {brand} with 5 hex codes.
**EN • Pro**
- Create a UI style guide for {product} (colors, typography, spacing, components).

**ES • Básico**
- Sugiere una paleta para {brand} con 5 códigos hex.
**ES • Pro**
- Crea una guía de estilo UI para {product} (colores, tipografía, espaciado, componentes).

## SEO
**EN • Basic**
- Write a meta title and meta description for {page} targeting {keyword}.
**EN • Pro**
- Build an SEO content outline for {topic} with headings and search intent.

**ES • Básico**
- Escribe un meta título y meta descripción para {page} orientado a {keyword}.
**ES • Pro**
- Crea un outline SEO para {topic} con headings e intención de búsqueda.

## Productivity
**EN • Basic**
- Summarize this text into 5 bullet points: {text}.
**EN • Pro**
- Turn these notes into an action plan with owners and due dates: {notes}.

**ES • Básico**
- Resume este texto en 5 bullets: {text}.
**ES • Pro**
- Convierte estas notas en un plan de acción con responsables y fechas: {notes}.

## HR
**EN • Basic**
- Draft a job description for {role} with key responsibilities.
**EN • Pro**
- Create an interview question set for {role} focused on {skills}.

**ES • Básico**
- Redacta una descripción de puesto para {role} con responsabilidades clave.
**ES • Pro**
- Crea un set de preguntas de entrevista para {role} enfocadas en {skills}.

## Finance
**EN • Basic**
- Summarize the key points from this report: {report}.
**EN • Pro**
- Create a monthly budget plan for {business} including revenue, costs, and targets.

**ES • Básico**
- Resume los puntos clave de este informe: {report}.
**ES • Pro**
- Crea un plan de presupuesto mensual para {business} con ingresos, costos y objetivos.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nerdcuba",
  "slug": "prompt-library-curator",
  "displayName": "Prompt Library Curator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770680611396,
    "commit": "https://github.com/openclaw/skills/commit/997eb3caa24f9232f8b61ad138a587386e791ad1"
  },
  "history": []
}
```

### references/prompts.csv

```csv
category,language,level,prompt
Marketing,en,basic,"Write a short product description for {product} aimed at {audience} in a {tone} tone."
Marketing,en,pro,"Create a 3‑section landing page outline for {product} targeting {audience}. Include hero, benefits, and CTA."
Marketing,es,basic,"Escribe una breve descripción de {product} para {audience} con tono {tone}."
Marketing,es,pro,"Crea un esquema de landing de 3 secciones para {product} dirigido a {audience}. Incluye hero, beneficios y CTA."
Sales,en,basic,"Draft a first‑touch sales email for {product} to {audience}."
Sales,en,pro,"Create a 3‑email outreach sequence for {product} with subject lines and follow‑ups."
Sales,es,basic,"Redacta un email de primer contacto para {product} dirigido a {audience}."
Sales,es,pro,"Crea una secuencia de 3 emails para {product} con asuntos y follow‑ups."
Development,en,basic,"Explain how to implement {feature} in {language} with a short example."
Development,en,pro,"Design a robust architecture for {app} including auth, storage, and deployment."
Development,es,basic,"Explica cómo implementar {feature} en {language} con un ejemplo corto."
Development,es,pro,"Diseña una arquitectura robusta para {app} incluyendo auth, storage y despliegue."
Design,en,basic,"Suggest a color palette for {brand} with 5 hex codes."
Design,en,pro,"Create a UI style guide for {product} (colors, typography, spacing, components)."
Design,es,basic,"Sugiere una paleta para {brand} con 5 códigos hex."
Design,es,pro,"Crea una guía de estilo UI para {product} (colores, tipografía, espaciado, componentes)."
SEO,en,basic,"Write a meta title and meta description for {page} targeting {keyword}."
SEO,en,pro,"Build an SEO content outline for {topic} with headings and search intent."
SEO,es,basic,"Escribe un meta título y meta descripción para {page} orientado a {keyword}."
SEO,es,pro,"Crea un outline SEO para {topic} con headings e intención de búsqueda."
Productivity,en,basic,"Summarize this text into 5 bullet points: {text}."
Productivity,en,pro,"Turn these notes into an action plan with owners and due dates: {notes}."
Productivity,es,basic,"Resume este texto en 5 bullets: {text}."
Productivity,es,pro,"Convierte estas notas en un plan de acción con responsables y fechas: {notes}."
HR,en,basic,"Draft a job description for {role} with key responsibilities."
HR,en,pro,"Create an interview question set for {role} focused on {skills}."
HR,es,basic,"Redacta una descripción de puesto para {role} con responsabilidades clave."
HR,es,pro,"Crea un set de preguntas de entrevista para {role} enfocadas en {skills}."
Finance,en,basic,"Summarize the key points from this report: {report}."
Finance,en,pro,"Create a monthly budget plan for {business} including revenue, costs, and targets."
Finance,es,basic,"Resume los puntos clave de este informe: {report}."
Finance,es,pro,"Crea un plan de presupuesto mensual para {business} con ingresos, costos y objetivos."
```

### references/prompts.json

```json
{
  "categories": [
    {
      "name": "Marketing",
      "prompts": {
        "en": {
          "basic": "Write a short product description for {product} aimed at {audience} in a {tone} tone.",
          "pro": "Create a 3‑section landing page outline for {product} targeting {audience}. Include hero, benefits, and CTA."
        },
        "es": {
          "basic": "Escribe una breve descripción de {product} para {audience} con tono {tone}.",
          "pro": "Crea un esquema de landing de 3 secciones para {product} dirigido a {audience}. Incluye hero, beneficios y CTA."
        }
      }
    },
    {
      "name": "Sales",
      "prompts": {
        "en": {
          "basic": "Draft a first‑touch sales email for {product} to {audience}.",
          "pro": "Create a 3‑email outreach sequence for {product} with subject lines and follow‑ups."
        },
        "es": {
          "basic": "Redacta un email de primer contacto para {product} dirigido a {audience}.",
          "pro": "Crea una secuencia de 3 emails para {product} con asuntos y follow‑ups."
        }
      }
    },
    {
      "name": "Development",
      "prompts": {
        "en": {
          "basic": "Explain how to implement {feature} in {language} with a short example.",
          "pro": "Design a robust architecture for {app} including auth, storage, and deployment."
        },
        "es": {
          "basic": "Explica cómo implementar {feature} en {language} con un ejemplo corto.",
          "pro": "Diseña una arquitectura robusta para {app} incluyendo auth, storage y despliegue."
        }
      }
    },
    {
      "name": "Design",
      "prompts": {
        "en": {
          "basic": "Suggest a color palette for {brand} with 5 hex codes.",
          "pro": "Create a UI style guide for {product} (colors, typography, spacing, components)."
        },
        "es": {
          "basic": "Sugiere una paleta para {brand} con 5 códigos hex.",
          "pro": "Crea una guía de estilo UI para {product} (colores, tipografía, espaciado, componentes)."
        }
      }
    },
    {
      "name": "SEO",
      "prompts": {
        "en": {
          "basic": "Write a meta title and meta description for {page} targeting {keyword}.",
          "pro": "Build an SEO content outline for {topic} with headings and search intent."
        },
        "es": {
          "basic": "Escribe un meta título y meta descripción para {page} orientado a {keyword}.",
          "pro": "Crea un outline SEO para {topic} con headings e intención de búsqueda."
        }
      }
    },
    {
      "name": "Productivity",
      "prompts": {
        "en": {
          "basic": "Summarize this text into 5 bullet points: {text}.",
          "pro": "Turn these notes into an action plan with owners and due dates: {notes}."
        },
        "es": {
          "basic": "Resume este texto en 5 bullets: {text}.",
          "pro": "Convierte estas notas en un plan de acción con responsables y fechas: {notes}."
        }
      }
    },
    {
      "name": "HR",
      "prompts": {
        "en": {
          "basic": "Draft a job description for {role} with key responsibilities.",
          "pro": "Create an interview question set for {role} focused on {skills}."
        },
        "es": {
          "basic": "Redacta una descripción de puesto para {role} con responsabilidades clave.",
          "pro": "Crea un set de preguntas de entrevista para {role} enfocadas en {skills}."
        }
      }
    },
    {
      "name": "Finance",
      "prompts": {
        "en": {
          "basic": "Summarize the key points from this report: {report}.",
          "pro": "Create a monthly budget plan for {business} including revenue, costs, and targets."
        },
        "es": {
          "basic": "Resume los puntos clave de este informe: {report}.",
          "pro": "Crea un plan de presupuesto mensual para {business} con ingresos, costos y objetivos."
        }
      }
    }
  ]
}
```

