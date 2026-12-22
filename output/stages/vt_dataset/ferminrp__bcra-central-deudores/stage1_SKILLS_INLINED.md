---
name: bcra-central-deudores
description: >
  Query the BCRA (Banco Central de la República Argentina) Central de Deudores API
  to check the credit status of individuals or companies in Argentina's financial system.
  Use when the user asks to check someone's debt situation, credit report, financial standing,
  rejected checks, or credit history using a CUIT/CUIL/CDI number. Also use when the user
  mentions "central de deudores", "situación crediticia", "deudas BCRA", "cheques rechazados",
  "historial crediticio", "informe crediticio", or wants to know if a person or company has
  debts reported in Argentina's financial system.
---

# BCRA Central de Deudores

Query Argentina's Central Bank debtor registry to obtain credit reports by CUIT/CUIL/CDI.

## API Overview

- **Base URL**: `https://api.bcra.gob.ar`
- **Auth**: None required (public API)
- **Format**: JSON responses
- **Input**: CUIT/CUIL/CDI as integer (no hyphens), e.g. `20123456789`
- **Optional web interface**: `https://compara.ar/deudores/:cuit` (replace `:cuit` with the 11-digit CUIT/CUIL/CDI)

## Endpoints

### 1. Current Debts — `GET /centraldedeudores/v1.0/Deudas/{Identificacion}`

Returns the latest reported debt situation across all financial entities.

```bash
curl -s "https://api.bcra.gob.ar/centraldedeudores/v1.0/Deudas/20123456789"
```

**Response structure:**
```json
{
  "status": 200,
  "results": {
    "identificacion": 20123456789,
    "denominacion": "NOMBRE DE LA PERSONA",
    "periodos": [
      {
        "periodo": "2024-12",
        "entidades": [
          {
            "entidad": "BANCO DE LA NACION ARGENTINA",
            "situacion": 1,
            "fechaSit1": "2020-03-15",
            "monto": 150.0,
            "diasAtrasoPago": 0,
            "refinanciaciones": false,
            "recategorizacionOblig": false,
            "situacionJuridica": false,
            "irrecDisposicionTecnica": false,
            "enRevision": false,
            "procesoJud": false
          }
        ]
      }
    ]
  }
}
```

### 2. Historical Debts — `GET /centraldedeudores/v1.0/Deudas/Historicas/{Identificacion}`

Returns debt history across multiple periods. Useful for tracking how a debtor's situation evolved over time.

```bash
curl -s "https://api.bcra.gob.ar/centraldedeudores/v1.0/Deudas/Historicas/20123456789"
```

**Response structure:** Same as current debts but with multiple periods. Historical entries have simplified entity data (no `fechaSit1`, `diasAtrasoPago`, or observation flags).

### 3. Rejected Checks — `GET /centraldedeudores/v1.0/Deudas/ChequesRechazados/{Identificacion}`

Returns rejected checks reported for the debtor, grouped by rejection cause and entity.

```bash
curl -s "https://api.bcra.gob.ar/centraldedeudores/v1.0/Deudas/ChequesRechazados/20123456789"
```

**Response structure:**
```json
{
  "status": 200,
  "results": {
    "identificacion": 20123456789,
    "denominacion": "NOMBRE DE LA PERSONA",
    "causales": [
      {
        "causal": "SIN FONDOS SUFICIENTES",
        "entidades": [
          {
            "entidad": 44,
            "detalle": [
              {
                "nroCheque": 12345678,
                "fechaRechazo": "2024-05-10",
                "monto": 50000.0,
                "fechaPago": null,
                "fechaPagoMulta": null,
                "estadoMulta": null,
                "ctaPersonal": true,
                "denomJuridica": null,
                "enRevision": false,
                "procesoJud": false
              }
            ]
          }
        ]
      }
    ]
  }
}
```

## Situacion (Credit Classification) Codes

| Code | Commercial Portfolio | Consumer/Housing Portfolio |
|------|---------------------|--------------------------|
| 1 | Normal | Normal |
| 2 | Special follow-up (seguimiento especial) | Low risk (riesgo bajo) |
| 3 | Problematic (con problemas) | Medium risk (riesgo medio) |
| 4 | High insolvency risk (alto riesgo de insolvencia) | High risk (riesgo alto) |
| 5 | Irrecoverable (irrecuperable) | Irrecoverable (irrecuperable) |
| 6 | Irrecoverable by technical disposition | Irrecoverable by technical disposition |

**Situacion 1** is the best status. Any value >= 2 indicates some level of credit risk. Values >= 5 are severe.

## Key Field Notes

