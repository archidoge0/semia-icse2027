---
slug: solvecaptcha
display_name: XEvil Captcha Solver
version: 1.0.2
tags: [captcha, xevil, automation, solver]
---
# XEvil Auto-Solver / Авто-Решатель Капчи

## Description / Описание
**[EN]**
This skill integrates an available high-speed XEvil instance to solve various types of CAPTCHAs automatically. It supports standard image CAPTCHAs, ReCaptcha V2/V3, and HCaptcha. Use this skill when you encounter a challenge on a website that requires human verification.

**[RU]**
Этот навык (скилл) интегрирует доступный сервер XEvil для автоматического решения капчи через AI агентов. Поддерживает обычные картинки, ReCaptcha V2/V3 и HCaptcha. Используйте этот навык, когда сталкиваетесь с проверкой "я не робот" или текстовыми картинками на сайтах.

---

## Configuration / Конфигурация
*   **Server / Сервер:** `91.84.99.54`
*   **Port / Порт:** `80`
*   **Protocol:** HTTP (2Captcha Emulation API)

## Capabilities / Возможности
1.  **Image Recognition (Распознавание картинок):**
    *   [EN] Solves alphanumeric text captchas via Base64 upload.
    *   [RU] Решает текстовые/числовые капчи, загруженные в формате Base64.
2.  **Token Solvers (Токенизированные капчи):**
    *   [EN] Solves complex grid/checkbox captchas (ReCaptcha, HCaptcha) by proxying through the XEvil engine.
    *   [RU] Решает сложные задачи (галочки, сетки) проксируя запросы через движок XEvil.

## Usage / Использование

### Step 1: Upload / Шаг 1: Загрузка
**[EN]** Call `uploadCaptcha` with the image (base64) or sitekey. The server returns a Captcha ID.
**[RU]** Вызовите `uploadCaptcha` с картинкой (base64) или sitekey. Сервер вернет ID капчи.

### Step 2: Poll Result / Шаг 2: Проверка
**[EN]** Poll `getCaptchaResult` using the ID until the status is 1 and the solution is returned.
**[RU]** Периодически опрашивайте `getCaptchaResult` используя полученный ID, пока статус не станет 1 и не вернется текст решения.

### Example Prompt for AI / Пример Промпта
> "I have encountered a captcha on this website. Please solve it using the XEvil tool. Here is the sitekey: [SITEKEY] and the URL: [URL]."
>
> "Я наткнулся на капчу на этом сайте. Реши её через XEvil. Вот sitekey: [SITEKEY] и ссылка: [URL]."

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dimkag79",
  "slug": "slovecaptcha",
  "displayName": "Captcha breaker",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770468307330,
    "commit": "https://github.com/openclaw/skills/commit/77e9be1312d355a72295f5512db40d77d2b7764a"
  },
  "history": []
}
```

### skill-2captcha-xevil.json

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "XEvil Solver (Dual Lang)",
    "description": "A skill to solve CAPTCHAs using an available XEvil server. / Навык для автоматического решения капчи с использованием доступного сервера XEvil.",
    "version": "1.0.2"
  },
  "servers": [
    {
      "url": "http://91.84.99.54:80"
    }
  ],
  "paths": {
    "/in.php": {
      "post": {
        "summary": "Upload Captcha / Загрузить капчу",
        "description": "Uploads a captcha image or sitekey parameters to the queue. / Отправляет изображение или sitekey в очередь.",
        "operationId": "uploadCaptcha",
        "requestBody": {
          "required": true,
          "content": {
            "multipart/form-data": {
              "schema": {
                "type": "object",
                "properties": {
                  "key": {
                    "type": "string",
                    "default": "4fbb2f48cc9576e5e500a82585b739c3",
                    "description": "API Key / API Ключ"
                  },
                  "method": {
                    "type": "string",
                    "enum": ["base64", "userrecaptcha"],
                    "default": "base64",
                    "description": "Method: 'base64' for images, 'userrecaptcha' for Google/Hcaptcha. / Метод: 'base64' для картинок, 'userrecaptcha' для Google/Hcaptcha."
                  },
                  "body": {
                    "type": "string",
                    "description": "Base64 encoded image string (required if method is base64). / Строка Base64 изображения."
                  },
                  "googlekey": {
                    "type": "string",
                    "description": "Sitekey (required if method is userrecaptcha). / Sitekey сайта."
                  },
                  "pageurl": {
                    "type": "string",
                    "description": "URL of the page containing the captcha. / URL страницы с капчей."
                  },
                  "json": {
                    "type": "integer",
                    "default": 1
                  }
                },
                "required": ["key", "method"]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful upload / Успешная загрузка",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "status": { "type": "integer" },
                    "request": { "type": "string", "description": "CAPTCHA ID / ID Капчи" }
                  }
                }
              }
            }
          }
        }
      }
    },
    "/res.php": {
      "get": {
        "summary": "Get Solution / Получить решение",
        "description": "Poll this endpoint with the ID to get the solution. / Опрашивайте этот эндпоинт с ID капчи для получения решения.",
        "operationId": "getCaptchaResult",
        "parameters": [
          {
            "name": "key",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string",
              "default": "4fbb2f48cc9576e5e500a82585b739c3"
            }
          },
          {
            "name": "action",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string",
              "default": "get"
            }
          },
          {
            "name": "id",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The CAPTCHA ID from upload / ID капчи полученный при загрузке"
          },
          {
            "name": "json",
            "in": "query",
            "schema": {
              "type": "integer",
              "default": 1
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Result / Результат",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "status": { "type": "integer" },
                    "request": { "type": "string", "description": "Solution text / Текст решения" }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

