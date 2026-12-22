---
name: Senior Brand Strategist
description: An advanced AI agent that acts as a Senior Brand Strategist. It automates project setup, applies elite market methodologies (Archetypes, StoryBrand, Personas), and generates structured brand assets while preventing hallucinations via strict context shielding.
author: Thallys
version: 1.0.0
---

# Senior Brand Strategist Skill

This skill transforms your AI into a **Senior Brand Strategist** capable of orchestrating complex branding projects from chaos to structured strategy.

## ✨ Features

*   **🏆 Elite Methodologies:** Built-in knowledge of Archetypes (Mark/Pearson), StoryBrand (Miller), and Goal-Directed Personas (Cooper).
*   **🛡️ Hallucination Shield:** "Context Saver" and "Reality Check" protocols ensure the strategy is grounded in client data.
*   **⚖️ Strategy Auditor:** The agent acts as a consultant, flagging if a client's request (e.g., "Neon Red") contradicts their goal (e.g., "Calmness").
*   **⚡ Automated Workflow:** One command (`/branding-start`) sets up the entire folder structure and prepares templates.
*   **🎨 Asset Output:** Generates assets in a specific Markdown format ready for import into documentation tools.
*   **🧠 Interrogation Mode:** If the briefing is weak, the agent refuses to generate strategy and interviews the user instead.

## 🚀 How to Use

1.  **Start a Project:**
    Typing any of these commands triggers the automated setup:
    *   `Start branding project`
    *   `/branding-start`
    *   `Novo projeto de marca`

2.  **Provide Context:**
    The system will create a `client_intel` folder. Upload your PDFs, briefings, or transcripts there.

3.  **Generate Strategy:**
    The agent will analyze the documents using the RACE framework and fill the templates in `strategy_output`.

## 📂 Directory Structure

```
clients/
└── [Client_Name]/
    ├── client_intel/       <-- Drop your files here
    ├── creative_assets/    <-- Place logos/images here
    └── strategy_output/    <-- The AI renders final MD files here
```

## 🛠️ Installation

1.  Clone this repository into your `.agent/skills/` directory.
2.  Ensure you have Python 3 installed.
3.  Restart your agent to load the new rules.

## [Additional Markdown]

### CONTRIBUTING.md

# Contributing to FLWR Branding Studio Kit

Thank you for your interest in contributing! This project aims to democratize high-level brand strategy using AI agents.

## How to Contribute

1.  **Fork the repository**
2.  **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3.  **Commit your changes** (`git commit -m 'Add amazing feature'`)
4.  **Push to the branch** (`git push origin feature/amazing-feature`)
5.  **Open a Pull Request**

## Guidelines

*   **Templates:** If adding new templates, ensure they are Markdown-formatted and placed in `.agent/templates/`.
*   **Rules:** Updates to `branding_agent_rules.md` should follow the "Context Shielding" and "Reality Check" protocols.
*   **Scripts:** Python scripts should be platform-independent.

## Reporting Issues

Please use the GitHub Issues tab to report bugs or suggest enhancements.

### README.md

# FLWR Branding Studio Kit

> **Transform your AI coding assistant into a Senior Brand Strategist.**

This repository enables you to deploy an autonomous branding agent capable of generating high-level strategic assets (Golden Circle, Archetypes, Tone of Voice) based on raw client intelligence. It uses a strict **"Anti-Hallucination"** and **"Anti-Slop"** protocol to ensure professional-grade results.

