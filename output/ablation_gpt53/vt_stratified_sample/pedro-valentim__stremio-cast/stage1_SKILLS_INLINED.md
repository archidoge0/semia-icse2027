---
name: stremio-cast
description: Busca conteúdo no Stremio Web e transmite para dispositivos Chromecast usando CATT e Playwright. Use para reproduzir filmes e séries diretamente do Stremio em TVs.
---

# Stremio Cast

Esta skill permite que o Manus automatize a interface web do Stremio para encontrar links de streaming locais e transmiti-los para um dispositivo Chromecast.

## Pré-requisitos

Para que esta skill funcione corretamente, o ambiente deve ter:
1. **Stremio Service** rodando localmente na porta `11470`.
2. **Playwright** instalado para automação do navegador.
3. **CATT (Cast All The Things)** instalado via pip para o casting.

## Fluxo de Trabalho

A skill executa os seguintes passos:
1. Abre a interface web do Stremio (`app.strem.io`).
2. Realiza a busca pelo título solicitado.
3. Seleciona o primeiro resultado e o melhor link de stream disponível.
4. Intercepta a URL do stream gerada pelo servidor local do Stremio (`127.0.0.1:11470`).
5. Envia essa URL para o dispositivo Chromecast especificado usando a ferramenta `catt`.

## Uso

A skill deve ser invocada quando o usuário pedir para "tocar [filme/série] no Chromecast" ou "assistir [título] na TV".

### Parâmetros
- `query`: O nome do filme ou série a ser buscado.
- `device`: (Opcional) O nome do dispositivo Chromecast. Padrão: "Living Room".

### Exemplo de Comando
```bash
python3 scripts/stremio_cast.py "The Matrix" "Quarto"
```

## Notas Importantes
- **Manutenção de Sessão**: O servidor de streaming do Stremio pode exigir que a aba do navegador permaneça aberta para continuar o download do torrent. O script fecha o navegador após iniciar o cast, mas isso pode ser ajustado se o stream cair prematuramente.
- **Seletores CSS**: Os seletores da interface web do Stremio podem mudar. Caso a skill falhe ao clicar em elementos, verifique se os seletores em `scripts/stremio_cast.py` ainda são válidos.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pedro-valentim",
  "slug": "stremio-cast",
  "displayName": "Stremio Casting",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769722293034,
    "commit": "https://github.com/clawdbot/skills/commit/214b485d32590d26340aa0d3be278fa133f5b7ca"
  },
  "history": []
}
```

### scripts/stremio_cast.py

```python
import asyncio
import sys
import subprocess
import time
from playwright.async_api import async_playwright

async def cast_stremio(query, device="Living Room"):
    print(f"[Moltbot] Iniciando Stremio para buscar: {query}")
    
    stremio_url = "https://app.strem.io/shell-v4.4/?streamingServer=https%3A%2F%2F192-168-15-162.519b6502d940.stremio.rocks%3A12470#/"
    stream_url = None

    async with async_playwright() as p:
        # Lançar navegador
        browser = await p.chromium.launch(headless=True, args=['--no-sandbox', '--disable-setuid-sandbox', '--ignore-certificate-errors'])
        context = await browser.new_context()
        page = await context.new_page()

        # Interceptar requisições para encontrar a URL do stream
        async def handle_request(request):
            nonlocal stream_url
            url = request.url
            if 'stremio.rocks' in url and ('/stream/' in url or url.endswith('.mp4')):
                stream_url = url
                print(f"[Moltbot] URL de stream encontrada: {stream_url}")

        page.on("request", handle_request)

        try:
            # 1. Navegar para o Stremio
            await page.goto(stremio_url, wait_until="load", timeout=60000)

            # 2. Buscar conteúdo
            # Esperar pelo input de busca (seletor genérico baseado no rascunho)
            await page.wait_for_selector('input[type="text"]', timeout=10000)
            await page.fill('input[type="text"]', query)
            await page.keyboard.press("Enter")

            # 3. Selecionar o primeiro resultado
            # Seletor baseado no rascunho (.poster-container)
            await page.wait_for_selector('.poster-container', timeout=10000)
            await page.click('.poster-container')

            # 4. Selecionar o stream
            # Seletor baseado no rascunho (.stream-item)
            await page.wait_for_selector('.stream-item', timeout=15000)
            await page.click('.stream-item')

            # 5. Aguardar a URL do stream ser capturada
            start_time = time.time()
            while not stream_url and (time.time() - start_time < 45):
                await asyncio.sleep(1)

            if not stream_url:
                print("Erro: Não foi possível extrair a URL do stream dentro do tempo limite.")
                return False

            # 6. Executar o casting via CATT
            print(f"[Moltbot] Transmitindo para {device}...")
            try:
                # Nota: Assume que 'catt' está instalado no ambiente
                subprocess.Popen(['catt', '-d', device, 'cast', stream_url])
                print(f"Sucesso: Reproduzindo '{query}' em {device}.")
                # Mantemos o script rodando por um tempo para garantir que o stream inicie
                # No ambiente real, o processo pai deve gerenciar o ciclo de vida do navegador
                await asyncio.sleep(10) 
                return True
            except Exception as e:
                print(f"Erro ao executar CATT: {e}")
                return False

        except Exception as e:
            print(f"Erro durante a automação: {e}")
            return False
        finally:
            # Nota: Fechar o navegador pode interromper o servidor local de streaming do Stremio
            # se ele depender da aba aberta. Em uso real, pode ser necessário manter aberto.
            await browser.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python stremio_cast.py <query> [device]")
        sys.exit(1)
    
    query_arg = sys.argv[1]
    device_arg = sys.argv[2] if len(sys.argv) > 2 else "Living Room"
    
    asyncio.run(cast_stremio(query_arg, device_arg))
```