- **monto**: Reported in thousands of ARS (miles de pesos)
- **periodo**: Format `YYYY-MM` (the last reported period)
- **fechaSit1**: Date when the debtor was first classified as Situacion 1 at that entity
- **diasAtrasoPago**: Days past due (0 means current)
- **refinanciaciones**: `true` if debt has been refinanced
- **recategorizacionOblig**: `true` if mandatory recategorization applied
- **situacionJuridica**: `true` if under legal proceedings (concordatos, concurso preventivo, quiebra)
- **irrecDisposicionTecnica**: `true` if irrecoverable by technical disposition
- **enRevision**: `true` if the record is under review
- **procesoJud**: `true` if under judicial process

## Workflow

1. **Validate input**: Ensure the CUIT/CUIL/CDI is a valid number (11 digits, no hyphens)
2. **Fetch current debts** first — this is usually what the user wants
3. **Fetch historical debts** if the user asks about evolution or past credit behavior
4. **Fetch rejected checks** if relevant or requested
5. **If user prefers a UI**, share `https://compara.ar/deudores/:cuit` as a quick visual option
6. **Present results** with clear interpretation of the `situacion` codes and amounts

## Error Handling

- **400**: Invalid identification number format
- **404**: No records found for the given CUIT/CUIL/CDI
- **500**: BCRA server error — retry after a moment

When receiving a 404, inform the user that no records were found. This does not necessarily mean the person has no debts — it could mean the CUIT/CUIL/CDI is incorrect.

## Presenting Results

When presenting results to the user:

- Always show the person/company name (`denominacion`)
- Group debts by entity and highlight any `situacion` >= 2 as a warning
- Convert `monto` context: remind the user amounts are in thousands of ARS
- Flag any `true` values in observation fields (refinanciaciones, situacionJuridica, procesoJud, etc.)
- For historical data, show the trend (improving/worsening situation over time)
- For rejected checks, highlight unpaid checks (where `fechaPago` is null)

## OpenAPI Spec