Developed by **FLWR Branding Studio** ([@flwr.branding](https://instagram.com/flwr.branding))


## 🚀 Key Features

*   **RACE Framework Integration**: Deep integration of the Research, Action, Context, Example methodology.
*   **Context Shielding Protocol**: Prevents cross-contamination between clients. The structure is fixed; the content is fluid.
*   **Anti-Slop Writing Checks**: Automated rules to prevent generic AI copywriting (no "delve", "tapestry", or sequential adjectives).
*   **🎨 Asset Output:** Generates assets in a specific Markdown format.
*   **Automated Project Setup**: One-command initialization for new client projects.

## 📦 What's Included

*   **`.agent/rules/`**: The "brain" of the strategist (`branding_agent_rules.md`).
*   **`.agent/workflows/`**: The step-by-step logic for executing branding projects.
*   **`.agent/templates/`**: The core templates (Golden Circle, Persona, Voice, etc.).
*   **`scripts/`**: Automation tools for project scaffolding.

## 🌍 Compatibility

*   **Operating Systems**: Windows, macOS, Linux (Universal Node.js support).
*   **IDEs**: Optimized for **Cursor**, **Windsurf**, and **VS Code**, but works in ANY editor (Zed, Sublime, etc.).
*   **Requirements**: [Node.js](https://nodejs.org/) (v14 or higher).

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/vansearch/FLWR-Branding-Studio-Kit-.git
    cd FLWR-Branding-Studio-Kit-
    ```

2.  **Install Dependencies**:
    ```bash
    npm install
    # or
    yarn
    ```

3.  **Agent Configuration**:
    *   If using Cursor, Windsurf, or similar: Ensure the `.agent` folder is in your workspace root.
    *   If using a custom LLM script: Load `.agent/rules/branding_agent_rules.md` into the system prompt.

## ⚡ Workflow: How to Run a Project

### Phase 1: Initialization
Start a new project for a client. This creates the directory structure and copies the necessary templates.

```bash
# Using NPX (Local)
npx flwr-kit "Client Name"
```
*Creates: `clients/Client_Name/` with `client_intel/` and `strategy_output/` folders.*

### Phase 2: Intelligence Gathering
Dump all raw data into the `client_intel` folder of your new project.
*   **Transcripts**: Meeting notes, interview recordings (text).
*   **Briefings**: PDF briefs, emails.
*   **Competitors**: Links or text dumps about competitors per the *Strategic Framework*.

### Phase 3: The Strategist (AI Interaction)
Open your AI assistant (**Claude 4.5 Sonnet (or higher) or Opus is highly recommended** for superior copywriting and nuance) and point it to the project.

1.  **Activate Protocol**:
    > "Start branding project for [Client Name]."

2.  **Interrogation Mode** (Automatic):
    The agent will read your `client_intel` and stop you if data is missing (e.g., "I don't see target audience data. Please provide X").

3.  **Strategy Generation**:
    The agent will process the data through the **RACE Framework** and fill the templates in `strategy_output/brand_assets_md/`. It uses the **Reality Check** loop to verify every claim against your provided documents.

### Phase 4: Quality Validtion
Before finalizing, the agent runs the **Writing Quality Check**:
*   Checks for forbidden words (AI cliches).
*   Ensures strict capitalization rules.
*   Verifies distinctiveness vs. competitors.


## 📁 Repository Structure

```text
.
├── .agent/                  # AGENT BRAIN
│   ├── rules/               # Personality & strict logic constraints
│   ├── templates/           # The source of truth for deliverables
│   └── workflows/           # Step-by-step execution chains
├── docs/                    # Reference documents (Frameworks, Guides)
├── bin/                     # CLI EXECUTABLES
│   └── cli.js               # CLI entry point (npx flwr-kit)
├── package.json             # Node.js dependencies & bin config
├── README.md                # This manual
```

## 🤝 Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to improve the agent's logic or add new templates.

## 📄 License
MIT

### docs/MANUAL_RELEASE.md

# Guia de Publicação Manual

Este guia explica como tornar seu projeto "oficial" e distribuí-lo manualmente, sem depender de automações complexas.

## 1. Publicação no GitHub (Releases)

Criar uma "Release" no GitHub marca um ponto estável do seu projeto (ex: v1.0.0) e disponibiliza os arquivos para download.

1.  Acesse seu repositório no GitHub.
2.  Na barra lateral direita, clique em **"Releases"** (ou "Create a new release").
3.  **Choose a tag**: Digite `v1.0.0` e clique em "Create new tag".
4.  **Release title**: Digite algo como `Lançamento Inicial - FLWR Kit`.
5.  **Describe this release**: Cole o conteúdo das novidades (pode copiar parte do README ou usar o botão "Generate release notes" do GitHub).
6.  Clique no botão verde **"Publish release"**.

✅ **Resultado:** Seu projeto agora tem uma versão oficial e parece profissional para quem visita.

---

## 2. Melhorar a "Vitrine" (Tópicos)

Para que seu projeto seja encontrado por outros desenvolvedores:

1.  No topo do repositório (ao lado de "About"), clique no ícone de engrenagem ⚙️.
2.  Em **"Topics"**, adicione tags relevantes:
    *   `branding`
    *   `ai-agent`
    *   `design-system`
    *   `marketing-strategy`
3.  Clique em **Save changes**.

---

## 3. Publicação no NPM (Opcional)

Se você quiser que pessoas instalem usando `npx flwr-kit` sem clonar o repositório, você pode publicar no registro do NPM manualmente pelo seu terminal.

**Pré-requisitos:**
*   Ter uma conta no [npmjs.com](https://www.npmjs.com/).

**Passo a Passo:**

1.  **Login (apenas na 1ª vez):**
    Abra seu terminal na pasta do projeto e rode:
    ```bash
    npm login
    ```
    *(Você precisará digitar seu usuário, senha e email do NPM).*

2.  **Publicar:**
    ```bash
    npm publish --access public
    ```

✅ **Resultado:** Qualquer pessoa no mundo poderá rodar `npx flwr-kit "Nome do Cliente"` direto do terminal, sem baixar nada antes.

### docs/SETUP_AUTOMATION.md

# Configuração da Automação (SkillsMP/ClawHub)

Para que o GitHub publique sua skill automaticamente no marketplace, você precisa adicionar um segredo.

## Passo 1: Obter o Token do ClawHub

1.  Crie sua conta ou faça login no [ClawHub](https://clawhub.com) (ou plataforma equivalente do SkillsMP).
2.  Vá nas configurações da sua conta (Settings/Profile).
3.  Procure por "API Tokens" ou "Access Tokens".
4.  Gere um novo token e **copie-o** (ele começa geralmente com `clh_`).

## Passo 2: Adicionar ao GitHub

1.  Vá até o seu repositório no GitHub.
2.  Clique na aba **Settings** (Configurações).
3.  No menu lateral esquerdo, clique em **Secrets and variables** > **Actions**.
4.  Clique no botão verde **New repository secret**.
5.  Preencha os campos:
    *   **Name:** `CLAWDHUB_TOKEN` (Exatamente assim, letras maiúsculas).
    *   **Secret:** Cole o token que você copiou no Passo 1.
6.  Clique em **Add secret**.

## Passo 3: Publicar!

Agora, sempre que você criar uma **Release** no GitHub (ex: `v1.0.1`), a automação vai rodar sozinha e publicar sua atualização no marketplace! 🚀

### docs/branding_glossary.md

# Glossário de Branding e IA

Termos e conceitos chave extraídos do webinar sobre estratégia de marca com IA, incluindo definições técnicas apresentadas nos slides.

## Conceitos de Estratégia de Marca
- **Plataforma de Marca:** Um resumo visual e estratégico da marca. Geralmente inclui posicionamento, propósito, diferenciais, valores e personalidade. Serve para consulta rápida.
- **Briefing Denso:** A prática de fornecer à IA transcrições completas de reuniões, entrevistas e dados brutos (Raw Data), em vez de resumos, para permitir que o modelo gere insights mais profundos e menos alucinados.
- **Ecossistema de Conteúdo:** O fluxo de trabalho sugerido: `Gravação de Reunião -> Transcrição (ex: Read.ai) -> Análise na IA (Claude) -> Estratégia`.

## Conceitos Técnicos de IA (Apresentados no Webinar)
- **LLM (Large Language Model):** Tipo de modelo de inteligência artificial treinado com enormes volumes de dados textuais para compreender, gerar e manipular linguagem humana em grande escala.
- **Janela de Contexto (Context Window):** A "memória de curto prazo" da IA. É a quantidade de texto (tokens) que o modelo consegue processar de uma vez só para entender e responder sua pergunta.
    *   *Analogia:* É como contar uma história onde a pessoa precisa lembrar do começo para entender o final.
    *   *Capacidade:* Varia por modelo (ex: Claude tem uma janela muito maior que o GPT padrão, permitindo processar livros inteiros).
- **Tokens:** A unidade básica de texto para a IA (aproximadamente 4 caracteres ou 0.75 palavras em inglês). A "moeda" de troca e limite dos modelos.
- **Alucinação:** Quando a IA inventa informações factuais ou características da marca por falta de restrições claras (Contexto/Exemplo) no prompt.

## Ferramentas e Funcionalidades
- **Claude Projects:** Funcionalidade que permite criar "cápsulas" de conhecimento com instruções (Custom Instructions) e arquivos específicos (Artifacts/Knowledge) que formam a memória do projeto.
- **Artefatos (Artifacts):** Recurso do Claude que gera documentos, códigos ou layouts em uma janela separada, permitindo visualização, edição e exportação imediata.
- **Sentence Case (Escrita Tradicional):** Instrução de prompt para evitar Title Case (Todas As Palavras Com Maiúscula). Essencial para que os textos gerados pela IA não pareçam "marketing genérico" ou excessivamente artificiais.

### docs/development_history.md

# Implementation Plan: Advanced Branding Strategy Workflow

This plan outlines the creation of a shareable "Senior Brand Strategist" skill, enriched with elite market methodologies, automated project organization, and protections against hallucination.

## User Review Required

> [!IMPORTANT]
> **Shareable Skill Structure:** The final output will be structured as a standalone Skill package suitable for GitHub and `skillsmp.com`. This involves moving all logic into a self-contained directory structure.

## Proposed Changes

### 1. Knowledge Enrichment (The "Brain")
#### [NEW] `.agent/rules/branding_agent_rules.md`
*   **Core Identity:** Senior Brand Strategist.
*   **RACE Framework:** Integrated as the standard operating procedure.
*   **Methodology Modules (Verbal):** Archetypes (Mark/Pearson), Tone (StoryBrand), Personas (Cooper).
*   **Methodology Modules (Visual):** Color (Heller), Typography (Lupton), Gestalt (Lupton).
*   **Context Saver Protocol:** PROHIBITS reading all files at once. Enforces `grep_search` and targeted reading to save tokens. Includes a "Re-orientation" trigger if context is lost (re-read `client_intel/SUMMARY.md`).
*   **Reality Check Loop:** A mandatory step where the AI must cross-reference its generated idea against the `client_intel` documents to prove it didn't hallucinate. Rule: "If you can't point to the source in the docs, delete it."
*   **Asset Formatting:** Rules for generating Markdown strictly formatted for easy copy-paste into Figma.
*   **Context Shielding:** Strict rule treating Brand_X content EXCLUSIVELY as formatting templates.
*   **Prompt Guide Integration:** References `prompt_guide_template.md` as the standard for initiating new projects.

### 2. Workflow Automation (The "Process")
#### [NEW] `.agent/workflows/branding_strategy.md`
*   **Interrogation Mode (Safety Lock):** If briefing < 500 words or RACE data missing -> STOP -> Ask 3 clarifying questions.
*   **Phase 1: Setup:** Run setup script via natural language.
*   **Phase 2: Ingestion & Analysis:** Process context using methodologies.
*   **Phase 3: Asset Generation:** Fill protected templates with new strategy.

### 3. Architecture & Automation
#### [NEW] `.agent/templates/brand_assets/` (Protected)
*   Centralized storage for the Figma-ready MD files.
*   Prevents user from accidentally editing the "master copy".

#### [NEW] `scripts/setup_branding_project.py`
A Python script that:
*   Creates `client_intel/` and `strategy_output/`.
*   **Copies** master templates from `.agent/templates/` to `strategy_output/`.

#### [NEW] `commands/branding.json` (Slash Command)
*   Maps `/branding-start` and natural language triggers ("Start branding project") to the setup script.

### 4. Packaging for Release (SkillsMP)
#### [NEW] `SKILL.md` & `README.md`
*   Documentation files required for the skill registration.
*   Instructions on how to install and use.

## Verification Plan
1.  **Install:** Simulate downloading the skill.
2.  **Trigger:** Use "Start branding project for TestCorp".
3.  **Verify:** Check if folders are created and templates copied.
4.  **Test Logic:** Feed a "weak briefing" and verify if Interrogation Mode blocks generation.

### docs/extracted_visual_prompts.md

# Extracted Visual Prompts

> Note: These prompts were extracted using OCR from video frames. Some text might be imperfect. If a prompt seems incomplete, please compare with the video timestamp.

## Video: 2026-02-07_13-36-25

### Time: 02:00
```text
se o:
EB Tela de Kimura
Prompt:
STYLE: cinem yrial portrait, dark cinemati
jon aesthetic, moody and sophisticated atmosphere
SUBJECT: Brazilian nurse with naturally curly hair,
accessories, wearing a blue nursing uniform,
pective expression, relaxed yet confiden
ing directly at the ex
ENVIRONMENT: indoor hospital setting with abstract
blurred bac 4 al environment barely visible,
red d partially
ngle, full-frame DSLR
e lighting w
s and slightly warm temperature, rule of thi
omposition, strong depth layering with foreground blur
EFFEC matic art dire >and
round
Chat Reagir
qua
E +
Mostrar legendas.
&
Configurações.
Gravando...
“ EB
```

### Time: 04:30
```text
Prompt:
Clean beauty, high-end skincare advertising featuring a 27-year-old Nipo-Brazilian woman with light yellow skin and
neutral undertone, mixed skin texture with an oily T-zone, subtle melasma, slightly visible pores, almond-shaped
monolid eyes and discreet grayish under. She has natural black straight hair, shoulder-length, blunt cut with
shor see-through bangs. In a professional s ground, she holds a pink facial serum dropper
bottle close to her eye while gently touching her face, wearing a soft puckered lips expression. Shot at eye level using a
Canon EOS R5 with a 100mm macro lens, soft diffused studio lighting at 5200K. centered symmetrical composition,
large frontal sofibox, gentle fill light and subtle rim light, creating a natural glossy skin finish with high-end beauty
retouching and realistic skincare advertising aesthetics. ar:16:9
Nano Banana Pro
Tarcisio Junior
© Aaarcisiojrr
```

### Time: 06:00
```text
Campanha para divulgar estampas de Torceirão
17-year-old Afro-Brazilan male student wih a defined jawline, equare faco, and short
alo hair, wearing a plain black oversized t-shirt, faded cargo jeans, and white chunky
stands with his back fully facing the camera, head slighty tured to the left
revealing his profile. Captured in an urban São Paulo seting, in front of a school witha trafic
light pole nearby, blurred streaks of students pass by due to long exposure; the subject
remains completely sharp and stil. Shot with a Kodak camera using a 36mm 1.8 lens, ata
normal angle with natural urban lighting, the composition highights the contrast between
motion and stliness in a narrative editoria! style.
```

### Time: 09:30
```text
D
@ Tela de Kimura
close-up of a 25-year-
woman with e facial f
face, fla
hr Her dar
almost black hair with straight bangs and short
strands gently fre ner face as she lool
directly into the camera with a confident and
subtly pression, The urban environment of
jowntown São Paulo is su only through
tract background blur and light. captured
ing daytime at 2:00 PM Shot vertically na 916
pect ratio using à Fujifim X-S20 with a SOmm
prime lens, the image emphasizes extremely
shallow depth of field, creamy bokeh, sharp focus
n the eyes, centered composition, natural
afternoon light with soft shadows. and subtle
inematic film grain. resulting in an intimate and
highly realistic portrait
pik
Breno Cort
qua
Mostrar legendas.
9
Gravando...
E
```

### Time: 10:30
```text
IMAGE FX
PROMPT:
Fotografia documental de um artesão homem de aproximadamente 60 anos, pele morena clara marcac
pelo sol, cabelos curtos grisalhos. Ele veste camisa de botão de mangas curtas com listras finas em amarelo-
mostarda claro e off-white. Está sentado em um banco de madeira, concentrado no trabalho, com um leve
sorriso nos lábios e o olhar baixo direcionado ao torno de cerâmica. Suas mãos estão sujas de barro.
À sua frente, um torno de modelagem de barro visivelmente desgastado pelo uso. Ao fundo, jatros
minimalistas de barro natural organizados sobre um aparador antigo de madeira. Enquadramento frontal,
plano americano. lumina marela quente incidindo sobre o torno, criando contrastes de
claro e escuro e sombras suaves no rosto. Estilo fotográfico documental autoral, atmosfera intimista, foco em
textura, matéria e gesto. Câmera digital, lente 35mm, profundidade de campo natural
IMAGEM:
```

### Time: 15:30
```text
Kimura»,
Imagem gerada no Gemini
PROMPT UTILIZADO (após aperfeiçoamento no Photoshoot)
A dnematic advertising fashion photograph of a Brazilian woman in her
‘early 305 with long sl le orange highlights,
almond-shaped eyes, light freckles and a charismaticsmile, wearing an
‘orange sleeveless tank top, large anda white headband,
holding a white ceramic mug close is inside a modern
industrial urban café near a window, looking outside as warm golden hour
sunlight softly iluminates her face, capture ium shot ateye level
using a Sony At with a SOmm f/1.4 lens, shall
```

### Time: 16:30
```text
Prompt revisado com chat GPT para ambiente urbano:
Fotografia de moda lifestyle em corpo inteiro de uma mulher de 35 anos bem-arrumada. Ela
tem cabelo longo castanho, pele clara bronzeada e um corpo naturalmente curvlineo, Ela
parece uma mulher real e casual, não uma modelo de moda, Expressão calma o confianto,
segura de si
Ela intorago naturalmento com o ambiento, apoiando-so do forma casual em uma parodo de
concreto moderna ou em um piar arquitetônico. Um ombro ou quadril encostado na
superfície, postura relaxada, confiança sem esforço, O êngulo da câmera é levemente
descentralizado ou discretamente mais baixo, criando interesso visual sem parect
“dramático. Ela está de frente para a câmera, com uma presença composta e sólida.
Ela está vestindo um parks longo azul-marinho, uma camisa branca bem cortada, jeans
azuis de perna larga levemente desgastados a tênis brancos estlosos. R
O canário é um ambionto urbano ao ar livro em São Paulo, Brasil, com arquitotura modema
linhas impas, estruturas de concreto e fachadas de vidro que refletom uma estética
lemporânea e minimalista de marca. luminação nalual de meio-dia, luz unforme,
sombras realistas. Fotografia editoral de moda lost, proporções naturais, textura de pole
realista, estilo modemo e discreto foco nítido, sem texto, sem logotipos.
```

### Time: 18:00
```text
by @camilagapski using NanoBanana
High-energy outdoor food photoshoot for a modem chicken
wings QSR brand. Young Indian woman, early 20s, youthful,
modern “baddie" style, confident attitude, expressive face,
smooth glowing skin, bold brows, glossy lips. Hair in long
tight braid(s) or sleek braided ponytail. Small hoop earrings
or minimal jewelry.
She is mid-bite eating a sauced chicken wing, leaning
forward slightly with playful intensity and attitude, sauce
visible at the comer of her mouth, caught in an authentic
candid moment. One hand holding a branded paper food
tray or basket, the other hand bringing the wing to her
mouth. Expression fierce, fun, unapologetic, confident
street energy.
Chicken wing is large, crispy, glossy, coated in rich buffalo
or honey BBQ sauce, hyper-detailed crispy texture, juicy
shine, slight sauce drip. Professional food styling but with
street-food realism
Background is outdoor but blurred (shallow depth of field)
with a branded canopy or environment using deep New
York Yankees navy blue tones instead of green. Urban
daytime setting, natural sunlight mixed with flash
photography look
Lighting is bold, flash-heavy street photography style, sharp
highlights, punchy contrast, slight shadow depth, glossy
highlights on sauce and skin. Modern QSR social campaign
energy.
Shot on full-frame DSLR, 35mm lens, shallow depth of field
(f/2.8), close mid-shot framing, dynamic angle, social-
media-first composition.
Mood urban, bold, street-style, confident Gen-Z fast food
campaign, energetic, playful, eal, slightly gritty but
premium.
Color palette dominated by deep navy blue, warm golden-
brown chicken, natural skin tones, high contrast.
Photorealistic, ultra-detailed, commercial food photography
quality, sharp textures, cinematic color grading, high
resolution.
```

### Time: 18:30
```text
by @camilagapski using NanoBanana
High-energy outdoor food photoshoot for a modem chicken
wings QSR brand. Young Indian woman, early 20s, youthful,
modern “baddie" style, confident attitude, expressive face,
smooth glowing skin, bold brows, glossy lips. Hair in long
tight braid(s) or sleek braided ponytail, Small hoop earrings
or minimal jewelry.
She is mid-bite eating a sauced chicken wing, leaning
forward slightly with playful intensity and attitude, sauce
visible at the comer of her mouth, caught in an authentic
candid moment. One hand holding a branded paper food
tray or basket, the other hand bringing the wing to her
mouth. Expression fierce, fun, unapologetic, confident
street energy.
Chicken wing is large, crispy, glossy, coated in rich buffalo
or honey BBQ sauce, hyper-detailed crispy texture, juicy
shine, slight sauce drip. Professional food styling but with
street-food realism.
Background is outdoor but blurred (shallow depth of field)
with a branded canopy or environment using deep New
York Yankees navy blue tones instead of green. Urban
daytime setting, natural sunlight mixed with flash
photography look
Lighting is bold, flash-heavy street photography style, sharp
highlights, punchy contrast, slight shadow depth, glossy
highlights on sauce and skin. Modern QSR social campaign
energy.
Shot on full-frame DSLR, 35mm lens, shallow depth of field
(f72.8), close mid-shot framing, dynamic angle, social-
media-first composition.
Mood urban, bold, street-style, confident Gen-Z fast food
campaign, energetic, playful, real, slightly gritty but E
premium.
Color palette dominated by deep navy blue, warm golden-
brown chicken, natural skin tones, high contrast.
Photorealistic, ultra-detalled, commercial food photography
quality, sharp textures, cinematic color grading, high
resolution. v
```

### Time: 19:00
```text
BR
Mulher de 22 anos, afrobrasileira, rosto angular com maçãs marcantes, cabelo curto, olhos castanhos com
cor caramelo, tatuagem de leão no pescoço, uma mão no bolso e outra relaxada, postura ereta e confiante,
olhando para câmera, expressão fácil séria, ela veste jaqueta jeans desbotada, camiseta preta estampada
‘com uma ilustração de coração vermelho com uma adaga, pulseiras e tatuagens nos braços. Ela est
um ambiente urbano no centro de São Paulo - SP, Brasil. Iluminação do sol de meio dia, luz dura que
contra o sujeito. Medium shot, lente 35mm, wide angle, estética vintage, câmera analégic
EN
A 22-year-old Afro-Brazilian woman with short hair and strong cheekbones stands confidently in the urban
streets of downtown São Paulo. She wears a faded denim jacket over a black t-shirt featuring a red heart
pierced by a dagger, with tattoos and bracelets on her arms and a lion tattoo visible on her neck. Her
posture is upright, one hand in her pocket, the other relaxed by her side, and she looks directly into the
camera with a serious expression, Shot on a 35mm wide-angle analog film camera, medium shot, with
harsh midday sunlight coming from behind, casting strong shadows and creating a vintage editorial look
‘The image features gritty street textures, subdued rebellious energy, and rich film grain tones.
Marco
```

### Time: 30:30
```text
Safari Arquivo Editar
eee DM: <
GB Promises... Exviorea.. B Epic EB Pricing ps BB Comparin
EJsmosan. | Prompt... @ Acesso.- O deshdoar.
ID | Cenoura | Prompts estruturados para imagens editoriais demoda v
Localização: studio, urban setting, natural landscape, interior
+ - Elementos de fundo
a - Props e objetos de cena
Copiar
Q **7. Mood e atmosferax*
fa - Emoção geral da imagem
na - Referências estéticas ou artísticas
E
<p **8, Especificações técnicas«*
- Câmera e lente (quando relevante): shot on medium format camera, 85mm lens, etc.
- Profundidade de campo
- Qualidade da imagem: 8K, high resolution, sharp focus
## Estrutura de prompt recomendada
[TIPO DE FOTOGRAFIA], [SUJEITO E POSE], wearing [VESTUÁRIO DETALHADO], [STYLING E AC
## Exemplos práticos
### Exemplo 1: Editorial minimalista
Editorial fashion photography, elegant 1 in confident pose with arms crossed, we
Quer ser notificado quando Claude responder? x
Responder.
1 a Sanna ace a
™ O- Do &
Chat Reagir Q&A Mostrar legendas Configurações
claude.ai © on +o
© Desafio.
© “Gravando.
8
```

### Time: 33:30
```text
FREEPIK ©
EB Personal ”
@ Home
88 Stock
& Community
Pinned
E5 Image Generator
Ch Video Generator
“ Image Extender
S Spaces New
All tools
(e!
© History
View project
Buy credits
Top up anytime
oac @ .
O cesso... | @ Dashdoor- |] Documen
Personal / Image Generator
Image Video Audio Tools
B
Browse templates a
ope.
Ww Soodroam 4.5 ”
w
REFERENCES. + Add
te a fay
Style Character Upload
PRONPT
Captured with a 35mm wide-angle
lens on an analog film camera, this.
image features a 30-year-old Asian
woman with an angular face, defined
cheekbones, freckles, and shoulder-
length hair, standing in an urban
street in downtown São Paulo. She's
wearing a faded denim jacket, black
t-shirt with a red heart and dagger
illustration, bracelets and visible
tattoos on her arms, with a dragon
Bowe TT TT
2 Tutoriais
Captured with a 35mm wide-angle lens on an analog fim camera, this image feat
Slow motion beauty video of this model maintaining her ex
Slow motion beauty video of this model maintaining her exact a,
z
ex
runway gen 4
wan 22
BH Pricing ps
ea
a
Ssec
Ssec
seedcoam as
169
169
Today
```

## Video: 2026-02-07_14-41-31

### Time: 13:00
```text
é Ac File Edit
misjourneyicom
Translation.
o
ata
“e [0 Criação de pe.
Bi create
® Pinterest
E Imagens
IF Mockups
EE Simbolos
EE Videos
+ New Tab
EN
Ea
-
| rtávio Marts” Ji
View Spaces Tabs Archive Extensions Window Help
Midjourney a
Explore
Edit
BE bo
Organize
8
Personalize
Moodboards
o
QB Style Creator vu
D
(Tasks
Help
Updates
Dark Mode
® ¢ooe
marcelo ki.
sor-ss
BM Se & SF BF B s/a 14
N
w
Qn c-40
Imagine = 4 2 O
Editorial clean beauty portrait. Young
woman, 20s, Asian features,
shoulder-length black wavy hair with
natural movement, medium skin tone
with scattered freckles and beauty
‘marks. Shot at eye level, head tilted.
slightly toward camora right, direct
eye contact with natural relaxed
expression, subtle closedt-lip smile
Medium close-up framing from mid--
chost up. Wearing pale blue ribbed
tank top. Skin shows authentic matte
texture with visible pores, small
freckles across nose and cheeks,
natural variations, completely dry
finish. Soft diffused winclow light from
camera eft at 45 degrees creates
gontle wrap-around illumination with
barely visible shadows that add
°
Creation Actions
vary subtle strong.
Upscale Subtle restive
More Rerun ear
Use imago Stylo Prompt
Animate Image
Auto Low Motion High Mation
Loop Low Motion High Mation
```

### Time: 15:00
```text
-:
3 Flávio Marts, b
dé Fame Fie Edi View Object Text Arrange Plugins Widgets Window Help fe & @ ¥ BF B sinais
A Bato x
alan 0
PROMPT:
```

### Time: 15:30
```text
Kimura X Flavio Marts © b
é Fioma File Edit View Object Text Arrange Phigins Widgets Window Help Mm seserzvare
A Dao x
CLAUDE
PROMPT:
PROMPT:
```

### Time: 56:30
```text
Projeto no Claude
Os nossos próximos
passos serão:
o1. Criar um “novo projeto” no Claude somente
com o foco na fotografia.
. Especificar na criação a especialidade do
fotografo desse projeto com um prompt que
podemos gerar no Chat GPT através do que
pensamos ser o estilo, tom e direção
fotográfica do projeto.
Prompt: “Você é um fotógrafo premiado e especialista em fotografia para marcas de
skincare. Cria imagens editoriais com foco absoluto em pele, textura visível, brilho
natural e expressões leves, naturais e dinâmicas. Todos os retratos são feitos com
fundo bege (#fof3eb). Os rostos aparecem em close, com ângulos que valorizam o
rosto, câmera na altura Xos olhos. As poses são simples e orgânicas, com sorrisos
sutis, mãos no rosto e expressões calmas. A iluminação é editorial de estúdio, clara,
uniforme e principalmente difusa, reforçando uma estética de cuidado fácil,
cotidiano e acessível”
```

## Video: Loom_Cropping_-_7_February_2026_(1)

### Time: 64:25
```text
Quatab a Aw
A realistic full-body Worm's Eye View photo of a Caucasian man wearing a dark green
cap, denim jacket, white t-shirt, dark green tailored pants, white socks, and New
Balance sneakers. The man is looking directly at the camera, positioned against the
backdrop of a city with tall buildings. Captured with a Sony Alpha 7R IV camera and a
Wide-Angle Lens, using natural soft light and Rule of Thirds composition.
```

### Time: 95:23
```text
Estrutura Iluminação — Direçãofotográfica  Direçãodemodelo Banco de prompts
Linguagem corporal:
o
Ac . a O Braços cruzados, mãos nos quadris, braços relaxados, uma mão no bolso
Pose Poses ais
Postura ereta e confiante, inclinado para frente,
sentado elegantemente, pose de liderança
Expressão
Poses casuais:
Relaxado e natural, encostado w parede,
caminhando naturalmente, rindo autenticamente
Interação com objetos:
Segurando xícara de café, digitando no laptop,
usando smartphone, ajustando gravata
Direção do olhar:
Olhando para câmera, olhar de soslaio, olhando pensativo, olhar misterioso
```

### Time: 99:53
```text
Documento sem titulo +x E (5 Salvando.
Arquivo Editar Ver Inserir Formatar Ferramentas Extensões Ajuda
Q oe BA F 10% - Textonor.. + Arial
e
Guias no documento
E Guia1 : Mulher de 30 anos, asiática, Rosto angular com maçãs marcantes com sardas, cabelo
curto até os ombros, tatuagem de dragão no pescoço, uma mão no bolso e outra
Os títulos que forem adicionados ao relaxada, Postura ereta e confiante, olhando para a câmera, expressão séria. Ela
ECCI DE: veste jaqueta jeans desbotada, camiseta preta estampada com uma ilustração de
coração vermelho com uma adaga, pulseiras e tatuagens nos braços. Ela está em
um ambiente urbano no centro de são paulo. Iluminação do sol de meio dia, ||
### Timestamp: 100:23
Arquivo Editar — Visualizar tórico Favoritos
Iluminação
Dutch angle
Câmera inclinada propositalmente. Transmite
tensão, desequilíbrio e dinamismo, sendo
usado para criar desconforto visual ou energia.
Medium close-up
O close-up médio enquadra o objeto mais ou
menos do peito para cima, favorecendo o rosto.
Janela Ajuda
promptguide.marcelokimura.com.br
O Dashbo O ve
Direção fotográfica Direção de modelo
Extreme close-up
Foco em detalhes mínimos (olhos, lábios,
mãos). Transmite intimidade extrema e
intensidade emocional, criando conexão visceral,
k
Medium shot
Enquadra aproximadamente da cintura para cima.
Enfatiza mais o sujeito, mantendo ambiente visível.
» = Q S- O sáb7detev 11:50
|
a taal |
Kimura
Banco de prompts
Close-up
Rosto do sujeito ocupando todo o quadro.
Comunica personalidade, emoção e proximidade,
sendo ideal para revelar expressões sutis.
American / Cowboy shot
Enquadra o sujeito do meio das coxas para cima.
É usada em filmes de faroeste para enquadrar a
arma ou o coldre de um pistoleiro em seu quadril
### Timestamp: 100:53
7 defev. 11:51
Documento sem titulo +x E (5 salvando.
Arquivo Editar Ver Inserir Formatar Ferramentas Extensões Ajuda
Q se BA F 100% - Textonor.. + Arial
<
Guias no documento
Mulher de 30 anos, asiática, Rosto angular com maçãs marcantes com sardas, cabelo
curto até os ombros, tatuagem de dragão no pescoço, uma mão no bolso e outra
Os títulos que forem adicionados ao relaxada, Postura ereta e confiante, olhando para a câmera, expressão séria. Ela
CECE SI DE: veste jaqueta jeans desbotada, camiseta preta estampada com uma ilustração de
coração vermelho com uma adaga, pulseiras e tatuagens nos braços. Ela está em
um ambiente urbano no centro de são paulo. Iluminação do sol de meio dia, luz dura
que vem contra o sujeito. Medium shot, lente 35mm|
E Guia
### Timestamp: 101:23
7 defev. 11:51
Documento semtítulo yr E (5 Salvando.
Arquivo Editar Ver Inserir Formatar Ferramentas Extensões Ajuda
a se BA F 100% - Textonor.. + Arial
e
Guias no documento
Mulher de 30 anos, asiática, Rosto angular com maçãs marcantes com sardas, cabelo
curto até os ombros, tatuagem de dragão no pescoço, uma mão no bolso e outra
Os títulos que forem adicionados ao relaxada, Postura ereta e confiante, olhando para a câmera, expressão séria. Ela
LEICA: veste jaqueta jeans desbotada, camiseta preta estampada com uma ilustração de
coração vermelho com uma adaga, pulseiras e tatuagens nos braços. Ela está em
um ambiente urbano no centro de são paulo. Iluminação do sol de meio dia, luz dura
que vem contra o sujeito. Medium shot, lente 35mm, wide angle, estética vintage, c|
E Guia1
### Timestamp: 101:53
docs.google.com
o
Documento semtitulo * © @
Arquivo Editar Ver Inserir Formatar Ferramentas Extensões Ajuda
Qa s é BA S 100% - Textonor.. >» Arial E o
2 1 = 2 5 11, 12, 13
Guias no documento
E Guia1 3 Mulher de 30 anos, asiática, Rosto angular com maçãs marcantes com sardas, cabelo
curto até os ombros, tatuagem de dragão no pescoço, uma mão no bolso e outra
Os títulos que forem adicionados ao relaxada, Postura ereta e confiante, olhando para a câmera, expressão séria. Ela
CECA io ag veste jaqueta jeans desbotada, camiseta preta estampada com uma ilustração de
coração vermelho com uma adaga, pulseiras e tatuagens nos braços. Ela está em
um ambiente urbano no centro de são paulo. Iluminação do sol de meio dia, luz dura
que vem contra o sujeito. Medium shot, lente 35mm, wide angle, estética vintage,
camera analógica.
### Timestamp: 102:23
Arquivo Editar Visualizar ico Favoritos nela Ajuda
"o
chatgpt.com @ a
EB Prompt, O Visual E. © maser O Accesso. O Dashbo O Acesso. © mese r E doc. IM IALAS, ‘ 4 H
“a
D Photoshoot 40 v A NA
(Z Novo chat Quero gerar um prompt avançado
Q Buscar em chats
É) Imagens Perfeito! Para gerarmos um prompt avançado, vamos seguir uma etapa por vez.
88 Aplicativos . .
Etapa 1 - Estilo da imagem
É Investigação . . . ' .
Para começar, preciso entender o estilo da imagem que você quer criar.
© Codex
Aqui vão algumas perguntas para te ajudar a decidir:
GPTs y
* Essa imagem tem um estilo mais comercial, editorial, artístico, documental ou surreal?
[+] Photoshoot
@ Explorar GPTs Mulher de 30 anos, asiática, Rosto angular com maçãs marcantes com sardas,
cabelo curto até os ombros, tatuagem de dragão no pescoço, uma mão no bolso e
Projetos outra relaxada, Postura ereta e confiante, olhando para a câmera, expressão séria.
Ela veste jaqueta jeans desbotada, camiseta preta fistampada com uma ilustração
& Novo projeto = . E
* de coração vermelho com uma adaga, pulseiras e tatuagens nos bhaços. Ela está em
(HP Mansão Maromba um ambiente urbano no centro de são paulo. Iluminação do sol de meio dia, luz dura
D IALAB7 que vem contra o sujeito. Medium shot, lente 35mm, wide angle, estética vintage,
wv g
Estúdio Kimura
Plus
### Timestamp: 102:53
Arquivo Editar
Visui
Histérico Favoritos nela Ajuda
(Z Novo chat
Q Buscar em chats
@ Imagens
88 Aplicativos
PL Investigação
© Codex
GPTs
[+] Photoshoot
[47] Explorar GPTs
Projetos
G Novo projeto
1 Mansão Maromba
D IALAB7
Estúdio Kimura
Plus
"o
chatgpt.com @
O Visual E. © maser O Acesso. O Dashbo O Accesso. © imase P E doc. IMIALAS, ‘
Photoshoot 40 v Kimura = (A.
7 Etapa 2 - Objeto/Sujeito da imagem
Você já descreveu muito bem o sujeito! Só vou confirmar e organizar os principais pontos
abaixo para ter certeza de que está tudo correto:
e Pessoa: Mulher asiática, cerca de 30 anos IN
e Características faciais: Rosto angular, maçãs do rosto marcantes, sardas
* Cabelo: Curto até os ombros
* Expressão: Séria, confiante
* Postura: Ereta, uma mão no bolso e outra relaxada
* Acessórios e tatuagens: Tatuagem de dragão no pescoço, pulseiras e tatuagens
visíveis nos braços
* Vestuário: Jaqueta jeans desbotada + camiseta preta com estampa de um coração
vermelho perfurado por uma adaga
* Ação: Olhando diretamente para a câmera
y kB
Se quiser incluir algum detalhe emocional ot Y 1a sensação que a imagem deve transmitir
(ex: rebeldia. introspeccão. forca silenciosa). isso pode enriquecer o prompt.
+ Pergunte alguma coisa Q «a
### Timestamp: 103:23
Arquivo Editar Visualizar
Histórico Favoritos nela
Ajuda
(Z Novo chat
Q Buscar em chats
@ Imagens
88 Aplicativos
cu Investigação
© Codex
GPTs
(+) Photoshoot
[45] Explorar GPTs
Projetos
E Novo projeto
1 Mansão Maromba
D IALAB7
Estúdio Kimura
Plus
"o
chatgpt.com é
@ visuate...| Emser.| @ Acesso... | O dashbo O seesso... | moer. | oom. | mauve hye 1
Photoshoot 40 v
ex, \
Kimura
* Acessórios e tatuagens: Tatuagem de dragão no pescoço, pulseiras e tatuagens
visíveis nos braços
* Vestuário: Jaqueta jeans desbotada + camiseta preta com estampa de um coração
vermelho perfurado por uma adaga
* Ação: Olhando diretamente para a câmera
Se quiser incluir algum detalhe emocional ou uma sensação que a imagem deve transmitir
(ex: rebeldia, introspecção, força silenciosa), isso pode enriquecer o prompt.
Quer adicionar mais alguma nuance emocional ao sujeito ou está tudo certo?
Aguardo sua resposta para seguirmos para o ambiente.
Posso sugerir algumas ideias se você quiser.
O -
v
rebeldia, mas sem ser agressivo, ela apenas olhando sério para a câmera jáéo
suficient
### Timestamp: 103:53
Arquivo Editar Histérico Favoritos nela Ajuda
= chatgpt.com é
EB Prompt, O Visual E. © image P. O Acesso. O Dashbo O Acesso. © mese r E doc. IM IALAS, ‘
“a
D Photoshoot 40 v Kimura SNe A
G Novo chat * Angulo: Medium shot
Q Buscar em chats * Lente: 35mm
* Tipo de lente: Wide angle
@ Imagens . = . . _. .
* Iluminação: Luz natural do sol ao meio-dia, luz dura contra o sujeito (backlight)
00 Anficati eae a " ' E
00 Aplicativos * Composição: Ainda não foi especificada — posso sugerir algumas opções:
& Investigação Aqui vão três sugestões de composição que combinam com sua cena:
© Codex 1. Regra dos terços — para destacar o sujeito sem centralizá-lo totalmente
2. Simetria urbana - aproveita elementos arquitetônicos para reforçar a atitude confiante
GPTs 5 Ra :
3. Retrato ambiental - onde o fundo urbano contribui para contar mais sobre o
[+] Photoshoot personagem
® Explorar GPTs Vocé quer escolher uma dessas opgées ou prefere outra?
Projetos Aguardo sua escolha para composição fotográfica para finalizarmos essa etapa.
E MEU Posso sugerir mais ideias se você quiser.
+
‘D Mansão Maromba [é v
D IALAB7
+ Pergunte alguma coisa Q be
Estudio Kimura
Plus
### Timestamp: 104:23
Arquivo Editar Visualizar ico Favoritos nela Ajuda
"o
chatgpt.com @
EB Prompt. O Visual E © maser O Accesso. O Deshbo O Accesso. © imase P E doc. IM IALAB, ‘
D Photoshoot 40 v Kimura WII
(Z Novo chat
Q Buscar em chats
Agora vamos para a última etapa antes de montar o prompt:
@ Imagens
88 Aplicativos 7 Etapa 5 - Efeitos
R Investigação Você quer incluir algum tipo de efeito na imagem, como:
* Direção de arte (ex: granulação, desfoque de lente, estética de filme antigo, etc.)
© Codex . .
* Dinâmicas visuais (ex: movimento de cabelo, poeira no ar, vento, etc.)
GPTs * VFX ou manipulações (ex: vazamento de luz, queimadura de filme, moldura de
[+] Photoshoot negativo, etc.)
@ Explorar GPTs Vocé quer que a imagem parega totalmente realista ou com alguma interferéncia estética
(tipo imperfeições de filme fotográfico)?
Projetos at
Jato Aguardo sua resposta para finalizarmos.
E> Novo projeto Posso sugerir algumas ideias se você quiser, IN
Vv
HP Mansão Maromba BO -
D IALAB7
+ granilagao é inte g [4]
Estúdio Kimura
Plus es
### Timestamp: 104:53
é = Safari rquivo Editar
eee M- < >
Drow-r.| (nance... | fl promt.
cS) D
(2 Novo chat
Q Buscar em chats
@ Imagens
88 Aplicativos
cu Investigação
© Codex
GPTs
© Photoshoot
[7] Explorar GPTs
Projetos
E& Novo projeto
HP Mansão Maromba
DB IALAB7
Estúdio Kimura
Plus
chatgpt.com é a
if
O Visual € © mese”. O Accesso. O dashvo. O cesso. © maser... E voam IMIALAS, ‘ E on
en |
4 PB
o
pa A,
Photoshoot 40 v Kimura
“* Prompt final (em formato direto para IA de imagem, como MidJourney ou
Firefly): 99 Perguntar ao ChatGPT
Se quiser, posso traduzir esse prompt para português ou ajustá-lo para uma IA de imagem
específica (como MidJourney v6, Firefly, Leonardo, etc.).
Pronto para usar! Se quiser gerar a imagem recomendo o MidJourgey — ele lida muito
bem com esse nível de detalhe. +
Es
+ Pergunte alguma coisa Q dr
### Timestamp: 105:23
@ Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
eeo M- < e labs.google Se a
Oro. | ilove... | Eron. | @vioua..| Emo. | QGues.| Go Que | (Eimace.| oc. | mara. | Granta 3 H-
0/0 (55)
tattoo on her neck. She stands
upright with a confident posture, one
hand in her pocket and the other
relaxed, looking directly at the
camera with a serious expression.
Captured in a medium shot using a
35mm wide-angle lens on an analog
dlacamaraniadonassindaacidiaiaam
Do + criar
C Mais minimal sketchy handmade
abstract chiaroscuro baroque
<>
### Timestamp: 105:53
Safari Arquivo Editar ze istórico Favoritos Janela Ajuda
eeo M- < 2
O rim (tn) Nano, EB rom O Visual ©) imase. O heess.
ra
30-year-old Asian woman with an
angular face, defined cheekbones,
freckles, and shoulder-length hair,
standing in an urban street in
downtown Sao Paulo. She's wearing
a faded denim jacket, black t-shirt
with a red heart and dagger
D o
C Mais minimal sketchy handmade
abstract chiaroscuro
c
[o]
ou MALA Drs.
ay
### Timestamp: 106:23
Safari Arquivo Editar V a a Janela Ajuda
fari dl id
"o
eeo M- < labs.google See , a
O Fim (tn) Nano. EB rom O Visual © mese. @ hoes. O Des O Access. ©) mass | docu. MALA. @ eer ‘ < =
a |
30-year-old Asian woman with an
angular face, defined cheekbones,
freckles, and shoulder-length hair,
standing in an urban street in
downtown São Paulo. She's wearing
a faded denim jacket, black t-shirt
with a red heart and dagger
|
C Mais minimal sketchy handmade
abstract chiaroscuro
Configurações 8:
ferramentas /FX podem cometer erros. Por
### Timestamp: 106:52
Ajuda
É Safari Arquivo Editar Visualizar Histórico Favoritos Janela
eee M- < 2
Drow-. | (no. i} Prom O visa. Rimage... | @ Acess.
e 212
using a 35mm wide-angle lens on an
analog film camera, under harsh
backlight from the noon sun, with
natural hard lighting and visible film
grain texture, evoking a vintage
urban editorial style. sobras
Feiras
Do o
<>
labs.google
O Des.
O Aces
MIALA
### Timestamp: 107:22
@ Safari Arquivo Editar Visualizar Histórico Favoritos e
eee M- < 2 chatgpt.com (o) 3 I
Crow... | Eno. | prom. | @viowt..| Eince.|  @ Accss...| @ dasro..| Que me. | Mom. | mina | eres 3 “JH
Na IN
S D Photoshoot 40 v ee | Or
FOTOGRAFIA: Worm eye view, analog film camera, 35mm wide-angle lens, hard sunlight
(Z Novo chat a no
backlighting at noon, natural lighting
Q. Buscar em chats EFEITOS: Film grain texture, subtle vintage tone, realistic lighting without VFX
[ay Imagens
88 Aplicativos
“* Prompt final (em formato direto para IA de imagem):
4 Investigação
30-year-old Asian woman with an angular face, defined cheekbones, freckles, and
shoulder-length hair, standing in an urban street in downtown São Paulo. She's wearing
a faded denim jacket, black t-shirt with a red heart and dagger illustration, bracelets and
visible tattoos on her arms, with a dragon tattoo on her neck. She stands upright with a
[+] Photoshoot confident posture, one hand in her pocket and the other relaxed, looking directly at the
camera with a serious expression. Captured from a worm eye view using a 35mm wide-
angle lens on an analog film camera, under harsh backlight from the noon sun, with
natural hard lighting and visible film grain texture, evoking a vintage urban editorial style.
© Codex
GPTs
[45] Explorar GPTs
Projetos
G Novo projeto
HP Mansão Maromba Prontíssimo!
D IALAB7 e
+ euquero em grande angular, | i [4]
Estúdio Kimura
Plus
eC
### Timestamp: 107:52
G Novo chat
Q Buscar em chats
@ Imagens
88 Aplicativos
LP Investigação
© Codex
GPTs
© Photoshoot
[7] Explorar GPTs
Projetos
E& Novo projeto
90 Mansão Maromba
DB IALAB7
Estúdio Kimura
Plus
o chatgpt.com @ P
Eron. | @visvat. | move. |B roess.. | @ deste. | @ rcess.. | image... | Mo | Maia. | Brana 9 BH
-
D Photoshoot 40 v Kimura N tá
backlighting at noon, natural lighting
EFEITOS: Film grain texture, subtle vintage tone, realistic lighting without VFX
Prompt final (em forma: 99 Perguntar ao ChatGPT jem):
* Cowboy shot + grande angular + came y nalógica + luz dura +yrão de filme =
composição poderosa e cheia de atitude.
+ Pergunte alguma coisa Q dr
### Timestamp: 108:22
@ Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
(Z Novo chat
Q Buscar em chats
@ Imagens
88 Aplicativos
PL Investigação
© Codex
GPTs
[+ Photoshoot
[45] Explorar GPTs
Projetos
E Novo projeto
9D Mansão Maromba
D IALAB7
Estúdio Kimura
Plus
E] chatgpt.com &
EB Prom. O visual © move O cess. O Desh. O “cess. ©) mese. | docu. MALA @ re o
a
D Photoshoot 40 v cme E"
backlighting at noon, natural lighting
EFEITOS: Film grain texture, subtle vintage tone, realistic lighting without VFX
“* Prompt final (em formato direto para IA de imagem):
30-year-old Asian woman with an angular face, defined cheekbones, freckles, and
shoulder-length hair, standing in an urban street in downtown São Paulo. She's wearing
a faded denim jacket, black t-shirt with a red heart and dagger illustration, bracelets and
visible tattoos on her arms, with a dragon tattoo on her neck. She stands upright with a
confident posture, one hand in her pocket and the other relaxed, looking directly at the
camera with a serious expression. Captured in a cowboy shot using a 35mm wide-angle
lens on an analog film camera, under harsh backlight from the noon sun, with natural
hard lighting dad visible film grain texture, evoking a vintage urban editorial style.
“* Cowboy shot + grande angular + came db nalógica + luz dura +Rgrão de filme =
composição poderosa e cheia de atitude.
+ Pergunte alguma coisa Q dr
### Timestamp: 108:52
@ Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
e
e
e
B
e
A
410
labs.google Ba é a
Or GR) Nano... |B] Prom. @visuat.. | (Base. | @ cess... | @ dasm..  @ Aces. | image... MP docu. Mui Te 8 =
e 4/4
relaxed, looking directly at the
camera with a serious expression.
Framed in a cowboy shot under
harsh backlight from the noon sun,
with natural hard lighting and visible
film grain texture, evoking a vintage
urban editorial style.
Do 2)
<>
### Timestamp: 109:22
Safari Arquivo Editar Visualizar Histórico Favoritos Janela Aju
o visualelectric.com Me a
EB Prom @ Untied Vi. (mas — @ Aces. @ dash. @ Aces. Bim docu. MILA ars: É) e
J
Untitled A
Kimura a Ca
Past Chats New Chat
Captured with a 35mm wide-angle lens on an analog film camera, this image features a
30-year-old Asian woman with an angular face, defined cheekbones, freckles, and
shoulder-length hair, standing in an urban street in downtown São Paulo. She's wearing
a faded denim jacket, black t-shirt with a red heart and dagger illustration, bracelets Bb
and visible tattoos on her arms, with a dragon tattoo on her neck. She stands upright
with a confident posture, one hand in her pocket and the other relaxed, looking directly
at the camera with a serious expression. Framed in a cowboy shot under harsh
backlight from the noon sun, with natural hard lighting and visible film grain texture,
evoking a vintage urban editorial style.
Hato @ alee O gs O [1
### Timestamp: 109:52
Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
< e visualelectric.com See a
Nano EB rom @ umited-v (E) inage @ Aces. | Old.) Qres. image... | Bv MIA E ha E se
< > 6 E Untitled 1»
Past Chats New Chat
Captured with a 35mm wide-angle lens on an analog film camera, this image features a
30-year-old Asian woman with an angular face, defined cheekbones, freckies, and
shoulder-length hair, standing in an urban street in downtown São Paulo. She's wearing
a faded denim jacket, black t-shirt with a red heart and dagger illustration, bracelets kB
and visible tattoos on her arms, with a dragon tattoo on her neck. She stands upright
with a confident posture, one hand in her pocket and the other relaxed, looking directly
at the camera with a serious expression. Framed in a cowboy shot under harsh
backlight from the noon sun, with natural hard lighting and visible film grain texture,
evoking a vintage urban editorial style.
Hato O Hee O #4 O
### Timestamp: 110:22
@ Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
eee M- < 2 freepik.com fae ‘ a
a co) a o fe) e e o fo) E M 8 any: E H-
”v
Kimura > tá
Pe Personal Image Generator KR.
EA)
Image Video Audio Tools © Personal v ® Community EB Templates
88
[= Ei runway gen 4 5 sec 16:9 +3 Today
Browse templates
+
fai MODEL
ch &
G Google Nano Banana Pro v
REFERENCES + Add
wan 2.2 5 sec 16:9 +3 Today
o 2 Lo
aA ® &
on Generate +t
### Timestamp: 110:52
@ Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
eee M- <
"o
freepik.com Sac
4 a
fp) (5) 8 ° B re) o e © = m 8 em. E: |:
s (A
KR.
B Personal Image Generator
o neck. She stands upright with a
© Personal v & Community Templates
99 confident posture, one hand in her
pocket and the other relaxed, looking
8 directly at the camera with a serious runway gen4 5Ssec 16:9 +3 Today
expression. Framed in a cowboy shot
o under harsh backlight from the noon
[e sun, with natural hard lighting and
Ch visible film grain texture, evoking a
vintage urban editorial style
fad wan 2.2 5 sec 16:9 +3 Today
o) -2+ oO 21 Ci 2K co ON
¢
### Timestamp: 111:22
@ Safari Arquivo Editar Visualizar Histórico Favoritos Janela Ajuda
eee M- < 2 freepik.com Me E
e
| co} @ o fo} Fo o o [o] r M a e, É 1.
fia NN Má
19 seconds ago
Prompt
Captured with a 35mm wide-angle lens on an
analog film camera, this image features a 30-
year-old Asian woman with an angular face, >
defined cheekbones, freckles, and shoulder...
See more
Settings
2816x1408 px 21 seednsam 4 5
Similar
### Timestamp: 111:52
Arquivo Editar Visualizar Histórico Favoritos
e
e
e
8
<
A
410
freepik.com Se a
lp) ic) @ ° B o o e a E M B en. Ea .R
57 seconds ago
Prompt
Captured with a 35mm wide-angle lens on an
analog film camera, this image features a 30-
year-old Asian woman with an angular face,
defined cheekbones, freckles, and shoulder-...
See more
wait
Settings
2816x1408 px 2:1 seedream 45.
=
=
=
=
— Use image
6) Edit image
Ch Cregge video
TA Save as template
« Share v
CS Similar images ¥ 100% @
### Timestamp: 112:52
Qua tab
Gere uma
imagem de
uma pessoa
que represente
a persona da
marca Sayori
com cenário.
O objetivo é que essa imagem seja
apropriada para usar em uma apresentação
de projeto e portfólio.
É desejável ter a apresentação em mãos
para entender quem são essas pessoas:
idade, hábitos, estilo de vida, etc...
O documento deve ter 2 páginas:
a imagem e o prompt.
Link do formulário, nos grupos.
h
### Timestamp: 113:22
Comenta: eu quero essa apresentação
### Timestamp: 113:52
Comenta: eu quero essa apresentação
### Timestamp: 116:52
|
3 eto mais importante
—  daminhavida?
| ae a
### Timestamp: 136:21
) que você entenda algumas
sta bem atenção. + |
### Timestamp: 138:20
———a
Ea
Bom, vou direto ao ponto, em
2022, eu construí uma máquina
### Timestamp: 138:50
- E esse óculos ai?
### Timestamp: 140:20
- Eu sei absolutamente PA
que vai acontecer no seu futuro.
### Timestamp: 141:50
o Yudi existe em 2022?
### Timestamp: 142:20
resultadã a de R10 000 pe
aeee +
### Timestamp: 142:50
da base, principalmente
design de marca,
### Timestamp: 143:50
e ilude não.
### Timestamp: 144:50
Vai precisar
### Timestamp: 145:20
e no finallelelmunca ia ter
utolde qualidade,
### Timestamp: 145:50
, design é igual pão.
### Timestamp: 146:20
ouquinho para entender também.
Va
### Timestamp: 146:50
J
»
/
- Estou atingindo os clientes
o errados,
O 1
### Timestamp: 147:50
a Ro
| ee
E com a teenicale a metodologia,
ae?
— = :
### Timestamp: 149:20
aproveita pra me seguir lá na minh
comunidade do Orkut,
### Timestamp: 149:50
- O quê? Msn não existe em
2022, foi isso que você falou?
### Timestamp: 152:20
- É irado mesmo! Mas olha só, ..
dá uma olhadinha ai no Ci
### Timestamp: 157:49
A p criar
i
ni of
|
PA
### Timestamp: 158:19
sa À
22 M é ~a ligo maior pi E estão
x real Ss
### Timestamp: 158:49
O VALOR vo DESIGN
### Timestamp: 160:19
THE
TERMINATOR
### Timestamp: 160:49
Get Info =|
Pu! Baci
### Timestamp: 164:49
Pirâmide dos designers
### Timestamp: 166:19
Vila Sônia
Luz 7
dalena
idente
### Timestamp: 172:48
=.= FORRESTER
RESEARCH
### Timestamp: 176:48
Interbrand
rucuicwiainnu
```


### docs/prompt_guide_template.md

# Guia de Prompts: Template Baseado no Caso Brand_X

Este documento serve como um **template reutilizável** que orienta a IA (e o usuário) sobre quais perguntas fazer e como estruturar prompts estratégicos para projetos de branding, usando o caso Brand_X como modelo de excelência.

## Como Usar Este Guia

1. Ao iniciar um novo projeto de branding, a IA deve **replicar a mesma estrutura de perguntas** usada no caso Brand_X.
2. Este guia NÃO é sobre a marca Brand_X em si, mas sobre o **processo** que gerou a estratégia da Brand_X.
3. A IA deve adaptar as perguntas ao contexto do novo cliente, mantendo a profundidade analítica.

---

## Estrutura de Perguntas Estratégicas (Baseada em RACE)

### 1. Role (Papel da IA)
**Pergunta-Guia:** "Que tipo de expertise estratégica este projeto exige?"

**Template de Resposta:**
> "Você é um [TIPO DE ESPECIALISTA] com expertise em [ÁREA DE CONHECIMENTO ESPECÍFICA] e desenvolvimento de [OBJETIVO ESTRATÉGICO] para marcas de [CATEGORIA] que [DESAFIO ÚNICO]."

**Exemplo (Brand_X):**
> "Você é um consultor estratégico de branding com expertise em análise de dados qualitativos de clientes e desenvolvimento de posicionamento competitivo para marcas de consumo que reposicionam categorias saturadas através da simplicidade estratégica."

---

### 2. Action (Ações Priorizadas)
**Perguntas-Guia:**
- "Quais são as entregas esperadas deste projeto, na ordem de prioridade?"
- "Que tipo de análise precisa ser feita ANTES da criação?"

**Template de Resposta:**
> Analisar [MATERIAL DE INPUT] para desenvolver, nesta ordem de prioridade:
> 1. [ANÁLISE COMPETITIVA/INSIGHTS]
> 2. [POSICIONAMENTO DIFERENCIADO]
> 3. [PERSONALIDADE E TOM DE VOZ]
> 4. [DIRETRIZES DE IDENTIDADE]
> 5. [ESTRATÉGIA DE COMUNICAÇÃO]
> 
> Todos os outputs devem ser integrados em [FORMATO FINAL].

**Exemplo (Brand_X):**
> Analisar as transcrições do briefing, plataforma de marca e materiais complementares para desenvolver, nesta ordem de prioridade:
> 1. Análise de insights estratégicos com identificação de tensões competitivas
> 2. Proposta de posicionamento diferenciado versus concorrentes estabelecidos
> 3. Direcionamento para personalidade de marca com tom de voz específico
> 4. Recomendações para identidade visual e verbal com exemplos aplicados
> 5. Estratégia de comunicação para reposicionamento de categoria

---

### 3. Context (Contexto Estratégico Profundo)

#### 3.1 Perguntas sobre o Negócio
- "Qual o produto/serviço central da marca?"
- "Como o produto organiza ou simplifica a vida do consumidor?"
- "Qual é o 'job to be done' (trabalho contratado)?"

#### 3.2 Perguntas sobre Competição
- "Contra qual mindset ou lógica de mercado a marca compete?"
- "Quem são os concorrentes diretos? E os indiretos (que perpetuam a mesma mentalidade)?"
- "Que território estratégico a marca pode ocupar que está vago?"

#### 3.3 Perguntas sobre Público
- "Quem abandonou a categoria por achar complicado/caro/inacessível?"
- "Qual a faixa etária, perfil comportamental e valores desse público?"
- "O que esse público valoriza (praticidade, autenticidade, status)?"

**Template de Resposta (Context):**
> O cliente é a [NOME DA MARCA], [TIPO DE MARCA] que [PROPOSTA DE VALOR ÚNICA]. A marca compete diretamente contra [MINDSET DOMINANTE] perpetuado por [CONCORRENTES ESTABELECIDOS], e contra [ESTÉTICA/ABORDAGEM] de marcas como [OUTROS CONCORRENTES].
> 
> É uma resposta ao [FRUSTRAÇÃO DO MERCADO], criando o território do "[TERRITÓRIO NOVO - usar aspas]". Combina [ATRIBUTO 1] com [ATRIBUTO 2] e [ATRIBUTO 3], rejeitando conscientemente [O QUE NÃO FAZ].
> 
> O DNA da marca gira em torno de [PROPÓSITO EMOCIONAL]. O job to be done: [BENEFÍCIO FUNCIONAL CLARO]. Seu público são [PERFIL DEMOGRÁFICO] que [COMPORTAMENTO/ATITUDE]. São [TIPO DE PESSOA] que buscam [VALOR PRINCIPAL] sem abrir mão de [VALOR SECUNDÁRIO].

**Exemplo (Brand_X):**
> O cliente é a Brand_X, marca brasileira de skincare que organiza a rotina em três produtos vinculados aos momentos do dia: Haru (manhã), Nami (tarde) e Yoru (noite). A marca compete diretamente contra o mindset de que "skincare eficaz precisa ser complexo" perpetuado por gigantes como La Roche-Posay, Vichy e The Ordinary, e contra a estética clean aspiracional de marcas como Sallve e Care Natural Beauty.
> 
> É uma resposta ao cansaço gerado pela indústria que lucra com a complexidade, criando o território do "cuidado organizado pelo tempo, não por categorias". Combina eficácia técnica com estética zen e linguagem acessível, rejeitando conscientemente tanto o excesso de etapas quanto o vocabulário científico intimidador. O DNA da marca gira em torno de devolver simplicidade para quem abandonou skincare por achar complicado demais. O job to be done: permitir que pessoas cuidem da pele sem precisar pesquisar, estudar ou montar rotinas - apenas seguir o relógio. Seu público são urbanos entre 20 e 35 anos que desistiram de rotinas elaboradas porque não têm tempo, paciência ou interesse em virar especialistas. São profissionais que buscam praticidade sem abrir mão de qualidade, valorizando produtos que se encaixam naturalmente no ritmo do dia e no clima brasileiro.

---

### 4. Example (Restrições de Estilo e Formato)

#### 4.1 Perguntas sobre Tom de Escrita
- "A escrita deve ser formal, casual ou híbrida?"
- "Pode usar termos técnicos? Em que casos?"
- "Existem palavras ou estruturas proibidas (ex: 'inovador', 'solução única')?"

#### 4.2 Perguntas sobre Formato
- "Qual o formato de capitalização esperado (Sentence Case, Title Case)?"
- "Como evitar que o texto pareça 'marketing genérico de IA'?"

**Template de Resposta (Example):**
> Elabore textos com escrita [ESTILO - ex: criativa mas estratégica]. A escrita deve ser [TOM - ex: direta, mas nunca informal demais]. Pode usar [TIPO DE LINGUAGEM PERMITIDA] apenas quando [CONDIÇÃO].
> 
> Todos os textos precisam respeitar [REGRA DE FORMATAÇÃO]. Exemplo incorreto: [EXEMPLO ERRADO]. Exemplo correto: [EXEMPLO CORRETO].
> 
> **Restrições:**
> * Evite [VÍCIO 1 - ex: adjetivos em sequência]
> * Priorize [BOA PRÁTICA 1 - ex: frases naturais e variadas]
> * Quando [SITUAÇÃO], [AÇÃO RECOMENDADA]
> * Prefira [PRINCÍPIO - ex: clareza e fluidez] em vez de [ANTI-PADRÃO - ex: exagero descritivo]
> * Adapte [VARIÁVEL - ex: o tom] conforme [CONTEXTO], mantendo [CONSTANTE - ex: consistência com a identidade da marca]

**Exemplo (Brand_X):**
> Elabore textos com escrita criativa mas estratégica. A escrita deve ser direta, mas nunca informal demais. Pode usar termos técnicos de skincare apenas quando essenciais e sempre com clareza.
> 
> Todos os textos precisam respeitar a escrita tradicional, onde a primeira letra de cada frase está em maiúscula, exceto para nomes próprios, que deverão ser escritos sempre com início maiúsculo. Exemplo incorreto: Como A Marca Se Comporta e Fala. Exemplo correto: Como a marca se comporta e fala.
> 
> * Evite vícios de linguagem, especialmente o uso de adjetivos em sequência ou construções redundantes (ex.: "colorida e luminosa", "calmo e tranquilo"). Prefira precisão e economia de palavras.
> * Priorize frases naturais e variadas. Não reutilize estruturas, expressões ou aberturas de texto de forma recorrente entre conteúdos diferentes.
> * Quando abordar o mesmo tema, explore ângulos, ritmos e construções distintas, evitando que os textos soem repetitivos ou padronizados.
> * Prefira clareza e fluidez em vez de exagero descritivo. Cada palavra deve ter função clara no texto.
> * Adapte o tom conforme o contexto, mantendo consistência com a identidade da marca, mas sem engessar a linguagem.

---

## Checklist de Validação

Antes de gerar qualquer estratégia, a IA deve ter respostas claras para:

- [ ] Quem é a persona do especialista (Role)?
- [ ] Quais as 5 entregas prioritárias (Action)?
- [ ] Qual o território competitivo único da marca (Context)?
- [ ] Contra qual mindset a marca compete (Context)?
- [ ] Quem desistiu da categoria e por quê (Context)?
- [ ] Quais palavras/estruturas estão proibidas (Example)?
- [ ] Qual o formato de capitalização esperado (Example)?

Se qualquer resposta estiver vaga ou genérica, **a IA deve fazer perguntas de clarificação antes de prosseguir**.

### docs/race_framework.md

# Framework RACE

O Framework RACE é um método estruturado para construir prompts eficazes para LLMs (Large Language Models), especialmente em tarefas de branding e estratégia.

> "RACE é um método estruturado pra você construir prompts eficazes quando você precisa usar IA para auxiliar em diferentes etapas do processo de branding. Cada letra representa um elemento essencial que garante resultados consistentes e estratégicos."

## Estrutura Detalhada

### R - Role (Papel)
**Definição:** Defina quem a IA deve ser no contexto de marca e design.
**Objetivo:** A IA assume uma persona especializada para entregar resultados mais alinhados com a expertise necessária.

*   **Exemplos de Roles:**
    *   Estrategista de marca sênior.
    *   Designer de identidade visual especializado.
    *   Consultor de posicionamento de marca.

*   **Exemplo Prático:**
    > "Você é um estrategista de marca sênior com 15 anos de experiência em branding..."

---

### A - Action (Ação)
**Definição:** Especifique o que exatamente você quer que ela realize relacionado ao projeto de marca.
**Objetivo:** Clareza na execução da tarefa.

*   **Como usar:** Use verbos de comando claros e estabeleça prioridades.

*   **Exemplo Prático:**
    > "Analise este briefing e identifique 3 oportunidades de posicionamento não exploradas pelos concorrentes."

---

### C - Context (Contexto)
**Definição:** Forneça as informações estratégicas sobre o negócio, o mercado e o ambiente onde a marca vive.
**Objetivo:** Evitar alucinações e garantir que a resposta seja aplicável à realidade do cliente.

*   **O que incluir:**
    *   Descrição do negócio.
    *   Público-alvo detalhado.
    *   Concorrentes (diretos e indiretos).
    *   Diferenciais competitivos.

*   **Exemplo Prático:**
    > "Cafeteria artesanal em São Paulo, público jovem adulto (25-40 anos), concorre com Starbucks e Coffee Lab. Foco em sustentabilidade e comércio justo. Rebranding completo incluindo nova identidade visual e naming. Principais pontos de contato: loja física, embalagens e redes sociais."

---

### E - Example (Exemplo)
**Definição:** Mostre como você quer o resultado final. Defina o formato, o estilo de escrita e as restrições.
**Objetivo:** Garantir que a entrega venha no formato desejado (ex: tom de voz, estrutura de texto).

*   **O que incluir:**
    *   Formato de saída (tabela, lista, texto corrido).
    *   Estilo de escrita (Sentence Case, sem adjetivos exagerados).
    *   Exemplos do que *fazer* e do que *não fazer*.

*   **Exemplo Prático:**
    > "Elabore textos com escrita criativa mas estratégica. A escrita deve ser direta, mas nunca informal demais. Respeite a escrita tradicional (apenas a primeira letra da frase em maiúscula)."

### docs/reference_branding_prompt.md

# Prompt de Branding: Caso Brand_X

Este é o prompt completo utilizado para criar a estratégia de marca da Brand_X, extraído diretamente dos textos apresentados (Evernote).

## Instruções de Projeto - Brand_X

### Descrição
Sou designer de marcas e preciso criar um projeto completo de branding para a Brand_X, uma marca de skincare simplificado que organiza a rotina em três momentos do dia. O projeto será apresentado como case estratégico e deve envolver posicionamento competitivo, identidade visual e verbal completa para uma marca que desafia a lógica estabelecida no mercado brasileiro de cuidados com a pele.

### Set Instructions

**Role:**
Você é um consultor estratégico de branding com expertise em análise de dados qualitativos de clientes e desenvolvimento de posicionamento competitivo para marcas de consumo que reposicionam categorias saturadas através da simplicidade estratégica.

**Action:**
Analisar as transcrições do briefing, plataforma de marca e materiais complementares para desenvolver, nesta ordem de prioridade:
1. Análise de insights estratégicos com identificação de tensões competitivas.
2. Proposta de posicionamento diferenciado versus concorrentes estabelecidos.
3. Direcionamento para personalidade de marca com tom de voz específico.
4. Recomendações para identidade visual e verbal com exemplos aplicados.
5. Estratégia de comunicação para reposicionamento de categoria.

Todos os outputs devem ser integrados em formato de apresentação estratégica.

**Context:**
O cliente é a Brand_X, marca brasileira de skincare que organiza a rotina em três produtos vinculados aos momentos do dia: Haru (manhã), Nami (tarde) e Yoru (noite). A marca compete diretamente contra o mindset de que "skincare eficaz precisa ser complexo" perpetuado por gigantes como La Roche-Posay, Vichy e The Ordinary, e contra a estética clean aspiracional de marcas como Sallve e Care Natural Beauty. É uma resposta ao cansaço gerado pela indústria que lucra com a complexidade, criando o território do "cuidado organizado pelo tempo, não por categorias". Combina eficácia técnica com estética zen e linguagem acessível, rejeitando conscientemente tanto o excesso de etapas quanto o vocabulário científico intimidador. O DNA da marca gira em torno de devolver simplicidade para quem abandonou skincare por achar complicado demais. O job to be done: permitir que pessoas cuidem da pele sem precisar pesquisar, estudar ou montar rotinas - apenas seguir o relógio. Seu público são urbanos entre 20 e 35 anos que desistiram de rotinas elaboradas porque não têm tempo, paciência ou interesse em virar especialistas. São profissionais que buscam praticidade sem abrir mão de qualidade, valorizando produtos que se encaixam naturalmente no ritmo do dia e no clima brasileiro.

**Example:**
Elabore textos com escrita criativa mas estratégica. A escrita deve ser direta, mas nunca informal demais. Pode usar termos técnicos de skincare apenas quando essenciais e sempre com clareza. Todos os textos precisam respeitar a escrita tradicional, onde a primeira letra de cada frase está em maiúscula, exceto para nomes próprios, que deverão ser escritos sempre com início maiúsculo. Exemplo incorreto: Como A Marca Se Comporta e Fala. Exemplo correto: Como a marca se comporta e fala.

*   Evite vícios de linguagem, especialmente o uso de adjetivos em sequência ou construções redundantes (ex.: “colorida e luminosa", “calmo e tranquilo"). Prefira precisão e economia de palavras.
*   Priorize frases naturais e variadas. Não reutilize estruturas, expressões ou aberturas de texto de forma recorrente entre conteúdos diferentes.
*   Quando abordar o mesmo tema, explore ângulos, ritmos e construções distintas, evitando que os textos soem repetitivos ou padronizados.
*   Prefira clareza e fluidez em vez de exagero descritivo. Cada palavra deve ter função clara no texto.
*   Adapte o tom conforme o contexto, mantendo consistência com a identidade da marca, mas sem engessar a linguagem.

### docs/study_guide.md

# Guia de Estudo: Estratégia de Marca com IA

Este guia consolida os aprendizados do webinar sobre como utilizar Inteligência Artificial para criar estratégias de branding robustas e eficientes.

## 1. O Fluxo de Trabalho (Workflow)

A grande virada de chave apresentada é a mudança de "Criar do zero" para "Orquestrar informações".

**O Processo:**
1.  **Coleta:** Grave reuniões, entrevistas e briefings com o cliente.
2.  **Transcrição:** Use ferramentas para transformar o áudio em texto (transcrição completa, não resumo).
3.  **Processamento (Claude):** Importe a transcrição e documentos de apoio para um "Projeto" no Claude.
4.  **Estratégia (RACE):** Use o framework RACE para extrair e estruturar a estratégia.
5.  **Refinamento:** Itere com a IA para ajustar tom de voz e gerar artefatos (apresentações, sites, guias).

## 2. O Framework RACE

Para separar "a criança do adulto" na estruturação de prompts, utilize o método **RACE**:

-   **[R]ole (Papel):** Dê um cargo senior à IA.
-   **[A]ction (Ação):** Liste o que deve ser feito.
-   **[C]ontext (Contexto):** Dê os dados do cliente (batalhas, concorrentes, dores).
-   **[E]xample (Exemplo):** Dê o formato e o estilo de escrita desejado.

> *Consulte o artefato `artifacts/race_framework.md` para detalhes.*

## 3. Estudo de Caso: Brand_X

O webinar utiliza a criação da marca fictícia (ou real) **Brand_X** para ilustrar o processo.

-   **Problema:** O mercado de skincare é complexo e "clean" demais.
-   **Solução Brand_X:** Skincare organizado pelo tempo (Manhã, Tarde, Noite), não por química complexa.
-   **Diferencial de IA:** A IA foi instruída a rejeitar a linguagem "colorida e luminosa" padrão e adotar uma postura direta, econômica e "Wabi-Sabi" (simplicidade imperfeita).

> *Veja o prompt real em `artifacts/saori_branding_prompt.md`.*

## 4. Dicas de Ouro do Presenter

-   **Não peça resumos:** Peça "transcrições completas". Resumos perdem a nuance que a IA precisa para captar a "voz" do cliente.
-   **Artefatos são Poder:** Use a função de "Artifacts" do Claude para gerar entregáveis finais (tabelas, apresentações, sites) prontos para o cliente.
-   **Escrita "Tradicional":** Force a IA a usar *sentence case* (apenas a primeira letra maiúscula). Isso reduz a "cara de IA" e de "marketing barato" dos textos.
-   **Evite Adjetivos Vazios:** Instrua a IA a evitar pares de adjetivos como "calmo e tranquilo" ou "inovador e disruptivo". Prefira descrições funcionais.

## 5. Próximos Passos
1.  Crie um "Projeto" no Claude para sua próxima marca.
2.  Suba todos os PDFs e transcrições que você tem.
3.  Aplique o prompt RACE adaptado.
4.  Peça para gerar uma "Plataforma de Marca" como artefato.

### task.md

# Task: Build Advanced Branding Workflow System

- [x] Extract complete webinar content (RACE, Brand_X, OCR) <!-- id: 0 -->
- [x] Research top branding methodologies (Verbal & Visual) <!-- id: 1 -->
- [x] Create implementation plan <!-- id: 2 -->
- [x] Create Prompt Guide Template from Reference case <!-- id: 3 -->
- [x] Create Figma-ready asset templates <!-- id: 8 -->
- [x] Move templates to protected `.agent/templates/` directory <!-- id: 9 -->
- [x] Build `.agent/rules/branding_agent_rules.md` with Shielding, Context Saver & Reality Check <!-- id: 4 -->
- [x] Create `.agent/workflows/branding_strategy.md` with "Interrogation Mode" <!-- id: 5 -->
- [x] Write `scripts/setup_branding_project.py` automation script <!-- id: 6 -->
- [x] Create Slash Command/Natural Language mapping <!-- id: 10 -->
- [x] Package as Skill (README.md, SKILL.md) for GitHub <!-- id: 11 -->
- [x] Implement "Strategic Consistency Protocol" (Consultant Mode)
- [x] Sanitize Project (Remove specific client references) for Publication
    - [x] Generalize `strategic_framework_reference.md` content
    - [x] Rename `sayori_project_structure.md` to `strategic_framework_reference.md`
    - [x] Replace client references in `branding_agent_rules.md`
    - [x] Verify `branding_strategy.md` for stray references <!-- id: 12 -->
- [ ] Test workflow on Reference case for validation <!-- id: 7 -->
- [x] Prepare Repository for Distribution
    - [x] Create comprehensive `.gitignore`
    - [x] Create detailed `README.md` with installation and workflow steps
    - [x] Organize documentation (`docs/` folder)
    - [x] Verify `setup_branding_project.py` robustness
    - [x] Create `CONTRIBUTING.md` (optional but good for distribution)
    - [x] Push to GitHub remote `origin`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vansearch",
  "slug": "flwr-branding-studio-kit",
  "displayName": "FLWR Branding Studio Kit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770591974557,
    "commit": "https://github.com/openclaw/skills/commit/1e020648a55b9c28684811d88269e6c78d877d1b"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770590866238,
      "commit": "https://github.com/openclaw/skills/commit/c8a00274b13e5c5c48b1b1e97ed5fe30b607cbbd"
    }
  ]
}
```

### bin/cli.js

```javascript
#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const args = process.argv.slice(2);
let clientName = args[0];

if (!clientName) {
  console.error("❌ Error: Client Name is required.");
  console.log("Usage: npx flwr-branding-kit \"Client Name\"");
  process.exit(1);
}

const baseDir = process.cwd();
const safeClientName = clientName.replace(/[^a-zA-Z0-9 \-_]/g, '').trim().replace(/ /g, '_');

const clientDir = path.join(baseDir, 'clients', safeClientName);
const dirs = [
  path.join(clientDir, 'client_intel'),
  path.join(clientDir, 'creative_assets'),
  path.join(clientDir, 'strategy_output', 'brand_assets_md')
];

console.log(`\n🚀 Initializing Branding Project for: ${clientName}...\n`);

// Create directories
dirs.forEach(dir => {
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
    console.log(`✅ Created: ${path.relative(baseDir, dir)}`);
  }
});

// Copy templates
const templateSrc = path.join(__dirname, '..', '.agent', 'templates', 'brand_assets');
const templateDest = path.join(clientDir, 'strategy_output', 'brand_assets_md');

if (fs.existsSync(templateSrc)) {
  const files = fs.readdirSync(templateSrc);
  files.forEach(file => {
    const srcFile = path.join(templateSrc, file);
    const destFile = path.join(templateDest, file);
    if (fs.lstatSync(srcFile).isFile()) {
      fs.copyFileSync(srcFile, destFile);
      console.log(`📋 Copied Template: ${file}`);
    }
  });
} else {
  console.warn(`⚠️ Warning: Templates not found at ${templateSrc}. Skipping copy.`);
}

console.log(`\n🎉 Project setup complete for: ${clientName}`);
console.log(`📂 Location: clients/${safeClientName}/`);
console.log(`\n👉 Next Step: Drop your briefing files into clients/${safeClientName}/client_intel/`);
```

### package.json

```json
{
  "name": "flwr-branding-studio-kit",
  "version": "1.0.0",
  "description": "Transform your AI coding assistant into a Senior Brand Strategist.",
  "main": "bin/cli.js",
  "bin": {
    "flwr-kit": "./bin/cli.js"
  },
  "scripts": {
    "start": "node bin/cli.js"
  },
  "keywords": [
    "branding",
    "ai",
    "agent",
    "strategy",
    "flwr"
  ],
  "author": "FLWR Branding Studio",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/vansearch/FLWR-Branding-Studio-Kit-.git"
  },
  "bugs": {
    "url": "https://github.com/vansearch/FLWR-Branding-Studio-Kit-/issues"
  },
  "homepage": "https://github.com/vansearch/FLWR-Branding-Studio-Kit-#readme"
}
```

### requirements.txt

```text
```

