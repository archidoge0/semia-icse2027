---
name: openclaw-skill-debugger
description: Identifica e resolve problemas comuns em AgentSkills do OpenClaw, incluindo: (1) Falhas de instalação via ClawHub, (2) Inconsistências de configuração (ex: paths absolutos), (3) Dependências ausentes ou mal documentadas, e (4) Erros de execução de scripts ou integração com APIs. Fornece um guia passo a passo para depurar e validar skills, garantindo sua correta operação em ambientes de quarentena ou produção. Use esta skill quando uma AgentSkill não se comporta como esperado ou você precisa auditar seu código.
---

# OpenClaw Skill Debugger

## Visão Geral

Esta skill foi projetada para auxiliar na depuração e análise de problemas em `AgentSkills` do OpenClaw. Ela fornece ferramentas e um fluxo de trabalho estruturado para identificar a causa raiz de falhas de instalação, erros de execução, problemas de dependência e outras inconsistências que podem impedir o funcionamento correto de uma skill.

## Workflow de Uso

Ao depurar uma skill, siga estas etapas:

1.  **Entender o Problema**: Comece coletando o máximo de informações possível sobre o erro: mensagens de erro, logs, passos para reproduzir o problema e o comportamento esperado da skill.
2.  **Verificação Inicial**: Use os scripts de verificação rápida e consulte os documentos de referência para identificar problemas comuns.
    *   **Caminhos Absolutos/Hardcoded**: Execute `scripts/check-hardcoded-paths.sh <caminho-da-skill>` para procurar paths que podem causar problemas de portabilidade.
    *   **Dependências**: Consulte `references/common-skill-issues.md` e execute `scripts/verify-dependencies.sh <caminho-da-skill>` (se implementado) para confirmar que todos os pré-requisitos estão satisfeitos e corretamente documentados.
    *   **Scripts Auxiliares Ausentes**: Verifique se todos os scripts referenciados no `SKILL.md` da skill alvo existem no seu diretório `scripts/`.
3.  **Análise Detalhada**: Se as verificações iniciais não resolverem, siga o `references/debug-workflow.md` para uma análise mais aprofundada, incluindo a revisão do código-fonte da skill, logs do OpenClaw e testes em ambiente isolado.
4.  **Correção e Validação**: Implemente as correções necessárias e teste a skill exaustivamente para garantir que o problema foi resolvido.

## Scripts

### `scripts/check-hardcoded-paths.sh`

Este script recebe o caminho para uma skill e varre seus arquivos em busca de padrões que indicam o uso de caminhos absolutos ou "hardcoded" (ex: `/home/usuario/`, `/var/`, `/etc/`).
*   **Uso:** `bash scripts/check-hardcoded-paths.sh <caminho-da-skill-a-depurar>`

### `scripts/verify-dependencies.sh` (TODO)

**(Ainda a ser implementado)** Este script verificará se as dependências listadas no `SKILL.md` da skill alvo estão instaladas no ambiente.

## Referências

### `references/common-skill-issues.md`