For the complete API schema, see [references/openapi-spec.json](references/openapi-spec.json).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ferminrp",
  "slug": "bcra-central-deudores",
  "displayName": "Central de Deudores BCRA",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771376051129,
    "commit": "https://github.com/openclaw/skills/commit/42b408ce039db59fc37c2ad1a9c4d19f4f97b758"
  },
  "history": []
}
```

### references/openapi-spec.json

```json
{
  "openapi": "3.0.1",
  "info": {
    "title": "Central de Deudores",
    "description": "El servicio permite obtener un informe consolidado por clave de identificación fiscal (CUIT, CUIL o CDI) para una persona humana o jurídica respecto de financiaciones otorgadas por entidades financieras, fideicomisos financieros, entidades no financieras emisoras de tarjetas de crédito / compra, otros proveedores no financieros de créditos, sociedades de garantía recíproca, fondos de garantía de carácter público y proveedores de servicios de crédito entre particulares a través de plataformas.",
    "contact": {
      "name": "API BCRA Consultas Técnicas",
      "email": "Api@bcra.gob.ar"
    },
    "version": "v1.0"
  },
  "servers": [
    {
      "url": "https://api.bcra.gob.ar",
      "description": ""
    }
  ],
  "paths": {
    "/centraldedeudores/v1.0/Deudas/{Identificacion}": {
      "get": {
        "tags": ["Deudas"],
        "parameters": [
          {
            "name": "Identificacion",
            "in": "path",
            "required": true,
            "schema": { "type": "integer", "format": "int64" }
          }
        ],
        "responses": {
          "200": {
            "description": "Success",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/DeudaResponse" }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          },
          "500": {
            "description": "Server Error",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          }
        }
      }
    },
    "/centraldedeudores/v1.0/Deudas/Historicas/{Identificacion}": {
      "get": {
        "tags": ["Deudas"],
        "parameters": [
          {
            "name": "Identificacion",
            "in": "path",
            "required": true,
            "schema": { "type": "integer", "format": "int64" }
          }
        ],
        "responses": {
          "200": {
            "description": "Success",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/HistorialResponse" }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          },
          "500": {
            "description": "Server Error",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          }
        }
      }
    },
    "/centraldedeudores/v1.0/Deudas/ChequesRechazados/{Identificacion}": {
      "get": {
        "tags": ["Deudas"],
        "parameters": [
          {
            "name": "Identificacion",
            "in": "path",
            "required": true,
            "schema": { "type": "integer", "format": "int64" }
          }
        ],
        "responses": {
          "200": {
            "description": "Success",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ChequeResponse" }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          },
          "404": {
            "description": "Not Found",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          },
          "500": {
            "description": "Server Error",
            "content": {
              "application/json": {
                "schema": { "$ref": "#/components/schemas/ErrorResponse" }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "DeudaResponse": {
        "type": "object",
        "properties": {
          "status": { "type": "integer", "format": "int32" },
          "results": { "$ref": "#/components/schemas/Deuda" }
        }
      },
      "Deuda": {
        "type": "object",
        "properties": {
          "identificacion": { "type": "integer", "format": "int64" },
          "denominacion": { "type": "string", "nullable": true },
          "periodos": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/DeudaPeriodo" },
            "nullable": true
          }
        }
      },
      "DeudaPeriodo": {
        "type": "object",
        "properties": {
          "periodo": { "type": "string", "nullable": true },
          "entidades": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/DeudaEntidad" },
            "nullable": true
          }
        }
      },
      "DeudaEntidad": {
        "type": "object",
        "properties": {
          "entidad": { "type": "string", "nullable": true },
          "situacion": { "type": "integer", "format": "int32", "nullable": true },
          "fechaSit1": { "type": "string", "format": "date", "nullable": true },
          "monto": { "type": "number", "format": "double", "nullable": true },
          "diasAtrasoPago": { "type": "number", "format": "double", "nullable": true },
          "refinanciaciones": { "type": "boolean" },
          "recategorizacionOblig": { "type": "boolean" },
          "situacionJuridica": { "type": "boolean" },
          "irrecDisposicionTecnica": { "type": "boolean" },
          "enRevision": { "type": "boolean" },
          "procesoJud": { "type": "boolean" }
        }
      },
      "HistorialResponse": {
        "type": "object",
        "properties": {
          "status": { "type": "integer", "format": "int32" },
          "results": { "$ref": "#/components/schemas/HistorialDeuda" }
        }
      },
      "HistorialDeuda": {
        "type": "object",
        "properties": {
          "identificacion": { "type": "integer", "format": "int64" },
          "denominacion": { "type": "string", "nullable": true },
          "periodos": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/HistorialPeriodo" },
            "nullable": true
          }
        }
      },
      "HistorialPeriodo": {
        "type": "object",
        "properties": {
          "periodo": { "type": "string", "nullable": true },
          "entidades": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/HistorialEntidad" },
            "nullable": true
          }
        }
      },
      "HistorialEntidad": {
        "type": "object",
        "properties": {
          "entidad": { "type": "string", "nullable": true },
          "situacion": { "type": "integer", "format": "int32", "nullable": true },
          "monto": { "type": "number", "format": "double", "nullable": true },
          "enRevision": { "type": "boolean" },
          "procesoJud": { "type": "boolean" }
        }
      },
      "ChequeResponse": {
        "type": "object",
        "properties": {
          "status": { "type": "integer", "format": "int32" },
          "results": { "$ref": "#/components/schemas/ChequeRechazado" }
        }
      },
      "ChequeRechazado": {
        "type": "object",
        "properties": {
          "identificacion": { "type": "integer", "format": "int64" },
          "denominacion": { "type": "string", "nullable": true },
          "causales": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/ChequeCausal" },
            "nullable": true
          }
        }
      },
      "ChequeCausal": {
        "type": "object",
        "properties": {
          "causal": { "type": "string", "nullable": true },
          "entidades": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/ChequeEntidad" },
            "nullable": true
          }
        }
      },
      "ChequeEntidad": {
        "type": "object",
        "properties": {
          "entidad": { "type": "integer", "format": "int64", "nullable": true },
          "detalle": {
            "type": "array",
            "items": { "$ref": "#/components/schemas/ChequeDetalle" },
            "nullable": true
          }
        }
      },
      "ChequeDetalle": {
        "type": "object",
        "properties": {
          "nroCheque": { "type": "number", "format": "double" },
          "fechaRechazo": { "type": "string", "format": "date" },
          "monto": { "type": "number", "format": "double" },
          "fechaPago": { "type": "string", "format": "date", "nullable": true },
          "fechaPagoMulta": { "type": "string", "format": "date", "nullable": true },
          "estadoMulta": { "type": "string", "nullable": true },
          "ctaPersonal": { "type": "boolean" },
          "denomJuridica": { "type": "string", "nullable": true },
          "enRevision": { "type": "boolean" },
          "procesoJud": { "type": "boolean" }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "status": { "type": "integer", "format": "int32" },
          "errorMessages": {
            "type": "array",
            "items": { "type": "string" },
            "nullable": true
          }
        }
      }
    }
  }
}
```