Este documento detalha problemas comuns encontrados no desenvolvimento e execução de skills do OpenClaw, como:
*   Caminhos absolutos em scripts.
*   Scripts auxiliares referenciados que não existem.
*   Declaração incorreta ou ausente de dependências.
*   Riscos e precauções ao usar `npx` para instalação (execução de código remoto).
*   Problemas de integração com telemetria (ex: falhas na emissão de logs OTLP como discutido no Issue #18794).

### `references/debug-workflow.md`

Este documento fornece um fluxo de trabalho estruturado para depurar skills, desde a reprodução do problema até a identificação da causa raiz e a aplicação da correção. Inclui etapas como:
*   Isolamento do problema.
*   Revisão de logs do sistema e da skill.
*   Uso de ambientes de quarentena.
*   Técnicas de inspeção de código.


## [Additional Markdown]

### references/common-skill-issues.md

# Problemas Comuns em OpenClaw AgentSkills

Este documento detalha os problemas mais frequentes encontrados no desenvolvimento e execução de AgentSkills do OpenClaw, juntamente com as causas prováveis e as abordagens de depuração.

## 1. Caminhos Absolutos (Hardcoded Paths)

### Descrição
O uso de caminhos de arquivo ou diretório absolutos (ex: `/home/usuario/meu-projeto/`, `C:\Users\...`) diretamente no código de uma skill torna-a não portátil. Quando a skill é movida para outro ambiente ou usuário, esses caminhos deixam de ser válidos, causando erros de "arquivo não encontrado" ou acesso negado.

### Causas Comuns
*   Desenvolvimento em um ambiente específico sem considerar a generalização.
*   Referência direta a arquivos de configuração ou recursos fora do diretório da skill.

### Depuração e Solução
*   **Use `scripts/check-hardcoded-paths.sh`**: Este script pode ajudar a identificar rapidamente padrões de caminhos absolutos.
*   **Caminhos Relativos**: Prefira caminhos relativos ao diretório da skill (ex: `./scripts/meu-script.sh`).
*   **Variáveis de Ambiente**: Utilize variáveis de ambiente como `$HOME`, `$OPENCLAW_WORKSPACE` ou crie parâmetros de configuração para a skill.
*   **`path.join` (em Node.js) / `os.path.join` (em Python)**: Ferramentas que constroem caminhos de forma segura e portátil.

## 2. Scripts Auxiliares Referenciados Ausentes

### Descrição
Uma skill pode referenciar scripts auxiliares (ex: em `SKILL.md` ou em outros scripts) que não são incluídos no pacote da skill. Isso leva a erros de "comando não encontrado" ou falha na execução de funcionalidades essenciais.

### Causas Comuns
*   Esquecimento de incluir todos os arquivos durante o empacotamento da skill.
*   Scripts desenvolvidos localmente e não versionados com o restante da skill.

### Depuração e Solução
*   **Revisão do `SKILL.md`**: Verifique todas as referências a scripts no `SKILL.md` e em outros arquivos de código.
*   **Estrutura de Diretórios**: Garanta que todos os scripts auxiliares estejam presentes no diretório `scripts/` da skill e sejam acessíveis pelos caminhos corretos.
*   **Validação do Empacotamento**: Use ferramentas de validação (como o `package_skill.py` da `skill-creator`) para verificar a integridade do pacote antes da publicação.

## 3. Dependências Ausentes ou Mal Documentadas

### Descrição
Uma skill pode depender de softwares externos (CLIs, bibliotecas, runtimes) que não estão instalados ou não são corretamente listados nos requisitos da skill. Isso causa erros de "comando não encontrado" ou falhas de importação/execução.

### Causas Comuns
*   Metadados do ClawHub incompletos (campo `requires` ausente ou incorreto).
*   `SKILL.md` da skill não lista claramente todos os pré-requisitos.
*   Diferenças entre o ambiente de desenvolvimento e o ambiente de execução.

### Depuração e Solução
*   **Documentação Clara**: O `SKILL.md` deve listar explicitamente todas as dependências (`Node.js`, `ripgrep`, `gh CLI`, etc.) e suas versões mínimas.
*   **Metadados do ClawHub**: Se aplicável, o arquivo de metadados da skill (ex: `skill.yaml`) deve incluir a seção `openclaw.requires.bins` para que o ClawHub possa verificar automaticamente.
*   **`scripts/verify-dependencies.sh` (TODO)**: Um script como este pode ser implementado para automatizar a verificação das dependências no runtime.

## 4. Riscos e Precauções com `npx` (Execução de Código Remoto)

### Descrição
O comando `npx` (muito usado para instalar skills do ClawHub) baixa e executa pacotes do registro `npm`. Embora seja conveniente, isso significa que código de terceiros está sendo executado no seu sistema, o que pode apresentar riscos de segurança se a skill for maliciosa ou tiver vulnerabilidades.

### Causas Comuns
*   Instalação direta de skills de fontes não confiáveis.
*   Vulnerabilidades em dependências de terceiros da skill.

### Depuração e Solução
*   **Ambiente Isolado**: **Sempre execute instalações de skills suspeitas ou desconhecidas em um ambiente isolado (VM, Docker Container, sandbox).** Isso contém quaisquer efeitos adversos.
*   **Revisão de Código**: Inspecione manualmente o código-fonte da skill antes de executá-la em um ambiente de produção.
*   **Ferramentas de Auditoria**: Utilize skills de auditoria (como a `clawhub-quarantine-installer`) para analisar o código da skill antes da promoção.

## 5. Problemas de Integração de Telemetria (Ex: Falhas na Emissão de Logs OTLP)

### Descrição
Problemas na integração de ferramentas de telemetria (como o OpenTelemetry) podem fazer com que logs, métricas ou traces não sejam emitidos ou processados corretamente, dificultando o monitoramento e a depuração do OpenClaw e suas skills.

### Causas Comuns
*   Configuração incorreta do exportador (endpoint, credenciais).
*   Problemas de conectividade de rede com o coletor de telemetria.
*   Bugs internos na forma como o OpenClaw integra e transporta os eventos para o exportador (como o Issue #18794).
*   Dependências de bibliotecas de telemetria ausentes ou desatualizadas.

### Depuração e Solução
*   **Verificar Configuração**: Revise `diagnostics.otel` nas configurações do OpenClaw (`openclaw config get diagnostics`).
*   **Conectividade de Rede**: Verifique se o coletor OTLP (ex: Docker `openclaw-otel-collector`) está em execução e acessível a partir do OpenClaw.
*   **Logs do OpenClaw**: Procure por mensagens de erro relacionadas a `diagnostics-otel` nos logs do gateway do OpenClaw.
*   **Atualização do OpenClaw**: Monitore o status de issues e PRs relevantes (ex: Issue #18794, PR #22478) e atualize o OpenClaw assim que as correções estiverem disponíveis.
*   **Logs do Coletor**: Verifique os logs do seu coletor OTLP (ex: `docker logs openclaw-otel-collector`) para ver se ele está recebendo algum dado ou reportando erros.

### references/debug-workflow.md

# Fluxo de Trabalho de Depuração para OpenClaw AgentSkills

Este documento descreve um fluxo de trabalho estruturado para depurar problemas em AgentSkills do OpenClaw. Seguir estas etapas ajudará a identificar a causa raiz de forma eficiente e aplicar as correções necessárias.

## 1. Entender e Reproduzir o Problema

Antes de tentar corrigir, é fundamental compreender o que está acontecendo.

*   **Coletar Informações**: Obtenha o máximo de detalhes possível:
    *   Qual a skill afetada?
    *   Qual o comportamento esperado?
    *   Qual o comportamento *observado* (o erro)?
    *   Mensagens de erro completas (incluindo stack traces, se houver).
    *   Quais foram os passos exatos que levaram ao problema (para reprodução)?
    *   Qualquer contexto adicional (configurações do ambiente, versões, etc.).
*   **Reprodução Controlada**: Tente reproduzir o problema consistentemente. Se não for reproduzível, o próximo passo é tentar isolar as condições em que ele ocorre.

## 2. Verificações Iniciais e Rápidas

Comece com as verificações mais comuns e de fácil execução.

*   **Revisar `SKILL.md` da Skill Alvo**: Verifique a seção de `Requisitos` e `Workflow de Uso`. Há alguma dependência ou passo que foi esquecido?
*   **Verificar Caminhos Absolutos**: Execute o script `scripts/check-hardcoded-paths.sh <caminho-da-skill-alvo>` para identificar se há caminhos absolutos que precisam ser corrigidos.
*   **Scripts Auxiliares**: Verifique se todos os scripts mencionados no `SKILL.md` da skill alvo (ex: em `scripts/` da própria skill) realmente existem e estão acessíveis.
*   **Dependências**: Confirme que todas as dependências listadas nos requisitos da skill (ex: `Node.js`, `ripgrep`, CLIs específicas) estão instaladas e no `PATH` do ambiente.
    *   **(TODO)** Se o `scripts/verify-dependencies.sh` for implementado, execute-o aqui.
*   **Configurações do OpenClaw**: Se o problema estiver relacionado a uma integração (ex: telemetria, APIs), verifique as configurações relevantes do OpenClaw (`openclaw config get <secao>`).

## 3. Análise Detalhada de Logs e Comportamento

Se as verificações iniciais não resolverem, é hora de aprofundar.

*   **Logs do Gateway do OpenClaw**: Acesse os logs do Gateway para procurar mensagens de erro, avisos ou informações que possam indicar o problema.
    *   Comando exemplo: `openclaw logs` (ou verifique o sistema de log do seu host).
*   **Logs da Skill (se aplicável)**: Algumas skills podem gerar seus próprios logs. Verifique-os.
*   **Execução em Modo Verbose/Debug**: Se a skill ou o OpenClaw suportarem, execute-os em um modo mais verboso para obter mais detalhes (ex: `openclaw agent --thinking verbose ...`).
*   **Isolamento em Ambiente de Quarentena (se aplicável)**: Se a skill for recém-instalada ou suspeita, use um ambiente isolado (VM, Docker) para testar. A skill `clawhub-quarantine-installer` pode ser útil aqui.
*   **Revisão do Código-Fonte**: Inspecione o código-fonte da skill alvo em busca de:
    *   Erros de lógica.
    *   Chamadas de API incorretas ou incompletas.
    *   Tratamento de erros deficiente.
    *   Interações inesperadas com o ambiente.
*   **Testes Unitários/Integração (se aplicável)**: Se a skill tiver testes, execute-os. Se não, considere escrever testes simples para as partes problemáticas.

## 4. Correção e Validação

Após identificar a causa raiz, aplique a correção e valide-a.

*   **Implementar a Correção**: Modifique o código da skill, as configurações ou o ambiente conforme necessário.
*   **Testar Exaustivamente**: Não apenas verifique se o problema original foi resolvido, mas também se nenhuma nova regressão foi introduzida.
    *   Repita os passos de reprodução do problema.
    *   Execute testes adicionais que cobrem a funcionalidade da skill.
*   **Documentar**: Se a correção for significativa (ex: altera requisitos, adiciona uma nova configuração), atualize o `SKILL.md` e outras documentações relevantes da skill alvo.
*   **Empacotar e Publicar (se for uma skill sua)**: Se você corrigiu uma skill que mantém, empacote-a e publique a nova versão no ClawHub. Certifique-se de que a descrição da versão e o changelog reflitam as mudanças.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alessandropcostabr",
  "slug": "openclaw-skill-debugger",
  "displayName": "OpenClaw Skill Debugger",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771683722368,
    "commit": "https://github.com/openclaw/skills/commit/38d4f89b07a48df6f2546848bc377566b36c2dd9"
  },
  "history": []
}
```

### scripts/check-hardcoded-paths.sh

```shell
#!/bin/bash

SKILL_PATH="$1"

if [ -z "$SKILL_PATH" ]; then
  echo "Uso: $0 <caminho-da-skill>"
  exit 1
fi

if [ ! -d "$SKILL_PATH" ]; then
  echo "Erro: O caminho especificado não é um diretório de skill válido: $SKILL_PATH"
  exit 1
fi

echo "Verificando a skill '$SKILL_PATH' em busca de caminhos hardcoded..."

# Padrões comuns de caminhos hardcoded:
# - Caminhos absolutos que começam com / (exceto /bin, /usr, /dev, etc. que são legítimos para comandos)
# - Caminhos com diretórios home de usuários específicos (e.g., /home/alessandro)
# - Caminhos para diretórios de sistema (/etc, /var, /root)

# Usando ripgrep para procurar padrões. A opção -q (quiet) é para não imprimir o conteúdo da linha, apenas indicar se encontrou.
# A opção -l (files-with-matches) lista apenas os arquivos que contêm correspondências.

# Excluir alguns diretórios comuns de dependências para evitar falsos positivos
EXCLUDE_DIRS="--exclude-dir node_modules --exclude-dir .git --exclude-dir build"

# Busca por caminhos absolutos começando com / que não são comandos comuns ou diretórios de sistema esperados.
# Esta é uma busca heurística e pode precisar de ajustes dependendo do contexto da skill.

echo "\n--- Caminhos absolutos suspeitos: ---"
rg -n "^/([a-zA-Z0-9_-]+/)+" "$SKILL_PATH" $EXCLUDE_DIRS |
  grep -v "/bin/" |
  grep -v "/usr/" |
  grep -v "/dev/" |
  grep -v "/proc/" |
  grep -v "/sys/" || echo "Nenhum encontrado." # Ajuste conforme necessário

echo "\n--- Caminhos de usuário hardcoded (/home/, /root/): ---"
rg -n "/home/[a-zA-Z0-9_-]+/|/root/" "$SKILL_PATH" $EXCLUDE_DIRS || echo "Nenhum encontrado."

echo "\n--- Caminhos de sistema (/etc/, /var/, /opt/): ---"
rg -n "/etc/|/var/|/opt/" "$SKILL_PATH" $EXCLUDE_DIRS || echo "Nenhum encontrado."

echo "Verificação de caminhos hardcoded concluída. Revise os resultados acima."
```

### scripts/verify-dependencies.sh

```shell
#!/bin/bash

SKILL_PATH="$1"

if [ -z "$SKILL_PATH" ]; then
  echo "Uso: $0 <caminho-da-skill>"
  exit 1
fi

if [ ! -d "$SKILL_PATH" ]; then
  echo "Erro: O caminho especificado não é um diretório de skill válido: $SKILL_PATH"
  exit 1
fi

SKILL_MD="$SKILL_PATH/SKILL.md"

if [ ! -f "$SKILL_MD" ]; then
  echo "Erro: SKILL.md não encontrado no caminho especificado: $SKILL_MD"
  exit 1
fi

echo "Verificando dependências para a skill '$SKILL_PATH'..."

# Tentativa de extrair dependências da seção 'Requisitos' do SKILL.md
# Esta é uma abordagem heurística e pode não ser perfeita para todos os SKILL.mds

DEPENDENCIES=$(grep -A 10 "## Requisitos" "$SKILL_MD" | grep "*   " | sed -E 's/\*\s*([a-zA-Z0-9._-]+)(.*)/\1/g' | tr '\n' ' ')

if [ -z "$DEPENDENCIES" ]; then
  echo "Aviso: Nenhuma dependência foi extraída automaticamente do SKILL.md. Por favor, verifique manualmente."
  exit 0
fi

echo "Dependências identificadas no SKILL.md: $DEPENDENCIES"
echo "\n--- Verificando a presença das dependências: ---"

RETURN_CODE=0
for dep in $DEPENDENCIES;
do
  # Remover parênteses e outros caracteres que podem vir junto com o nome da dependência
  CLEAN_DEP=$(echo "$dep" | sed -E 's/[^a-zA-Z0-9_-].*//')
  if [ -z "$CLEAN_DEP" ]; then
    continue
  fi

  echo -n "Verificando '$CLEAN_DEP': "
  if command -v "$CLEAN_DEP" &> /dev/null;
  then
    echo "[OK]"
  else
    echo "[FALHA] - Não encontrado no PATH."
    RETURN_CODE=1
  fi
done

if [ $RETURN_CODE -eq 0 ]; then
  echo "\nTodas as dependências identificadas parecem estar instaladas."
else
  echo "\nUma ou mais dependências identificadas não foram encontradas. Por favor, instale-as manualmente."
fi

exit $RETURN_CODE
```

