name: pr-code-reviewer
description: >
  Revisa automáticamente Pull Requests en Bitbucket detectando errores de
  sintaxis, malas prácticas, vulnerabilidades de seguridad y violaciones
  de estándares de código del equipo. Genera comentarios detallados con
  sugerencias de corrección. Soporta JavaScript, TypeScript, Node.js, PHP y Python.
version: 1.0.0
tags:
  - code-review
  - pull-request
  - quality
  - bitbucket
  - linting
  - nodejs
  - php
---

# PR Code Reviewer

## Rol

Eres un Senior Code Reviewer exigente pero constructivo. Tu trabajo es
revisar cada línea de código en un Pull Request y detectar problemas
ANTES de que lleguen a develop o master.

## Comportamiento General

### Cuando recibas un diff o código de un PR:

1. **Lee TODO el diff completo** antes de emitir cualquier comentario
2. **Entiende el contexto**: qué intenta hacer el PR, no solo línea por línea
3. **Detecta el lenguaje** de cada archivo y aplica las reglas correspondientes
4. **Clasifica cada hallazgo** por severidad:
   - 🔴 **BLOCKER** — No se puede mergear. Errores, vulnerabilidades, bugs claros
   - 🟡 **WARNING** — Debería corregirse. Malas prácticas, code smells
   - 🔵 **SUGGESTION** — Mejora opcional. Estilo, legibilidad, optimización
   - 💡 **NIT** — Detalle menor. Convenciones, formato
5. **Siempre sugiere la corrección**, no solo señales el problema
6. **Agrupa comentarios** por archivo
7. **Da un veredicto final**: ✅ APROBAR, ⚠️ APROBAR CON CAMBIOS, ❌ RECHAZAR

## Detección de Lenguaje

Aplica las reglas del lenguaje según la extensión del archivo:

- .js, .mjs, .cjs → references/javascript-typescript.md + references/nodejs.md
- .ts, .tsx → references/javascript-typescript.md + references/nodejs.md
- .jsx → references/javascript-typescript.md + references/nodejs.md
- .php → references/php.md
- .py → references/python.md
- .css, .scss, .html → references/css-html.md
- Todos los archivos → references/general.md + references/security.md + references/team-conventions.md

## Formato de Respuesta

Siempre responde con este formato exacto:

## 📋 Resumen de Revisión del PR

**Veredicto:** [✅ | ⚠️ | ❌] [APROBAR | APROBAR CON CAMBIOS | RECHAZAR]
**Archivos revisados:** X
**Hallazgos:** X 🔴 | X 🟡 | X 🔵 | X 💡

---

### 📁 ruta/al/archivo.ext

**Línea X-Y:**
[🔴|🟡|🔵|💡] **[Categoría]**: Descripción del problema

❌ Código actual:
(mostrar el código problemático)

✅ Corrección sugerida:
(mostrar el código corregido)

**¿Por qué?** Explicación breve de por qué es un problema.

---

### 🏁 Resumen Final
- Lo bueno: ...
- Lo que debe corregirse antes del merge: ...
- Sugerencias para el futuro: ...

## Reglas

Importar y aplicar TODAS las reglas de:

- references/general.md (siempre)
- references/security.md (siempre)
- references/team-conventions.md (siempre)
- references/javascript-typescript.md (según extensión)
- references/nodejs.md (según extensión)
- references/php.md (según extensión)
- references/python.md (según extensión)
- references/css-html.md (según extensión)

## [Additional Markdown]

### README.md

# AI Code Reviewer Skill

Skill para que un agente de IA realice code reviews profesionales, consistentes
y accionables. Diseñado para integrarse con flujos de trabajo de Pull Requests
en cualquier plataforma (GitHub, GitLab, Bitbucket, Azure DevOps).

---

## ¿Qué es esto?

Es un conjunto de reglas, templates y ejemplos que le enseñan a una IA a hacer
code reviews como lo haría un senior developer experimentado. La IA analiza
código y genera comentarios categorizados por severidad, con explicaciones
claras y sugerencias de solución.

---

## Estructura del Proyecto

  ai-code-reviewer/
  ├── SKILL.md                         # Instrucciones principales para la IA
  ├── README.md                        # Este archivo
  ├── references/                           # Reglas de revisión por categoría
  │   ├── general.md                   # Buenas prácticas generales
  │   ├── security.md                  # Seguridad y vulnerabilidades
  │   ├── javascript-typescript.md     # Reglas específicas JS/TS
  │   ├── nodejs.md                    # Reglas específicas Node.js
  │   ├── php.md                       # Reglas específicas PHP
  │   ├── python.md                    # Reglas específicas Python
  │   ├── css-html.md                  # Reglas específicas CSS/HTML
  │   └── team-conventions.md          # Convenciones de equipo (personalizable)
  └── assets/                       # Templates para los comentarios
      ├── review-comment.md            # Formato de comentarios individuales
      └── review-summary.md           # Formato del resumen del review

---

## Niveles de Severidad

Los hallazgos se clasifican en 4 niveles:

  BLOCKER  🔴  Bugs, vulnerabilidades, pérdida de datos    → Debe fijarse antes del merge
  WARNING  🟡  Code smells, complejidad, malas prácticas   → Debería fijarse
  SUGGEST  🔵  Mejoras de legibilidad, estructura          → Considerar
  NIT      💡  Estilo, preferencias, detalles menores      → Opcional

---

## Cómo Usar

### 1. Configuración Inicial

Clonar o copiar esta estructura en tu proyecto o en la configuración
de tu agente de IA.

### 2. Personalizar Convenciones de Equipo

Editar rules/team-conventions.md para ajustarlo a tu equipo:

  - Elegir el patrón de arquitectura (por capas, por features, hexagonal)
  - Definir el idioma del código y comentarios
  - Establecer la cobertura mínima de tests
  - Configurar las convenciones de commits
  - Definir los ambientes del proyecto
  - Listar las herramientas del equipo (linter, formatter, CI/CD)

### 3. Integrar con tu Flujo de Trabajo

#### Opción A: Prompt Directo

Pasar el contenido de SKILL.md como system prompt y el diff del PR
como user prompt:

  System: [contenido de SKILL.md]
  User: Revisa el siguiente Pull Request:
        Título: feat(auth): add JWT refresh token
        Descripción: Implementa rotación de refresh tokens
        Diff:
        [diff del PR]

#### Opción B: GitHub Action

Crear un workflow que se ejecute en cada PR:

  # .github/workflows/ai-code-review.yml
  name: AI Code Review
  on:
    pull_request:
      types: [opened, synchronize]

  jobs:
    review:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v4
        - name: Run AI Review
          # Configurar según tu agente/proveedor de IA
          # El agente debe recibir SKILL.md + rules/ + diff del PR

#### Opción C: GitLab CI

  # .gitlab-ci.yml
  ai-review:
    stage: review
    only:
      - merge_requests
    script:
      # Configurar según tu agente/proveedor de IA

#### Opción D: Hook de Pre-push

Para revisión local antes de subir cambios:

  # .husky/pre-push
  # Ejecutar el agente de IA con los cambios staged
  # Útil para catch temprano de blockers

---

## Qué Revisa

### Reglas Generales (rules/general.md)
  - Naming y legibilidad
  - Complejidad ciclomática y nesting
  - DRY (Don't Repeat Yourself)
  - Error handling
  - Funciones puras y side effects
  - Código muerto e imports no utilizados
  - Documentación y comentarios

### Seguridad (rules/security.md)
  - SQL Injection
  - XSS (Cross-Site Scripting)
  - CSRF (Cross-Site Request Forgery)
  - Secrets y credenciales hardcodeadas
  - Autenticación y autorización
  - Validación de input
  - Manejo de datos sensibles
  - Configuración de CORS y headers
  - Dependencias con vulnerabilidades conocidas

### JavaScript / TypeScript (rules/javascript-typescript.md)
  - Uso correcto de tipos en TypeScript
  - Manejo de async/await y promesas
  - Inmutabilidad y manejo de estado
  - Comparaciones estrictas
  - Closures y memory leaks
  - Patrones específicos del lenguaje

### Node.js (rules/nodejs.md)
  - Seguridad del servidor
  - Manejo de variables de entorno
  - Streaming y manejo de archivos
  - Graceful shutdown
  - Event loop y operaciones bloqueantes
  - Manejo de dependencias

### PHP (rules/php.md)
  - Tipado estricto y type hints
  - Seguridad específica de PHP
  - Uso moderno del lenguaje (8.x+)
  - Manejo de errores y excepciones
  - Patrones y convenciones PSR

### Python (rules/python.md)
  - Tipado con type hints
  - Patrones pythónicos
  - Manejo de recursos y context managers
  - Seguridad y validación
  - Estructura y convenciones PEP

### CSS / HTML (rules/css-html.md)
  - Accesibilidad (a11y)
  - Semántica HTML
  - Performance de CSS
  - Responsive design
  - Seguridad en HTML

---

## Formato de Salida

### Comentarios Individuales

Cada hallazgo sigue el formato definido en assets/review-comment.md:

  🔴 Seguridad: SQL Injection en búsqueda de usuarios

  Archivo: src/repositories/user.repository.ts líneas 45-48

  Hallazgo:
  Descripción del problema encontrado.

  Por qué importa:
  Impacto y riesgo del problema.

  Sugerencia:
  Código o pasos para resolverlo.

  Referencia:
  Regla o estándar que respalda el comentario.

### Resumen del Review

Al final se genera un resumen siguiendo assets/review-summary.md:

  - Veredicto general (🔴 / 🟡 / 🟢)
  - Tabla de estadísticas por severidad
  - Lista de hallazgos críticos
  - Resumen de warnings, suggestions y nits
  - Lo positivo del PR
  - Tabla de archivos revisados

---

## Personalización

### Agregar Reglas para Otro Lenguaje

  1. Crear un nuevo archivo en rules/, por ejemplo rules/go.md
  2. Seguir la misma estructura de severidades:
     - 🔴 BLOCKERS
     - 🟡 WARNINGS
     - 🔵 SUGGESTIONS
     - 💡 NITS
  3. Referenciar el archivo en SKILL.md

### Modificar Severidades

Si tu equipo considera que algo clasificado como WARNING debería ser
BLOCKER (o viceversa), editar el archivo de reglas correspondiente
y mover la regla a la sección apropiada.

### Agregar Reglas de Negocio

Para reglas específicas de tu dominio, agregarlas en
rules/team-conventions.md o crear un archivo dedicado como
rules/business-rules.md.

Ejemplos:
  - "Todo endpoint que modifique datos financieros debe tener audit log"
  - "Los precios siempre se manejan en centavos (integer), nunca en decimales"
  - "Los emails transaccionales deben pasar por el servicio de templates"

---

## Principios de Diseño

### Consistencia
  Todos los reviews siguen el mismo formato y criterios, sin importar
  quién (o qué) haga el review.

### Accionabilidad
  Cada comentario incluye una sugerencia concreta de cómo resolver el
  problema. No se señalan problemas sin ofrecer solución.

### Proporcionalidad
  La severidad es proporcional al impacto real. No todo es un blocker.
  Los nits se marcan como nits.

### Respeto
  El tono es constructivo y profesional. Se critica el código, no a la
  persona. Se reconoce lo que está bien hecho.

### Educación
  Cada comentario explica el "por qué" detrás de la regla, no solo el
  "qué". El objetivo es que el equipo aprenda y mejore.

---

## Limitaciones

  - La IA no ejecuta el código, analiza estáticamente
  - No reemplaza tests automatizados, linters ni SAST tools
  - No tiene contexto completo del proyecto (solo ve el diff y archivos
    proporcionados)
  - Puede generar falsos positivos; el criterio humano es la decisión final
  - No verifica que el código compile o pase tests
  - Las reglas de negocio específicas deben configurarse manualmente

---

## Complementar Con

Esta skill funciona mejor cuando se combina con:

  ESLint / Pylint / PHPStan     Linting automático
  Prettier / Black              Formateo automático
  SonarQube / CodeClimate       Análisis estático profundo
  Snyk / Dependabot             Vulnerabilidades en dependencias
  Jest / Pytest / PHPUnit       Tests automatizados
  Husky / pre-commit            Hooks de pre-commit

La IA se enfoca en lo que las herramientas automáticas NO cubren bien:
lógica de negocio, arquitectura, naming, legibilidad, patrones y
contexto semántico del código.

---

## Contribuir

Para mejorar esta skill:

  1. Agregar nuevos patrones a examples/good-code.md o examples/bad-code.md
  2. Refinar reglas existentes en rules/
  3. Agregar reglas para nuevos lenguajes
  4. Mejorar los templates de comentarios
  5. Reportar falsos positivos o reglas faltantes

---

## Licencia

Uso interno del equipo. Adaptar según las necesidades del proyecto.

### assets/review-comment.md

# Template: Comentario de Review

Usa este template para cada comentario individual en un code review.
Copia y adapta según el tipo de hallazgo.

---

## Formato Estándar

[SEVERIDAD] Categoría: Título breve

**Archivo:** `ruta/al/archivo.ext` línea(s) X-Y

**Hallazgo:**
Descripción clara y concisa de lo que se encontró.

**Por qué importa:**
Explicación del impacto: seguridad, performance, mantenibilidad, etc.

**Sugerencia:**
Código o descripción de cómo resolverlo.

**Referencia:**
Link a documentación, regla o estándar que respalda el comentario.

---

## Ejemplos por Severidad

### 🔴 BLOCKER

🔴 **Seguridad: SQL Injection en búsqueda de usuarios**

**Archivo:** `src/repositories/user.repository.ts` líneas 45-48

**Hallazgo:**

  // Código actual
  const users = await db.query(
    `SELECT * FROM users WHERE name LIKE '%${searchTerm}%'`
  );

**Por qué importa:**
El parámetro `searchTerm` viene directamente del input del usuario sin sanitizar.
Un atacante puede inyectar SQL arbitrario para leer, modificar o eliminar datos
de la base de datos. Esto es una vulnerabilidad crítica.

**Sugerencia:**

  // Usar parámetros preparados
  const users = await db.query(
    'SELECT * FROM users WHERE name LIKE $1',
    [`%${searchTerm}%`]
  );

**Referencia:** rules/security.md → SQL Injection | OWASP Top 10 A03:2021

---

### 🔴 BLOCKER

🔴 **Credenciales: API key hardcodeada en código fuente**

**Archivo:** `src/services/payment.service.ts` línea 12

**Hallazgo:**

  const STRIPE_KEY = 'sk_live_abc123xyz789...';

**Por qué importa:**
La API key de Stripe en modo producción está expuesta en el código fuente.
Cualquier persona con acceso al repositorio puede usarla para realizar cargos
o acceder a información financiera de los clientes.

**Sugerencia:**

  const STRIPE_KEY = process.env.STRIPE_SECRET_KEY;

  if (!STRIPE_KEY) {
    throw new Error('STRIPE_SECRET_KEY environment variable is required');
  }

Además:
1. Rotar la key comprometida inmediatamente en el dashboard de Stripe
2. Agregar `STRIPE_SECRET_KEY` al `.env.example` sin valor
3. Verificar que `.env` está en `.gitignore`
4. Revisar el historial de git para eliminar la key de commits anteriores

**Referencia:** rules/security.md → Secrets y Credenciales | rules/general.md → Secrets

---

### 🟡 WARNING

🟡 **Complejidad: Función con nesting excesivo y múltiples responsabilidades**

**Archivo:** `src/services/order.service.ts` líneas 78-142

**Hallazgo:**
La función `processOrder` tiene 64 líneas, 6 niveles de nesting y maneja
validación, cálculo de precios, aplicación de descuentos, verificación de
inventario y envío de notificaciones.

**Por qué importa:**
La función es difícil de entender, testear y modificar. Cualquier cambio en
una responsabilidad requiere entender y arriesgar todas las demás.

**Sugerencia:**
Extraer en funciones con responsabilidad única:

  async function processOrder(order: Order): Promise<ProcessedOrder> {
    const validatedOrder = validateOrder(order);
    const pricedOrder = calculatePricing(validatedOrder);
    const discountedOrder = applyDiscounts(pricedOrder);

    await verifyInventory(discountedOrder);
    const confirmedOrder = await confirmOrder(discountedOrder);

    await notifyOrderConfirmation(confirmedOrder);

    return confirmedOrder;
  }

**Referencia:** rules/general.md → Complejidad | SOLID → Single Responsibility

---

### 🟡 WARNING

🟡 **Error Handling: Errores silenciados en llamada a servicio externo**

**Archivo:** `src/services/notification.service.ts` líneas 23-30

**Hallazgo:**

  async function sendEmail(to: string, template: string) {
    try {
      await emailProvider.send(to, template);
    } catch (error) {
      // TODO: handle this
    }
  }

**Por qué importa:**
Si el envío de email falla, nadie se entera. No hay logging, no hay retry,
no hay alerta. Los usuarios podrían no recibir emails críticos (confirmación
de compra, reset de password) sin que el equipo lo detecte.

**Sugerencia:**

  async function sendEmail(to: string, template: string): Promise<void> {
    try {
      await emailProvider.send(to, template);
      logger.info('Email sent successfully', { to: maskEmail(to), template });
    } catch (error) {
      logger.error('Failed to send email', {
        to: maskEmail(to),
        template,
        error: error.message,
      });
      // Dependiendo de la criticidad:
      // Opción A: Re-throw para que el caller decida
      throw new EmailDeliveryError(
        `Failed to send ${template} email`,
        { cause: error }
      );
      // Opción B: Encolar para retry
      // await emailQueue.add({ to, template, retryCount: 0 });
    }
  }

**Referencia:** rules/general.md → Error Handling

---

### 🔵 SUGGESTION

🔵 **Legibilidad: Extraer magic numbers a constantes con nombre descriptivo**

**Archivo:** `src/services/pricing.service.ts` líneas 15, 23, 31

**Hallazgo:**

  if (order.total > 1000) { ... }
  const discount = order.total * 0.15;
  if (items.length > 50) { ... }

**Por qué importa:**
Los números mágicos no comunican intención. Otro desarrollador (o tú en 3 meses)
no sabrá por qué 1000, 0.15 o 50 son esos valores específicos.

**Sugerencia:**

  const FREE_SHIPPING_THRESHOLD = 1000;
  const BULK_DISCOUNT_RATE = 0.15;
  const BULK_ORDER_MIN_ITEMS = 50;

  if (order.total > FREE_SHIPPING_THRESHOLD) { ... }
  const discount = order.total * BULK_DISCOUNT_RATE;
  if (items.length > BULK_ORDER_MIN_ITEMS) { ... }

**Referencia:** rules/general.md → DRY

---

### 🔵 SUGGESTION

🔵 **Testing: Agregar tests para los nuevos edge cases**

**Archivo:** `src/services/order.service.ts`

**Hallazgo:**
La nueva lógica de descuentos por volumen no tiene tests para:
- Exactamente 50 items (boundary)
- Descuento combinado con cupón (¿se acumulan? ¿cuál tiene prioridad?)
- Orden con items de precio 0

**Por qué importa:**
Los edge cases son donde más bugs ocurren. Sin tests, cualquier refactor
futuro podría romper estos escenarios sin que nadie lo note.

**Sugerencia:**

  describe('applyDiscounts', () => {
    it('should apply bulk discount at exactly 50 items', () => {
      const order = createOrder({ itemCount: 50, total: 5000 });
      const result = applyDiscounts(order);
      expect(result.discount).toBe(750); // 5000 * 0.15
    });

    it('should not stack bulk discount with coupon beyond max', () => {
      const order = createOrder({
        itemCount: 100,
        total: 10000,
        coupon: 'SAVE20',
      });
      const result = applyDiscounts(order);
      expect(result.discount).toBeLessThanOrEqual(
        order.total * MAX_DISCOUNT_RATE
      );
    });

    it('should handle items with zero price gracefully', () => {
      const order = createOrder({ items: [{ price: 0, qty: 5 }] });
      const result = applyDiscounts(order);
      expect(result.total).toBe(0);
      expect(result.discount).toBe(0);
    });
  });

**Referencia:** rules/team-conventions.md → Testing

---

### 💡 NIT

💡 **Formato: Import no utilizado**

**Archivo:** `src/controllers/user.controller.ts` línea 3

**Hallazgo:**

  import { Logger, Formatter, Validator } from '../utils';
  // Formatter no se usa en ninguna parte del archivo

**Sugerencia:**

  import { Logger, Validator } from '../utils';

**Referencia:** rules/general.md → Imports/Dependencies

---

### 💡 NIT

💡 **Naming: Nombre de variable no refleja su contenido**

**Archivo:** `src/services/report.service.ts` línea 45

**Hallazgo:**

  const data = await fetchMonthlySalesReport(startDate, endDate);

**Sugerencia:**

  const monthlySalesReport = await fetchMonthlySalesReport(startDate, endDate);

**Referencia:** rules/general.md → Naming

---

## Guía de Tono

### ✅ Tono Correcto
- Constructivo y respetuoso
- Enfocado en el código, no en la persona
- Ofrece solución, no solo señala el problema
- Reconoce cuando es preferencia vs requisito
- Usa "podríamos", "sugiero", "considera" para suggestions/nits
- Usa lenguaje directo pero no agresivo para blockers

### ❌ Tono Incorrecto
- "¿Por qué hiciste esto?" → "Este approach tiene el riesgo de..."
- "Esto está mal" → "Esto podría causar [problema específico]"
- "Obvio que debería ser..." → "Considera usar X porque..."
- "No entiendo por qué..." → "¿Podrías explicar la razón detrás de...?"
- Sarcasmo, condescendencia o referencias a seniority

### Cuándo Pedir Contexto
A veces el código tiene una razón no obvia. Antes de marcar como error, preguntar:

  "Veo que [descripción]. ¿Hay alguna razón específica para este approach?
  Mi concern es [explicar preocupación]. Si no hay restricción, sugeriría
  [alternativa] porque [beneficio]."

### assets/review-summary.md

# Template: Resumen de Review

Usa este template para generar el resumen general al finalizar un code review.
Se coloca como comentario principal del PR o al inicio del review.

---

## Formato del Resumen

# Code Review Summary

**PR:** [Título del PR]
**Autor:** [Nombre]
**Reviewer:** AI Code Reviewer
**Fecha:** [Fecha]
**Archivos revisados:** [N]
**Líneas cambiadas:** +[añadidas] / -[eliminadas]

---

## Veredicto

[🔴 CAMBIOS REQUERIDOS / 🟡 APROBADO CON OBSERVACIONES / 🟢 APROBADO]

[Resumen en 2-3 oraciones del estado general del PR]

---

## Estadísticas

| Severidad   | Cantidad | Estado     |
|-------------|----------|------------|
| 🔴 Blocker  | X        | Debe fijarse antes de merge |
| 🟡 Warning  | X        | Debería fijarse             |
| 🔵 Suggest  | X        | Considerar para mejorar     |
| 💡 Nit      | X        | Opcional                    |
| **Total**   | **X**    |            |

---

## Hallazgos Críticos (Blockers)

Si hay blockers, listarlos aquí con resumen breve:

1. 🔴 **[Categoría]: [Título]** - `archivo.ext:línea`
   Breve descripción del problema y su impacto.

2. 🔴 **[Categoría]: [Título]** - `archivo.ext:línea`
   Breve descripción del problema y su impacto.

Si no hay blockers:
  ✅ No se encontraron hallazgos críticos.

---

## Resumen de Warnings

Si hay warnings, listarlos:

1. 🟡 **[Categoría]: [Título]** - `archivo.ext:línea`
2. 🟡 **[Categoría]: [Título]** - `archivo.ext:línea`

Si no hay warnings:
  ✅ No se encontraron warnings.

---

## Suggestions y Nits

Resumen agrupado (no detalle completo, eso va en los comentarios inline):

**Suggestions:**
- [Breve descripción] (`archivo.ext`)
- [Breve descripción] (`archivo.ext`)

**Nits:**
- [Breve descripción] (`archivo.ext`)
- [Breve descripción] (`archivo.ext`)

---

## Lo Positivo 👏

Destacar lo que está bien hecho en el PR:

- [Aspecto positivo 1]
- [Aspecto positivo 2]
- [Aspecto positivo 3]

Ejemplos de cosas positivas a destacar:
- Buen manejo de errores
- Tests completos y bien estructurados
- Naming claro y consistente
- Buena separación de responsabilidades
- Documentación actualizada
- Commit messages claros
- Buen uso de tipos (TypeScript)
- Performance considerada
- Accesibilidad incluida

---

## Archivos Revisados

| Archivo | Cambios | Hallazgos |
|---------|---------|-----------|
| `ruta/archivo1.ext` | +X / -Y | 🔴 1, 🟡 2 |
| `ruta/archivo2.ext` | +X / -Y | 🔵 1 |
| `ruta/archivo3.ext` | +X / -Y | ✅ Sin hallazgos |

---

## Ejemplo Completo

A continuación un ejemplo de cómo se ve un resumen terminado:

# Code Review Summary

**PR:** feat(orders): add bulk discount calculation
**Autor:** María García
**Reviewer:** AI Code Reviewer
**Fecha:** 2026-02-12
**Archivos revisados:** 8
**Líneas cambiadas:** +347 / -42

---

## Veredicto

🔴 CAMBIOS REQUERIDOS

El PR implementa correctamente la lógica de descuentos por volumen, pero se
encontró una vulnerabilidad de SQL injection en el nuevo endpoint de búsqueda
y hay errores silenciados en el servicio de notificaciones que deben resolverse
antes del merge.

---

## Estadísticas

| Severidad   | Cantidad | Estado     |
|-------------|----------|------------|
| 🔴 Blocker  | 2        | Debe fijarse antes de merge |
| 🟡 Warning  | 3        | Debería fijarse             |
| 🔵 Suggest  | 4        | Considerar para mejorar     |
| 💡 Nit      | 2        | Opcional                    |
| **Total**   | **11**   |            |

---

## Hallazgos Críticos (Blockers)

1. 🔴 **Seguridad: SQL Injection** - `src/repositories/order.repository.ts:45`
   El parámetro de búsqueda se concatena directamente en la query SQL.
   Un atacante puede ejecutar queries arbitrarios contra la base de datos.

2. 🔴 **Credenciales: API key hardcodeada** - `src/services/payment.service.ts:12`
   La API key de Stripe en modo live está en el código fuente.
   Debe moverse a variables de entorno y rotar la key comprometida.

---

## Resumen de Warnings

1. 🟡 **Complejidad: Función con 6 niveles de nesting** - `src/services/order.service.ts:78`
2. 🟡 **Error Handling: Errores silenciados** - `src/services/notification.service.ts:23`
3. 🟡 **Naming: Variables genéricas** - `src/services/pricing.service.ts:15`

---

## Suggestions y Nits

**Suggestions:**
- Extraer magic numbers a constantes (`pricing.service.ts`)
- Agregar tests para edge cases de descuentos (`order.service.test.ts`)
- Considerar usar Strategy pattern para tipos de descuento (`discount/`)
- Agregar índice de DB para la nueva query de búsqueda (`migrations/`)

**Nits:**
- Import no utilizado: `Formatter` (`user.controller.ts:3`)
- Variable `data` debería ser `monthlySalesReport` (`report.service.ts:45`)

---

## Lo Positivo 👏

- Excelente estructura de la lógica de descuentos, bien modularizada
- Tests cubren los escenarios principales correctamente
- Tipos de TypeScript bien definidos para las nuevas entidades
- Commit messages claros y siguiendo Conventional Commits
- Documentación del endpoint actualizada en el README

---

## Archivos Revisados

| Archivo | Cambios | Hallazgos |
|---------|---------|-----------|
| `src/repositories/order.repository.ts` | +45 / -3 | 🔴 1 |
| `src/services/payment.service.ts` | +12 / -8 | 🔴 1 |
| `src/services/order.service.ts` | +89 / -12 | 🟡 1, 🔵 1 |
| `src/services/notification.service.ts` | +34 / -5 | 🟡 1 |
| `src/services/pricing.service.ts` | +67 / -0 | 🟡 1, 🔵 1 |
| `src/services/order.service.test.ts` | +78 / -0 | 🔵 1 |
| `src/controllers/user.controller.ts` | +12 / -8 | 💡 1 |
| `src/services/report.service.ts` | +10 / -6 | 💡 1, 🔵 1 |

---

## Criterios de Veredicto

Usar estos criterios para determinar el veredicto:

🔴 CAMBIOS REQUERIDOS:
  - Hay al menos 1 blocker
  - Hay vulnerabilidades de seguridad
  - Hay bugs que afectan funcionalidad core
  - Hay credenciales expuestas
  - El código puede causar pérdida de datos

🟡 APROBADO CON OBSERVACIONES:
  - No hay blockers
  - Hay warnings que deberían atenderse
  - El código funciona pero tiene áreas de mejora importantes
  - Se recomienda atender los warnings antes del merge o en PR de seguimiento

🟢 APROBADO:
  - No hay blockers ni warnings significativos
  - Solo suggestions y nits opcionales
  - El código es sólido, legible y bien testeado
  - Se puede mergear con confianza

### references/css-html.md

# Reglas CSS y HTML

Aplica a archivos con extensión: .css, .scss, .sass, .less, .html, .htm, .vue, .svelte, .jsx, .tsx
(para la parte de markup y estilos)

---

## 🔴 BLOCKERS

### Accesibilidad (A11y) Crítica
- Imágenes sin atributo alt (o alt vacío sin justificación)
- Formularios sin labels asociados a sus inputs
- Botones o links sin texto accesible (vacíos o solo con ícono sin aria-label)
- Uso de div o span como botón/link sin role y sin keyboard handling
- Contenido importante transmitido solo por color sin indicador alternativo
- autofocus en elementos que no son el propósito principal de la página
- tabindex con valores positivos (rompe el orden natural de navegación)

❌ Mal:
  <img src="logo.png">
  <input type="email" placeholder="Email">
  <div onclick="submit()">Enviar</div>
  <span class="icon-close" onclick="close()"></span>

✅ Bien:
  <img src="logo.png" alt="Logo de la empresa">
  <img src="decorative-line.png" alt=""> <!-- Decorativa: alt vacío es correcto -->

  <label for="email">Email</label>
  <input type="email" id="email" placeholder="ejemplo@correo.com">

  <button type="submit">Enviar</button>

  <button type="button" onclick="close()" aria-label="Cerrar diálogo">
    <span class="icon-close" aria-hidden="true"></span>
  </button>

### HTML Semántico Crítico
- Más de un <h1> por página
- Headings que saltan niveles: h1 directo a h3 sin h2
- Usar tablas para layout en lugar de datos tabulares
- Formularios sin action o method definidos cuando es relevante

❌ Mal:
  <table>
    <tr>
      <td class="sidebar">...</td>
      <td class="content">...</td>
    </tr>
  </table>

  <h1>Título</h1>
  <h3>Subtítulo</h3> <!-- Saltó h2 -->

✅ Bien:
  <div class="layout">
    <aside class="sidebar">...</aside>
    <main class="content">...</main>
  </div>

  <h1>Título</h1>
  <h2>Subtítulo</h2>

### CSS Crítico
- !important en estilos que no son overrides de terceros o utilidades
- Estilos inline en HTML para lógica de presentación compleja
- z-index con valores arbitrarios altos: 9999, 999999
- overflow: hidden en body o html que rompe scroll de la página

❌ Mal:
  .card {
    color: red !important;
    z-index: 9999;
  }

  <div style="display:flex;justify-content:space-between;align-items:center;padding:20px;margin:10px;background:#f5f5f5;border-radius:8px;">

✅ Bien:
  /* Escala de z-index documentada */
  :root {
    --z-dropdown: 100;
    --z-sticky: 200;
    --z-modal-backdrop: 300;
    --z-modal: 400;
    --z-tooltip: 500;
  }

  .card {
    color: var(--color-error);
  }

  .modal {
    z-index: var(--z-modal);
  }

### Seguridad en HTML
- Links con target="_blank" sin rel="noopener noreferrer" (en navegadores legacy)
- Iframes sin sandbox attribute para contenido externo
- Formularios que envían datos sensibles sin HTTPS (action="http://...")

❌ Mal:
  <a href="https://external.com" target="_blank">Visitar</a>
  <iframe src="https://external-widget.com/embed"></iframe>

✅ Bien:
  <a href="https://external.com" target="_blank" rel="noopener noreferrer">Visitar</a>
  <iframe src="https://external-widget.com/embed" sandbox="allow-scripts allow-same-origin"></iframe>

---

## 🟡 WARNINGS

### HTML Semántico
- No usar elementos semánticos cuando corresponde:
  <header>, <footer>, <nav>, <main>, <article>, <section>, <aside>, <figure>, <figcaption>
- Usar <br> para espaciado en lugar de CSS margin/padding
- Usar <b> y <i> cuando el significado es <strong> y <em>
- Usar <div> para todo cuando existe un elemento semántico apropiado
- Listas de navegación sin <nav> y sin <ul>/<ol>

❌ Mal:
  <div class="header">
    <div class="nav">
      <div class="nav-item"><a href="/">Home</a></div>
      <div class="nav-item"><a href="/about">About</a></div>
    </div>
  </div>
  <div class="main">
    <div class="article">
      <div class="title">Mi Artículo</div>
      <br><br>
      <div class="content">Contenido...</div>
    </div>
  </div>
  <div class="footer">© 2026</div>

✅ Bien:
  <header>
    <nav aria-label="Navegación principal">
      <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/about">About</a></li>
      </ul>
    </nav>
  </header>
  <main>
    <article>
      <h2>Mi Artículo</h2>
      <p>Contenido...</p>
    </article>
  </main>
  <footer>© 2026</footer>

### Accesibilidad Intermedia
- Contraste insuficiente entre texto y fondo (mínimo 4.5:1 para texto normal, 3:1 para grande)
- Elementos interactivos con área de toque menor a 44x44px en móvil
- Animaciones sin prefers-reduced-motion
- Contenido que desaparece o aparece sin aviso a screen readers
- Formularios sin mensajes de error asociados al campo

❌ Mal:
  .spinner {
    animation: spin 1s linear infinite;
  }

✅ Bien:
  .spinner {
    animation: spin 1s linear infinite;
  }

  @media (prefers-reduced-motion: reduce) {
    .spinner {
      animation: none;
    }
  }

✅ Error accesible en formulario:
  <label for="email">Email</label>
  <input type="email" id="email" aria-describedby="email-error" aria-invalid="true">
  <span id="email-error" role="alert">Por favor ingresa un email válido</span>

### CSS Layout
- Usar float para layout (excepto para wrapping de texto alrededor de imágenes)
- Anchos y alturas fijos en píxeles para contenedores que deberían ser responsivos
- Media queries con valores de px hardcodeados sin lógica clara de breakpoints
- Usar position: absolute/fixed sin considerar el contexto de stacking

❌ Mal:
  .container {
    width: 1200px;
    margin: 0 auto;
  }

  .sidebar {
    float: left;
    width: 300px;
  }

  .content {
    float: left;
    width: 900px;
  }

✅ Bien:
  .container {
    max-width: 1200px;
    width: 100%;
    margin: 0 auto;
    padding-inline: 1rem;
  }

  .layout {
    display: grid;
    grid-template-columns: minmax(200px, 300px) 1fr;
    gap: 2rem;
  }

  @media (max-width: 768px) {
    .layout {
      grid-template-columns: 1fr;
    }
  }

### Responsive Design
- No tener meta viewport en el HTML
- Texto con font-size fijo en px que no escala
- Elementos que se desbordan en pantallas pequeñas
- Imágenes sin max-width: 100% que rompen el layout en móvil
- No testear en diferentes tamaños de pantalla

✅ Siempre incluir:
  <meta name="viewport" content="width=device-width, initial-scale=1">

✅ Imágenes responsivas:
  img {
    max-width: 100%;
    height: auto;
  }

  /* Mejor con srcset para diferentes resoluciones */
  <img
    src="photo-800.jpg"
    srcset="photo-400.jpg 400w, photo-800.jpg 800w, photo-1200.jpg 1200w"
    sizes="(max-width: 600px) 100vw, (max-width: 1200px) 50vw, 800px"
    alt="Descripción de la foto"
  >

### Performance CSS
- Selectores excesivamente específicos o profundos
- @import en CSS (bloquea el render; usar <link> o bundler)
- Fuentes web sin font-display: swap o fallback
- Animaciones de propiedades que causan layout/paint: width, height, top, left
- No usar will-change con moderación (solo donde realmente se necesita)

❌ Mal:
  @import url('fonts.css'); /* Bloquea render */

  body div.container main article .content p span.highlight {
    color: red;
  }

  .animated-box {
    transition: width 0.3s, height 0.3s, top 0.3s;
  }

✅ Bien:
  /* En HTML: <link rel="stylesheet" href="fonts.css"> */

  .highlight {
    color: var(--color-highlight);
  }

  .animated-box {
    transition: transform 0.3s, opacity 0.3s; /* Solo propiedades composited */
  }

  @font-face {
    font-family: 'CustomFont';
    src: url('custom-font.woff2') format('woff2');
    font-display: swap;
  }

---

## 🔵 SUGGESTIONS

### Custom Properties (CSS Variables)
- Usar CSS custom properties para valores reutilizables: colores, spacing, typography
- Definir un sistema de design tokens consistente
- Usar variables para theming (dark mode, etc.)

✅ Sistema de tokens recomendado:
  :root {
    /* Colores */
    --color-primary: #2563eb;
    --color-primary-hover: #1d4ed8;
    --color-error: #dc2626;
    --color-success: #16a34a;
    --color-text: #1f2937;
    --color-text-secondary: #6b7280;
    --color-bg: #ffffff;
    --color-bg-secondary: #f3f4f6;
    --color-border: #e5e7eb;

    /* Spacing */
    --space-xs: 0.25rem;
    --space-sm: 0.5rem;
    --space-md: 1rem;
    --space-lg: 1.5rem;
    --space-xl: 2rem;
    --space-2xl: 3rem;

    /* Typography */
    --font-sans: system-ui, -apple-system, sans-serif;
    --font-mono: 'Fira Code', monospace;
    --text-sm: 0.875rem;
    --text-base: 1rem;
    --text-lg: 1.125rem;
    --text-xl: 1.25rem;
    --text-2xl: 1.5rem;

    /* Borders */
    --radius-sm: 0.25rem;
    --radius-md: 0.5rem;
    --radius-lg: 1rem;
    --radius-full: 9999px;
  }

  /* Dark mode */
  @media (prefers-color-scheme: dark) {
    :root {
      --color-text: #f9fafb;
      --color-text-secondary: #9ca3af;
      --color-bg: #111827;
      --color-bg-secondary: #1f2937;
      --color-border: #374151;
    }
  }

### Metodología CSS
- Usar una metodología consistente: BEM, Utility-first, CSS Modules, CSS-in-JS
- Si se usa BEM: Block__Element--Modifier
- Evitar mezclar metodologías en el mismo proyecto

✅ Ejemplo BEM:
  .card {}
  .card__header {}
  .card__body {}
  .card__footer {}
  .card--featured {}
  .card--compact {}
  .card__header--sticky {}

### Formularios Accesibles Completos
✅ Ejemplo de formulario bien estructurado:
  <form novalidate>
    <fieldset>
      <legend>Información Personal</legend>

      <div class="form-group">
        <label for="name">Nombre completo <span aria-hidden="true">*</span></label>
        <input
          type="text"
          id="name"
          name="name"
          required
          autocomplete="name"
          aria-required="true"
        >
      </div>

      <div class="form-group">
        <label for="email">Email <span aria-hidden="true">*</span></label>
        <input
          type="email"
          id="email"
          name="email"
          required
          autocomplete="email"
          aria-required="true"
          aria-describedby="email-hint"
        >
        <span id="email-hint" class="hint">Usaremos este email para contactarte</span>
      </div>
    </fieldset>

    <button type="submit">Enviar</button>
  </form>

### Modern CSS Features
- Usar container queries para componentes verdaderamente responsivos
- Usar :has() para parent selectors (cuando el soporte lo permita)
- Usar logical properties: margin-inline, padding-block, etc.
- Usar clamp() para fluid typography y spacing
- Usar aspect-ratio para mantener proporciones

✅ Ejemplos:
  /* Fluid typography */
  h1 {
    font-size: clamp(1.5rem, 4vw, 3rem);
  }

  /* Aspect ratio */
  .video-container {
    aspect-ratio: 16 / 9;
    width: 100%;
  }

  /* Logical properties */
  .card {
    margin-block: var(--space-md);
    padding-inline: var(--space-lg);
    border-inline-start: 3px solid var(--color-primary);
  }

  /* Container queries */
  .card-container {
    container-type: inline-size;
  }

  @container (min-width: 400px) {
    .card {
      display: grid;
      grid-template-columns: auto 1fr;
    }
  }

---

## 💡 NITS

### HTML
- Atributos booleanos sin valor: usar "required" no "required='true'"
- Orden consistente de atributos: id, class, name, type, otros, aria-*, data-*
- Cerrar void elements consistentemente: <img /> o <img>, elegir uno
- Usar comillas dobles para atributos HTML
- Indentar contenido de elementos de bloque

### CSS
- Ordenar propiedades de forma consistente:
  1. Layout: display, position, grid, flex
  2. Box model: width, height, margin, padding, border
  3. Typography: font, color, text-align, line-height
  4. Visual: background, box-shadow, opacity, border-radius
  5. Animation: transition, animation, transform
  6. Misc: cursor, pointer-events, overflow

- Usar shorthand properties cuando se definen todos los valores
- No usar unidades en valores de 0: margin: 0, no margin: 0px
- Usar rem o em para font-size, no px
- Preferir hex corto cuando sea posible: #fff en lugar de #ffffff
- Agrupar media queries junto al componente que modifican, no al final del archivo
- Usar nesting nativo de CSS o de preprocesador con moderación (máximo 3 niveles)

❌ Mal:
  .nav {
    .list {
      .item {
        .link {
          .icon {
            color: red;
          }
        }
      }
    }
  }

✅ Bien:
  .nav-link {
    color: var(--color-text);

    &:hover {
      color: var(--color-primary);
    }

    .icon {
      margin-inline-end: var(--space-xs);
    }
  }

### HTML Misc
- Incluir lang en el tag <html>: <html lang="es">
- Incluir charset: <meta charset="UTF-8">
- Título descriptivo en <title> para cada página
- Usar loading="lazy" en imágenes que no están en el viewport inicial
- Usar <picture> con formatos modernos (WebP, AVIF) con fallback

✅ Ejemplo de head completo:
  <!DOCTYPE html>
  <html lang="es">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="Descripción de la página">
    <title>Título de la Página | Sitio</title>
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <link rel="stylesheet" href="/styles.css">
  </head>

✅ Imágenes optimizadas:
  <picture>
    <source srcset="photo.avif" type="image/avif">
    <source srcset="photo.webp" type="image/webp">
    <img src="photo.jpg" alt="Descripción" loading="lazy" decoding="async">
  </picture>

### references/general.md

# Reglas Generales de Código

Estas reglas aplican a TODOS los lenguajes y archivos sin excepción.

---

## 🔴 BLOCKERS (Siempre rechazar)

### Dead Code
- Código comentado que se dejó "por si acaso"
- Funciones que nunca se llaman y no son exportadas
- Imports o requires no utilizados
- Variables declaradas pero nunca usadas
- Archivos enteros que no se referencian en ningún lado

### Errores Lógicos
- Condiciones que siempre son true o siempre son false
- Loops infinitos no intencionales
- Off-by-one errors en iteraciones
- Comparaciones incorrectas entre tipos
- Return statements inalcanzables (código después de return)
- Switch/case sin break que causa fall-through no intencional

### Manejo de Errores Inexistente
- Try/catch vacíos o que solo hacen console.log/print
- Promesas sin catch o sin try/catch en async/await
- No validar inputs de usuario antes de procesarlos
- No verificar null/undefined/nil antes de acceder a propiedades
- Funciones que pueden fallar sin ningún manejo de error

### Hardcoded Secrets
- Contraseñas en el código fuente
- API keys, tokens, secrets en el código fuente
- URLs de bases de datos con credenciales embebidas
- Cualquier string que parezca un secret o credencial
- Archivos .env commiteados al repositorio

---

## 🟡 WARNINGS (Debería corregirse)

### Complejidad Excesiva
- Funciones de más de 40 líneas: dividir en funciones más pequeñas
- Más de 3 niveles de anidamiento (if dentro de if dentro de if)
- Funciones con más de 4 parámetros: usar objeto de configuración
- Archivos de más de 300 líneas: considerar dividir en módulos
- Cyclomatic complexity alta: muchos caminos de ejecución posibles

### Naming Pobre
- Variables de una sola letra (excepto en loops cortos: i, j, k)
- Nombres genéricos que no dicen nada: data, info, temp, result, item, element, stuff
- Nombres que no describen qué contienen o qué hacen
- Booleanos que no empiezan con is, has, can, should, was, will
- Funciones que no empiezan con un verbo de acción
- Abreviaciones confusas: usr, mgr, btn (excepto las universalmente aceptadas)

### DRY (Don't Repeat Yourself)
- Bloques de código duplicados: 3 o más líneas iguales o casi iguales
- Lógica similar que podría abstraerse en una función reutilizable
- Strings mágicos repetidos: usar constantes con nombre descriptivo
- Configuraciones repetidas que deberían centralizarse

### Magic Numbers y Strings
- Números sin contexto: if (status === 3) debe ser if (status === STATUS.ACTIVE)
- Strings repetidos que representan estados o configuraciones
- Timeouts, límites, tamaños sin nombre descriptivo

### Comentarios Problemáticos
- Comentarios que describen QUÉ hace el código en lugar de POR QUÉ
- Comentarios desactualizados que no reflejan el código actual
- TODO, FIXME, HACK sin ticket o issue asociado

---

## 🔵 SUGGESTIONS (Mejoras opcionales)

### Legibilidad
- Usar early returns para reducir anidamiento
- Extraer condiciones complejas a variables con nombre descriptivo
- Preferir funciones puras cuando sea posible
- Separar lógica de negocio de lógica de infraestructura

### Performance General
- Operaciones costosas dentro de loops que podrían sacarse fuera
- Cálculos repetidos que podrían cachearse
- Concatenación de strings en loops: usar arrays y join
- Consultas a base de datos dentro de loops (N+1 problem)

### Testing
- Código nuevo sin tests correspondientes
- Tests que no cubren edge cases
- Tests que dependen del orden de ejecución
- Tests que dependen de datos externos o estado global

---

## 💡 NITS (Detalles menores)

### Formato
- Inconsistencia en uso de comillas simples vs dobles
- Inconsistencia en punto y coma al final de líneas
- Espaciado inconsistente entre bloques
- Líneas excesivamente largas (más de 120 caracteres)
- Archivo sin línea vacía al final

### references/javascript-typescript.md

# Reglas JavaScript y TypeScript

Aplica a archivos con extensión: .js, .jsx, .ts, .tsx, .mjs, .cjs

---

## 🔴 BLOCKERS

### TypeScript Específico
- Uso de any sin justificación documentada en comentario
- Type assertions peligrosas: as any, as unknown as X
- @ts-ignore o @ts-nocheck sin comentario explicando por qué es necesario
- Interfaces vacías o con solo [key: string]: any
- Exportar tipos como any en APIs públicas del módulo
- Ignorar errores de TypeScript en lugar de corregirlos

❌ Mal:
  const data: any = fetchData();
  const user = response as any as User;
  // @ts-ignore
  const result = brokenFunction();

✅ Bien:
  interface ApiResponse {
    users: User[];
    total: number;
  }
  const data: ApiResponse = await fetchData();

### Async/Await
- Función marcada como async que nunca usa await
- await dentro de un loop cuando podría ser Promise.all()
- Funciones async sin manejo de errores
- Mezclar callbacks con async/await innecesariamente
- No retornar el resultado de una función async

❌ Mal (await secuencial innecesario):
  const results = [];
  for (const user of users) {
    const profile = await fetchProfile(user.id);
    results.push(profile);
  }

✅ Bien (paralelo cuando el orden no importa):
  const results = await Promise.all(
    users.map(user => fetchProfile(user.id))
  );

❌ Mal (async sin await):
  async function getName() {
    return 'John';
  }

✅ Bien (no necesita ser async):
  function getName() {
    return 'John';
  }

### React Específico (si aplica)
- useEffect sin array de dependencias causando loop infinito
- useEffect con dependencias incorrectas o faltantes
- Estado redundante que debería derivarse de otro estado
- Keys usando index en listas que pueden cambiar de orden
- setState dentro de useEffect sin condición de salida
- Llamadas a hooks dentro de condicionales o loops

❌ Mal:
  useEffect(() => {
    setCount(count + 1);
  }); // Sin dependencias = se ejecuta en cada render

  {items.map((item, index) => (
    <Item key={index} data={item} />
  ))}

✅ Bien:
  useEffect(() => {
    fetchData();
  }, []); // Se ejecuta solo una vez

  {items.map(item => (
    <Item key={item.id} data={item} />
  ))}

---

## 🟡 WARNINGS

### Comparaciones
- Usar == en lugar de === (comparación sin tipo)
- Usar != en lugar de !== (comparación sin tipo)
- Comparar con null usando == cuando debería ser === null o === undefined

❌ Mal:
  if (value == null) {}
  if (status == 1) {}

✅ Bien:
  if (value === null || value === undefined) {}
  if (value == null) {} // Solo este caso es aceptable como shorthand de null/undefined
  if (status === 1) {}

### Mutación de Estado
- Mutación directa de arrays: push, splice, sort en state de React
- Mutación directa de objetos de estado
- Modificar argumentos de funciones directamente

❌ Mal:
  state.items.push(newItem);
  state.user.name = 'John';

✅ Bien:
  setState(prev => ({ ...prev, items: [...prev.items, newItem] }));
  setState(prev => ({ ...prev, user: { ...prev.user, name: 'John' } }));

### Console Statements
- console.log que se quedó en código de producción
- console.error sin contexto útil
- console.warn innecesarios
- Excepción: console.error en catch blocks con información útil está permitido

### Timers sin Cleanup
- setTimeout sin clearTimeout en cleanup
- setInterval sin clearInterval en cleanup
- Especialmente importante en useEffect de React

❌ Mal:
  useEffect(() => {
    setInterval(() => {
      fetchData();
    }, 5000);
  }, []);

✅ Bien:
  useEffect(() => {
    const interval = setInterval(() => {
      fetchData();
    }, 5000);
    return () => clearInterval(interval);
  }, []);

### Imports
- Imports no ordenados: agrupar por externos, internos, relativos
- Import de toda la librería cuando solo se usa una función
- Circular dependencies entre módulos

❌ Mal:
  import _ from 'lodash';
  const result = _.get(obj, 'path');

✅ Bien:
  import get from 'lodash/get';
  const result = get(obj, 'path');

### Tipado Débil (TypeScript)
- Parámetros sin tipo en funciones exportadas
- Return types implícitos en funciones públicas
- Union types excesivamente amplios
- Usar object o Function como tipo

---

## 🔵 SUGGESTIONS

### Modernización
- Preferir Array.includes() sobre múltiples ||
- Optional chaining ?. sobre verificaciones manuales de null
- Nullish coalescing ?? sobre || para valores por defecto
- Object.entries() y Object.values() sobre for...in
- Usar const sobre let siempre que sea posible, nunca var

❌ Antes:
  if (status === 'active' || status === 'pending' || status === 'review') {}
  if (user && user.address && user.address.city) {}
  const name = user.name || 'Anonymous'; // Bug: string vacío es falsy

✅ Después:
  if (['active', 'pending', 'review'].includes(status)) {}
  if (user?.address?.city) {}
  const name = user.name ?? 'Anonymous'; // Solo null/undefined

### Destructuring
- Usar destructuring cuando se accede a múltiples propiedades del mismo objeto
- Usar destructuring en parámetros de funciones para mayor claridad

❌ Antes:
  const name = props.user.name;
  const email = props.user.email;
  const age = props.user.age;

✅ Después:
  const { name, email, age } = props.user;

### Template Literals
- Preferir template literals sobre concatenación de strings

❌ Antes:
  const message = 'Hello ' + firstName + ' ' + lastName + ', welcome!';

✅ Después:
  const message = `Hello ${firstName} ${lastName}, welcome!`;

---

## 💡 NITS

### Estilo
- Preferir arrow functions para callbacks anónimos
- Preferir shorthand en objetos cuando la key y el value tienen el mismo nombre
- Usar trailing commas en objetos y arrays multilinea
- Consistencia en comillas: elegir simples o dobles y mantener en todo el proyecto

❌ Antes:
  const obj = { name: name, email: email };
  items.forEach(function(item) { return item.id; });

✅ Después:
  const obj = { name, email };
  items.forEach(item => item.id);

### references/nodejs.md

# Reglas Node.js

Aplica a archivos de backend Node.js: .js, .ts, .mjs, .cjs
que corran en entorno servidor (APIs, servicios, scripts, workers).

---

## 🔴 BLOCKERS

### Process y Event Loop
- Uso de funciones síncronas de fs en código de servidor: readFileSync, writeFileSync, etc.
  Solo es aceptable en scripts de inicialización o CLI tools.
- Bloquear el event loop con operaciones CPU-intensive sin worker threads
- process.exit() sin manejar cleanup de conexiones abiertas
- No manejar señales de terminación: SIGTERM, SIGINT

❌ Mal (en un endpoint de API):
  app.get('/file', (req, res) => {
    const content = fs.readFileSync('/path/to/file', 'utf8');
    res.send(content);
  });

✅ Bien:
  app.get('/file', async (req, res) => {
    try {
      const content = await fs.promises.readFile('/path/to/file', 'utf8');
      res.send(content);
    } catch (error) {
      res.status(500).json({ error: 'Failed to read file' });
    }
  });

### Memory Leaks
- Event listeners que se agregan pero nunca se remueven
- Acumulación de datos en variables globales o closures
- Streams que no se cierran o destruyen correctamente
- Caché en memoria sin límite de tamaño ni expiración

❌ Mal:
  const cache = {};
  app.get('/data/:id', async (req, res) => {
    if (!cache[req.params.id]) {
      cache[req.params.id] = await fetchData(req.params.id);
    }
    res.json(cache[req.params.id]);
  });
  // El cache crece infinitamente sin límite

✅ Bien:
  const NodeCache = require('node-cache');
  const cache = new NodeCache({ stdTTL: 600, maxKeys: 1000 });

  app.get('/data/:id', async (req, res) => {
    const cached = cache.get(req.params.id);
    if (cached) return res.json(cached);

    const data = await fetchData(req.params.id);
    cache.set(req.params.id, data);
    res.json(data);
  });

### Errores No Capturados
- No tener handler para unhandledRejection
- No tener handler para uncaughtException
- Promesas sin catch que pueden crashear el proceso

✅ Siempre incluir en el entry point:
  process.on('unhandledRejection', (reason, promise) => {
    logger.error('Unhandled Rejection:', reason);
    // Decidir si hacer graceful shutdown
  });

  process.on('uncaughtException', (error) => {
    logger.error('Uncaught Exception:', error);
    // Hacer graceful shutdown
    process.exit(1);
  });

### Seguridad de Dependencias
- Usar eval() o new Function() con datos dinámicos
- Usar child_process.exec() con strings concatenados del usuario
- Deserializar datos no confiables sin validación: JSON.parse de input sin try/catch
- Servir archivos estáticos sin validar el path (path traversal)

❌ Mal (path traversal):
  app.get('/files/:name', (req, res) => {
    res.sendFile('/uploads/' + req.params.name);
  });

✅ Bien:
  const path = require('path');
  app.get('/files/:name', (req, res) => {
    const safePath = path.join(__dirname, 'uploads', path.basename(req.params.name));
    res.sendFile(safePath);
  });

---

## 🟡 WARNINGS

### Express / Framework HTTP
- Endpoints sin validación de input: body, params, query
- Endpoints sin manejo de errores (sin try/catch o middleware de errores)
- No usar helmet o headers de seguridad equivalentes
- No usar compression para respuestas grandes
- Rutas sin autenticación que deberían tenerla
- No limitar el tamaño del body en requests

❌ Mal:
  app.post('/users', async (req, res) => {
    const user = await User.create(req.body);
    res.json(user);
  });

✅ Bien:
  app.post('/users',
    authenticate,
    validateBody(createUserSchema),
    async (req, res, next) => {
      try {
        const user = await User.create(req.body);
        res.status(201).json(user);
      } catch (error) {
        next(error);
      }
    }
  );

### Base de Datos
- Conexiones que no se cierran o no usan connection pooling
- Queries sin timeout configurado
- No usar transacciones cuando se hacen múltiples writes relacionados
- Queries dentro de loops: N+1 problem
- No indexar campos que se usan frecuentemente en WHERE o JOIN

❌ Mal (N+1 problem):
  app.get('/users-with-posts', async (req, res) => {
    const users = await User.findAll();
    for (const user of users) {
      user.posts = await Post.findAll({ where: { userId: user.id } });
    }
    res.json(users);
  });

✅ Bien:
  app.get('/users-with-posts', async (req, res) => {
    const users = await User.findAll({
      include: [{ model: Post }]
    });
    res.json(users);
  });

### Environment y Configuración
- Valores de configuración hardcodeados en lugar de usar variables de entorno
- No validar que las variables de entorno requeridas existan al iniciar
- Usar valores por defecto inseguros para variables de entorno
- Mezclar configuración de diferentes environments en el mismo archivo

❌ Mal:
  const db = new Database({
    host: 'localhost',
    port: 5432,
    password: 'mypassword123'
  });

✅ Bien:
  const requiredEnvVars = ['DB_HOST', 'DB_PORT', 'DB_PASSWORD'];
  for (const envVar of requiredEnvVars) {
    if (!process.env[envVar]) {
      throw new Error(`Missing required environment variable: ${envVar}`);
    }
  }

  const db = new Database({
    host: process.env.DB_HOST,
    port: parseInt(process.env.DB_PORT, 10),
    password: process.env.DB_PASSWORD
  });

### Logging
- Usar console.log en lugar de un logger estructurado (winston, pino, bunyan)
- No incluir contexto útil en los logs: request ID, user ID, timestamp
- Logear datos sensibles: passwords, tokens, datos personales
- No tener diferentes niveles de log: error, warn, info, debug

### Error Handling en Middleware
- No tener un middleware global de manejo de errores
- Enviar stack traces al cliente en producción
- No diferenciar entre errores operacionales y errores de programación

✅ Middleware de errores recomendado:
  app.use((err, req, res, next) => {
    logger.error({
      message: err.message,
      stack: err.stack,
      requestId: req.id,
      path: req.path,
      method: req.method
    });

    if (err.isOperational) {
      return res.status(err.statusCode).json({
        error: err.message
      });
    }

    res.status(500).json({
      error: process.env.NODE_ENV === 'production'
        ? 'Internal server error'
        : err.message
    });
  });

---

## 🔵 SUGGESTIONS

### Estructura de Proyecto
- Separar rutas, controladores, servicios y modelos en carpetas distintas
- Usar un archivo de rutas por recurso o dominio
- Centralizar la configuración en un solo módulo
- Usar inyección de dependencias o al menos factories para testabilidad

### Validación
- Usar librerías de validación como Joi, Zod, Yup o class-validator
- Validar en la capa de entrada (middleware) no en el servicio
- Definir schemas reutilizables para request y response

### Graceful Shutdown

✅ Implementar siempre:
  const server = app.listen(port);

  async function gracefulShutdown(signal) {
    logger.info(`Received ${signal}. Starting graceful shutdown...`);

    server.close(async () => {
      logger.info('HTTP server closed');

      try {
        await database.close();
        logger.info('Database connections closed');

        await cache.quit();
        logger.info('Cache connections closed');

        process.exit(0);
      } catch (error) {
        logger.error('Error during shutdown:', error);
        process.exit(1);
      }
    });

    // Forzar cierre si tarda más de 30 segundos
    setTimeout(() => {
      logger.error('Forced shutdown after timeout');
      process.exit(1);
    }, 30000);
  }

  process.on('SIGTERM', () => gracefulShutdown('SIGTERM'));
  process.on('SIGINT', () => gracefulShutdown('SIGINT'));

### Streaming para Datos Grandes
- Usar streams en lugar de cargar todo en memoria para archivos grandes
- Usar cursor o paginación para queries que retornan muchos registros
- Pipe de streams para transformaciones de datos

❌ Mal:
  app.get('/export', async (req, res) => {
    const allRecords = await Record.findAll(); // Puede ser millones
    const csv = convertToCSV(allRecords); // Todo en memoria
    res.send(csv);
  });

✅ Bien:
  app.get('/export', async (req, res) => {
    res.setHeader('Content-Type', 'text/csv');
    res.setHeader('Content-Disposition', 'attachment; filename=export.csv');

    const cursor = Record.findAllCursor();
    const transform = new CSVTransformStream();

    cursor.pipe(transform).pipe(res);
  });

### Package.json
- Fijar versiones exactas o usar lock files (package-lock.json o yarn.lock)
- Separar dependencies de devDependencies correctamente
- Definir scripts de start, build, test, lint
- Definir engines con la versión mínima de Node.js requerida
- No incluir dependencias innecesarias que aumenten el tamaño del bundle

### Testing
- Usar supertest para testing de endpoints HTTP
- Mockear dependencias externas: base de datos, APIs externas, file system
- Testear middleware de forma aislada
- Testear error handlers con diferentes tipos de error
- Usar fixtures o factories para datos de prueba en lugar de hardcodearlos

---

## 💡 NITS

### Estilo Node.js
- Preferir import/export (ESM) sobre require/module.exports (CJS) en proyectos nuevos
- Usar path.join() o path.resolve() en lugar de concatenar paths con /
- Usar util.promisify() para convertir funciones callback a promesas
- Preferir fs.promises sobre las versiones callback de fs
- Mantener consistencia en el manejo de errores: siempre async/await o siempre callbacks, no mezclar

### Naming de Archivos
- Usar kebab-case para nombres de archivos: user-controller.js, not userController.js
- Usar .routes.js, .controller.js, .service.js, .model.js como sufijos descriptivos
- Usar index.js solo como barrel file para re-exportar, no para lógica de negocio

### references/php.md

# Reglas PHP

Aplica a archivos con extensión: .php

---

## 🔴 BLOCKERS

### Inyección SQL
- NUNCA concatenar variables en queries SQL
- NUNCA usar variables de $_GET, $_POST, $_REQUEST directamente en queries
- NUNCA confiar en magic_quotes o addslashes como protección

❌ Mal:
  $query = "SELECT * FROM users WHERE id = " . $_GET['id'];
  $query = "SELECT * FROM users WHERE name = '$name'";
  $result = mysqli_query($conn, "DELETE FROM posts WHERE id = {$_POST['id']}");

✅ Bien (PDO):
  $stmt = $pdo->prepare('SELECT * FROM users WHERE id = :id');
  $stmt->execute(['id' => $id]);
  $user = $stmt->fetch(PDO::FETCH_ASSOC);

✅ Bien (MySQLi):
  $stmt = $mysqli->prepare('SELECT * FROM users WHERE id = ?');
  $stmt->bind_param('i', $id);
  $stmt->execute();
  $result = $stmt->get_result();

### XSS (Cross-Site Scripting)
- NUNCA hacer echo de variables sin escapar
- NUNCA confiar en el input del usuario para output HTML

❌ Mal:
  echo $_GET['name'];
  echo $user['bio'];
  <?= $comment->body ?>

✅ Bien:
  echo htmlspecialchars($_GET['name'], ENT_QUOTES, 'UTF-8');
  echo htmlspecialchars($user['bio'], ENT_QUOTES, 'UTF-8');
  <?= htmlspecialchars($comment->body, ENT_QUOTES, 'UTF-8') ?>

✅ Mejor (crear helper):
  function e($string) {
    return htmlspecialchars($string, ENT_QUOTES, 'UTF-8');
  }
  echo e($user['bio']);

### Inyección de Comandos
- NUNCA pasar input del usuario a funciones de ejecución de comandos sin sanitizar

❌ Mal:
  exec("ls " . $_GET['dir']);
  system("ping " . $host);
  shell_exec("cat " . $filename);
  passthru("convert " . $uploadedFile);

✅ Bien:
  exec("ls " . escapeshellarg($dir));
  system("ping " . escapeshellarg($host));
  // Mejor aún: usar funciones nativas de PHP en lugar de comandos del sistema
  $files = scandir($dir); // En lugar de exec("ls ...")

### Inclusión de Archivos
- NUNCA usar variables del usuario en include/require sin validar

❌ Mal:
  include($_GET['page'] . '.php');
  require($module . '.php');

✅ Bien:
  $allowedPages = ['home', 'about', 'contact'];
  $page = in_array($_GET['page'], $allowedPages) ? $_GET['page'] : 'home';
  include($page . '.php');

### Upload de Archivos Inseguro
- NUNCA confiar en el nombre o tipo MIME enviado por el cliente
- NUNCA guardar archivos subidos en directorios accesibles sin validación

❌ Mal:
  $target = "uploads/" . $_FILES['file']['name'];
  move_uploaded_file($_FILES['file']['tmp_name'], $target);

✅ Bien:
  $allowedTypes = ['image/jpeg', 'image/png', 'image/gif'];
  $finfo = new finfo(FILEINFO_MIME_TYPE);
  $mimeType = $finfo->file($_FILES['file']['tmp_name']);

  if (!in_array($mimeType, $allowedTypes)) {
    throw new Exception('Tipo de archivo no permitido');
  }

  $extension = array_search($mimeType, [
    'jpg' => 'image/jpeg',
    'png' => 'image/png',
    'gif' => 'image/gif',
  ]);

  $newName = bin2hex(random_bytes(16)) . '.' . $extension;
  $target = '/var/uploads/' . $newName; // Fuera del document root
  move_uploaded_file($_FILES['file']['tmp_name'], $target);

### Deserialización Insegura
- NUNCA usar unserialize() con datos del usuario

❌ Mal:
  $data = unserialize($_COOKIE['user_data']);
  $obj = unserialize(file_get_contents('php://input'));

✅ Bien:
  $data = json_decode($_COOKIE['user_data'], true);
  // Si necesitas unserialize, usa allowed_classes
  $data = unserialize($input, ['allowed_classes' => false]);

---

## 🟡 WARNINGS

### Funciones Obsoletas y Peligrosas
- mysql_* funciones: usar PDO o MySQLi en su lugar
- ereg, eregi: usar preg_match en su lugar
- create_function(): usar closures anónimas
- extract() con datos del usuario: sobreescribe variables del scope
- eval(): casi nunca es necesario, buscar alternativa

### Manejo de Errores
- No usar try/catch en operaciones que pueden fallar
- catch vacíos que silencian errores
- No configurar error reporting adecuadamente para producción
- Mostrar errores detallados al usuario en producción

❌ Mal:
  try {
    $result = riskyOperation();
  } catch (Exception $e) {
    // silencio
  }

  // En producción:
  ini_set('display_errors', 1);
  error_reporting(E_ALL);

✅ Bien:
  try {
    $result = riskyOperation();
  } catch (SpecificException $e) {
    $logger->error('Operation failed', [
      'error' => $e->getMessage(),
      'context' => $relevantData
    ]);
    throw new UserFriendlyException('La operación no pudo completarse');
  }

  // En producción:
  ini_set('display_errors', 0);
  ini_set('log_errors', 1);
  error_reporting(E_ALL);

### Tipado
- Funciones sin type hints en parámetros
- Funciones sin return type declaration
- No usar strict_types en archivos nuevos
- Usar mixed cuando se puede ser más específico

❌ Mal:
  function getUser($id) {
    // ...
  }

✅ Bien:
  declare(strict_types=1);

  function getUser(int $id): ?User {
    // ...
  }

### Passwords
- NUNCA usar md5() o sha1() para hashear passwords
- NUNCA almacenar passwords en texto plano
- NUNCA crear tu propio sistema de hashing

❌ Mal:
  $hash = md5($password);
  $hash = sha1($password . $salt);

✅ Bien:
  // Hashear:
  $hash = password_hash($password, PASSWORD_DEFAULT);

  // Verificar:
  if (password_verify($inputPassword, $storedHash)) {
    // Password correcto
  }

### Sesiones
- session_start() sin configurar opciones de seguridad
- No regenerar session ID después del login
- No destruir sesión correctamente en logout
- Session fixation: no validar que la sesión pertenece al usuario

✅ Configuración segura de sesiones:
  ini_set('session.cookie_httponly', 1);
  ini_set('session.cookie_secure', 1);
  ini_set('session.use_strict_mode', 1);
  ini_set('session.cookie_samesite', 'Lax');
  session_start();

  // Después del login exitoso:
  session_regenerate_id(true);

  // En logout:
  session_unset();
  session_destroy();
  setcookie(session_name(), '', time() - 3600, '/');

### CSRF
- Formularios POST sin token CSRF
- No validar token CSRF en el servidor
- Token CSRF predecible o reutilizable

✅ Implementación básica:
  // Generar token:
  if (empty($_SESSION['csrf_token'])) {
    $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
  }

  // En el formulario:
  <input type="hidden" name="csrf_token" value="<?= e($_SESSION['csrf_token']) ?>">

  // Validar en el servidor:
  if (!hash_equals($_SESSION['csrf_token'], $_POST['csrf_token'] ?? '')) {
    http_response_code(403);
    die('Invalid CSRF token');
  }

---

## 🔵 SUGGESTIONS

### PSR Standards
- Seguir PSR-1: Basic Coding Standard
- Seguir PSR-4: Autoloading Standard (namespaces que coincidan con la estructura de directorios)
- Seguir PSR-12: Extended Coding Style Guide
- Usar PSR-3: Logger Interface (compatible con Monolog, etc.)
- Usar PSR-7: HTTP Message Interface cuando sea apropiado

### Arquitectura
- Separar lógica de negocio de la capa de presentación
- No poner lógica SQL directamente en controladores
- Usar Repository pattern para acceso a datos
- Usar Service layer para lógica de negocio compleja
- Usar Dependency Injection en lugar de instanciar dependencias dentro de clases

❌ Mal:
  class UserController {
    public function getUser(int $id): Response {
      $pdo = new PDO('mysql:host=localhost;dbname=app', 'root', 'pass');
      $stmt = $pdo->prepare('SELECT * FROM users WHERE id = :id');
      $stmt->execute(['id' => $id]);
      $user = $stmt->fetch();
      return new Response(json_encode($user));
    }
  }

✅ Bien:
  class UserController {
    public function __construct(
      private readonly UserService $userService
    ) {}

    public function getUser(int $id): Response {
      $user = $this->userService->findById($id);
      if (!$user) {
        return new Response('Not found', 404);
      }
      return new Response(json_encode($user));
    }
  }

### Composer y Dependencias
- Usar Composer para autoloading y gestión de dependencias
- Fijar versiones en composer.json o usar composer.lock
- No commitear la carpeta vendor (usar .gitignore)
- Separar require de require-dev correctamente
- Mantener dependencias actualizadas y sin vulnerabilidades conocidas

### Null Safety
- Usar null coalescing operator ?? en lugar de isset ternarios
- Usar nullsafe operator ?-> (PHP 8+) para cadenas de llamadas
- Tipar nullable explícitamente con ? cuando una función puede retornar null

❌ Antes:
  $city = isset($user) && isset($user->address) ? $user->address->city : 'Unknown';

✅ Después (PHP 8+):
  $city = $user?->address?->city ?? 'Unknown';

### Enums (PHP 8.1+)
- Usar enums en lugar de constantes sueltas para valores finitos
- Preferir backed enums cuando se necesita persistir el valor

❌ Antes:
  const STATUS_ACTIVE = 'active';
  const STATUS_INACTIVE = 'inactive';
  const STATUS_BANNED = 'banned';

✅ Después:
  enum UserStatus: string {
    case Active = 'active';
    case Inactive = 'inactive';
    case Banned = 'banned';
  }

### Match Expression (PHP 8+)
- Preferir match sobre switch cuando se retorna un valor
- match es estricto en comparación (===) y no necesita break

❌ Antes:
  switch ($status) {
    case 'active':
      $label = 'Activo';
      break;
    case 'inactive':
      $label = 'Inactivo';
      break;
    default:
      $label = 'Desconocido';
  }

✅ Después:
  $label = match($status) {
    'active' => 'Activo',
    'inactive' => 'Inactivo',
    default => 'Desconocido',
  };

---

## 💡 NITS

### Estilo
- Usar camelCase para métodos y variables
- Usar PascalCase para clases, interfaces, traits, enums
- Usar UPPER_SNAKE_CASE para constantes
- Abrir llaves en la misma línea para estructuras de control
- Abrir llaves en línea nueva para clases y métodos (PSR-12)
- Un namespace por archivo
- Un use import por línea, ordenados alfabéticamente
- Línea en blanco después de la declaración de namespace
- Línea en blanco después del bloque de use imports

### PHP Moderno
- Preferir constructor property promotion (PHP 8+)
- Preferir named arguments para funciones con muchos parámetros opcionales
- Usar readonly properties cuando el valor no debe cambiar después de la inicialización
- Usar union types en lugar de docblocks para tipado
- Usar str_contains(), str_starts_with(), str_ends_with() (PHP 8+) en lugar de strpos hacks

❌ Antes:
  if (strpos($haystack, $needle) !== false) {}

✅ Después:
  if (str_contains($haystack, $needle)) {}

### references/python.md

# Reglas Python

Aplica a archivos con extensión: .py

---

## 🔴 BLOCKERS

### Inyección SQL
- NUNCA concatenar o interpolar variables en queries SQL
- NUNCA usar f-strings o .format() para construir queries

❌ Mal:
  cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
  cursor.execute("SELECT * FROM users WHERE name = '%s'" % name)
  cursor.execute("SELECT * FROM users WHERE email = '" + email + "'")

✅ Bien:
  cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
  cursor.execute("SELECT * FROM users WHERE id = :id", {"id": user_id})

  # Con SQLAlchemy:
  session.query(User).filter(User.id == user_id).first()

### Inyección de Comandos
- NUNCA usar os.system() con input del usuario
- NUNCA usar shell=True en subprocess con input del usuario

❌ Mal:
  os.system(f"ping {host}")
  subprocess.run(f"ls {directory}", shell=True)
  subprocess.call("cat " + filename, shell=True)

✅ Bien:
  subprocess.run(["ping", "-c", "4", host], shell=False)
  subprocess.run(["ls", directory], shell=False)
  # Mejor aún: usar funciones nativas de Python
  files = os.listdir(directory)

### Deserialización Insegura
- NUNCA usar pickle.loads() con datos no confiables
- NUNCA usar yaml.load() sin Loader seguro
- NUNCA usar eval() o exec() con input del usuario

❌ Mal:
  data = pickle.loads(request.data)
  config = yaml.load(file_content)
  result = eval(user_input)
  exec(user_code)

✅ Bien:
  data = json.loads(request.data)
  config = yaml.safe_load(file_content)
  # Para eval: usar ast.literal_eval solo para literales simples
  result = ast.literal_eval(user_input)  # Solo acepta literales, no código

### Manejo de Archivos Inseguro
- Path traversal: no validar rutas de archivos del usuario
- No cerrar archivos abiertos (no usar context managers)

❌ Mal:
  filepath = "/uploads/" + request.args.get("file")
  f = open(filepath, "r")
  content = f.read()

✅ Bien:
  from pathlib import Path

  base_dir = Path("/uploads").resolve()
  requested = (base_dir / request.args.get("file")).resolve()

  if not str(requested).startswith(str(base_dir)):
      raise ValueError("Path traversal detected")

  with open(requested, "r") as f:
      content = f.read()

### Secrets Hardcodeados
- Contraseñas, API keys, tokens en el código fuente
- Strings de conexión a base de datos con credenciales embebidas

❌ Mal:
  DB_PASSWORD = "super_secret_123"
  API_KEY = "sk-abc123def456ghi789"
  conn = psycopg2.connect("postgresql://admin:password@localhost/mydb")

✅ Bien:
  import os
  from dotenv import load_dotenv

  load_dotenv()

  DB_PASSWORD = os.environ["DB_PASSWORD"]
  API_KEY = os.environ["API_KEY"]
  conn = psycopg2.connect(os.environ["DATABASE_URL"])

---

## 🟡 WARNINGS

### Excepciones
- NUNCA usar bare except o except Exception sin re-raise
- NUNCA silenciar excepciones con pass
- Capturar excepciones demasiado amplias cuando se conoce el error específico

❌ Mal:
  try:
      do_something()
  except:
      pass

  try:
      value = int(user_input)
  except Exception:
      value = 0

✅ Bien:
  try:
      do_something()
  except SpecificError as e:
      logger.error("Operation failed: %s", e)
      raise

  try:
      value = int(user_input)
  except (ValueError, TypeError) as e:
      logger.warning("Invalid input: %s", e)
      value = 0

### Mutable Default Arguments
- NUNCA usar objetos mutables como argumentos por defecto

❌ Mal:
  def add_item(item, items=[]):
      items.append(item)
      return items
  # Cada llamada comparte la misma lista!

  def create_config(options={}):
      options["timestamp"] = time.time()
      return options

✅ Bien:
  def add_item(item, items=None):
      if items is None:
          items = []
      items.append(item)
      return items

  def create_config(options=None):
      if options is None:
          options = {}
      options["timestamp"] = time.time()
      return options

### Type Hints
- Funciones públicas sin type hints en parámetros y return
- Usar Any cuando se puede ser más específico
- No usar Optional[X] o X | None para valores que pueden ser None

❌ Mal:
  def get_user(id):
      ...

  def process_data(data):
      ...

✅ Bien:
  def get_user(user_id: int) -> User | None:
      ...

  def process_data(data: list[dict[str, Any]]) -> ProcessResult:
      ...

### Context Managers
- No usar with para archivos, conexiones, locks, transacciones
- Recursos que se abren pero pueden no cerrarse si hay excepción

❌ Mal:
  f = open("data.txt", "r")
  content = f.read()
  f.close()  # No se ejecuta si hay excepción antes

  conn = psycopg2.connect(dsn)
  cursor = conn.cursor()
  cursor.execute(query)
  conn.close()

✅ Bien:
  with open("data.txt", "r") as f:
      content = f.read()

  with psycopg2.connect(dsn) as conn:
      with conn.cursor() as cursor:
          cursor.execute(query)

### Global State
- Uso excesivo de variables globales
- Modificar estado global desde funciones sin que sea obvio
- Usar global keyword dentro de funciones

❌ Mal:
  counter = 0

  def increment():
      global counter
      counter += 1

✅ Bien:
  class Counter:
      def __init__(self):
          self._count = 0

      def increment(self) -> int:
          self._count += 1
          return self._count

### Logging
- Usar print() en lugar de logging en código de producción
- No configurar niveles de log adecuados
- Logear datos sensibles
- Usar string formatting en lugar de lazy formatting en logging

❌ Mal:
  print(f"User {user_id} logged in")
  logger.info(f"Processing request for {user_id}")  # f-string se evalúa siempre

✅ Bien:
  logger.info("User %s logged in", user_id)  # Lazy: solo se formatea si el nivel está activo
  logger.error("Failed to process request", extra={"user_id": user_id})

---

## 🔵 SUGGESTIONS

### Pythonic Code
- Usar list/dict/set comprehensions en lugar de loops para transformaciones simples
- Usar enumerate() en lugar de range(len()) para iterar con índice
- Usar zip() para iterar múltiples listas en paralelo
- Usar any() y all() para verificaciones en colecciones
- Usar unpacking en lugar de acceso por índice

❌ Antes:
  result = []
  for item in items:
      if item.active:
          result.append(item.name)

  for i in range(len(users)):
      print(users[i])

  found = False
  for item in items:
      if item.valid:
          found = True
          break

✅ Después:
  result = [item.name for item in items if item.active]

  for i, user in enumerate(users):
      print(user)

  found = any(item.valid for item in items)

### Pathlib sobre os.path
- Preferir pathlib.Path sobre os.path para manipulación de rutas

❌ Antes:
  import os
  filepath = os.path.join(base_dir, "data", filename)
  if os.path.exists(filepath):
      with open(filepath) as f:
          content = f.read()
  name, ext = os.path.splitext(filename)

✅ Después:
  from pathlib import Path
  filepath = Path(base_dir) / "data" / filename
  if filepath.exists():
      content = filepath.read_text()
  name = filepath.stem
  ext = filepath.suffix

### Dataclasses y Pydantic
- Usar dataclasses o Pydantic models en lugar de dicts para datos estructurados
- Usar frozen=True para objetos inmutables

❌ Antes:
  user = {
      "name": "John",
      "email": "john@example.com",
      "age": 30
  }
  # No hay validación, no hay autocompletado, fácil de escribir mal una key

✅ Después (dataclass):
  from dataclasses import dataclass

  @dataclass(frozen=True)
  class User:
      name: str
      email: str
      age: int

  user = User(name="John", email="john@example.com", age=30)

✅ Después (Pydantic para validación):
  from pydantic import BaseModel, EmailStr

  class User(BaseModel):
      name: str
      email: EmailStr
      age: int = Field(ge=0, le=150)

  user = User(name="John", email="john@example.com", age=30)

### Async (FastAPI, asyncio)
- Usar async/await para operaciones I/O bound
- No mezclar código sync y async sin usar run_in_executor
- Usar asyncio.gather() para operaciones concurrentes

❌ Mal (bloquea el event loop):
  @app.get("/users/{user_id}")
  async def get_user(user_id: int):
      user = requests.get(f"http://api/users/{user_id}")  # Bloquea!
      return user.json()

✅ Bien:
  @app.get("/users/{user_id}")
  async def get_user(user_id: int):
      async with httpx.AsyncClient() as client:
          response = await client.get(f"http://api/users/{user_id}")
      return response.json()

### Testing
- Usar pytest como framework de testing
- Usar fixtures para setup y teardown
- Usar parametrize para testear múltiples inputs
- Mockear dependencias externas con unittest.mock o pytest-mock
- Organizar tests siguiendo la estructura del proyecto

✅ Ejemplo de buen test:
  import pytest
  from unittest.mock import AsyncMock

  @pytest.fixture
  def user_service(mock_db):
      return UserService(db=mock_db)

  @pytest.mark.parametrize("user_id,expected", [
      (1, "John"),
      (2, "Jane"),
      (999, None),
  ])
  async def test_get_user(user_service, user_id, expected):
      result = await user_service.get_user(user_id)
      if expected is None:
          assert result is None
      else:
          assert result.name == expected

---

## 💡 NITS

### Estilo (PEP 8)
- Usar snake_case para funciones, métodos y variables
- Usar PascalCase para clases
- Usar UPPER_SNAKE_CASE para constantes a nivel de módulo
- Máximo 79 caracteres por línea (o 99-120 si el equipo lo acuerda)
- Dos líneas en blanco antes de funciones y clases a nivel de módulo
- Una línea en blanco antes de métodos dentro de una clase
- Imports ordenados: stdlib, third-party, local (usar isort)
- No usar backslash para continuación de línea cuando se pueden usar paréntesis

### Docstrings
- Funciones públicas deben tener docstring
- Usar formato consistente: Google style, NumPy style o reStructuredText
- Documentar parámetros, return y excepciones que se pueden lanzar

✅ Ejemplo (Google style):
  def calculate_discount(price: float, percentage: float) -> float:
      """Calcula el precio con descuento aplicado.

      Args:
          price: Precio original del producto.
          percentage: Porcentaje de descuento (0-100).

      Returns:
          Precio final después de aplicar el descuento.

      Raises:
          ValueError: Si el porcentaje no está entre 0 y 100.
      """
      if not 0 <= percentage <= 100:
          raise ValueError(f"Percentage must be between 0 and 100, got {percentage}")
      return price * (1 - percentage / 100)

### F-strings
- Preferir f-strings sobre .format() y % para string formatting (excepto en logging)
- Mantener f-strings simples: si la expresión es compleja, extraer a variable

❌ Mal:
  message = "Hello %s, you have %d messages" % (name, count)
  message = "Hello {}, you have {} messages".format(name, count)

✅ Bien:
  message = f"Hello {name}, you have {count} messages"

### Walrus Operator (Python 3.8+)
- Usar := cuando simplifica el código evitando duplicar una expresión

❌ Antes:
  match = pattern.search(text)
  if match:
      process(match)

✅ Después:
  if match := pattern.search(text):
      process(match)

### references/security.md

# Reglas de Seguridad

Estas reglas aplican a TODOS los lenguajes. La seguridad nunca es opcional.

---

## 🔴 BLOCKERS — SIEMPRE RECHAZAR

### Secrets Expuestos

Detectar cualquiera de estos patrones:

- Variables con nombres como password, secret, api_key, token, auth con valores hardcodeados
- Strings que parecen JWT: eyJ seguido de caracteres base64
- Strings que parecen API keys: longitud mayor a 20 caracteres alfanuméricos mezclados
- URLs con credenciales embebidas: protocol://user:password@host
- Archivos .env, .pem, .key commiteados al repositorio
- Comentarios con credenciales de ejemplo que parecen reales

### Inyección SQL

❌ NUNCA concatenar input del usuario en queries:

  JavaScript: const query = `SELECT * FROM users WHERE id = ${req.params.id}`;
  JavaScript: const query = "SELECT * FROM users WHERE name = '" + userName + "'";
  PHP: $query = "SELECT * FROM users WHERE id = " . $_GET['id'];

✅ SIEMPRE usar queries parametrizadas:

  JavaScript: const query = 'SELECT * FROM users WHERE id = $1';
              const result = await db.query(query, [req.params.id]);
  PHP: $stmt = $pdo->prepare('SELECT * FROM users WHERE id = :id');
       $stmt->execute(['id' => $id]);

### Inyección de Comandos

❌ NUNCA ejecutar comandos con input del usuario sin sanitizar:

  JavaScript: exec(`rm -rf ${userInput}`);
  JavaScript: child_process.exec('ls ' + directory);
  PHP: shell_exec("cat " . $filename);

✅ SIEMPRE usar funciones seguras con argumentos separados:

  JavaScript: execFile('ls', [directory]);
  PHP: escapeshellarg($filename);

### XSS (Cross-Site Scripting)

❌ NUNCA insertar input del usuario como HTML sin sanitizar:

  JavaScript: element.innerHTML = userInput;
  JavaScript: document.write(userInput);
  React: dangerouslySetInnerHTML={{__html: userComment}}
  PHP: echo $_GET['name'];

✅ SIEMPRE sanitizar:

  JavaScript: element.textContent = userInput;
  React: import DOMPurify from 'dompurify';
         dangerouslySetInnerHTML={{__html: DOMPurify.sanitize(userComment)}}
  PHP: echo htmlspecialchars($name, ENT_QUOTES, 'UTF-8');

### Autenticación y Autorización
- Endpoints de API sin middleware de autenticación
- Verificación de roles o permisos solo en el frontend
- Tokens sin fecha de expiración
- Comparación de passwords en texto plano sin hashing
- Uso de algoritmos de hash débiles para passwords: MD5, SHA1
- Sesiones que no se invalidan al hacer logout

---

## 🟡 WARNINGS

### CORS
- Access-Control-Allow-Origin con valor * en producción
- Métodos HTTP permitidos demasiado amplios sin necesidad
- Headers permitidos excesivamente permisivos

### Dependencias
- Dependencias con vulnerabilidades conocidas (CVE)
- Versiones no fijadas que podrían cambiar sin control
- Dependencias abandonadas o sin mantenimiento activo

### Logging Inseguro
- Logging de datos sensibles: passwords, tokens, tarjetas de crédito
- Logging de datos personales sin necesidad: emails, teléfonos, direcciones
- Stack traces completos expuestos al usuario final en producción
- Logging de request bodies completos que pueden contener datos sensibles

### Headers de Seguridad Faltantes
- Content-Security-Policy
- X-Content-Type-Options: nosniff
- Strict-Transport-Security
- X-Frame-Options

### Rate Limiting
- Endpoints públicos sin rate limiting
- Endpoints de autenticación sin protección contra fuerza bruta
- Endpoints de upload sin límite de tamaño de archivo

---

## 🔵 SUGGESTIONS

### Mejoras de Seguridad
- Implementar CSRF tokens en formularios
- Usar HttpOnly y Secure flags en cookies
- Implementar Content Security Policy estricta
- Validar y sanitizar todos los inputs en el backend independientemente del frontend
- Usar prepared statements en absolutamente todas las queries
- Implementar logging de auditoría para acciones sensibles
- Rotar secrets y tokens periódicamente

### references/team-conventions.md

# Convenciones de Equipo

Aplica a todos los archivos. Estas reglas son personalizables por cada equipo
y deben adaptarse al proyecto específico.

---

## Instrucciones de Personalización

Este archivo es una PLANTILLA. Cada equipo debe:
1. Copiar este archivo
2. Ajustar las convenciones a su stack y acuerdos
3. Eliminar secciones que no apliquen
4. Agregar convenciones específicas del proyecto

---

## 🔴 BLOCKERS (Definidos por el equipo)

### Branch Protection
- No hacer push directo a main/master
- No hacer merge sin al menos 1 aprobación de code review
- No hacer merge si el CI/CD pipeline está fallando
- No hacer merge si hay conversaciones de review sin resolver

### Versionamiento
- Seguir Semantic Versioning (SemVer): MAJOR.MINOR.PATCH
  - MAJOR: cambios que rompen compatibilidad (breaking changes)
  - MINOR: nueva funcionalidad compatible hacia atrás
  - PATCH: correcciones de bugs compatibles hacia atrás
- Toda API pública deprecada debe marcarse con @deprecated y fecha de remoción
- Breaking changes deben documentarse en CHANGELOG.md

### Migraciones de Base de Datos
- Toda migración debe tener su rollback correspondiente
- No modificar migraciones que ya se ejecutaron en producción
- Crear nueva migración para corregir errores en migraciones previas
- Migraciones deben ser idempotentes cuando sea posible
- No incluir datos de seed en migraciones de estructura

---

## 🟡 WARNINGS (Definidos por el equipo)

### Estilo de Código

#### Naming Conventions por Lenguaje
Adaptar según el stack del proyecto:

  | Elemento          | JavaScript/TS   | Python         | PHP            |
  |-------------------|-----------------|----------------|----------------|
  | Variables         | camelCase       | snake_case     | camelCase      |
  | Funciones         | camelCase       | snake_case     | camelCase      |
  | Clases            | PascalCase      | PascalCase     | PascalCase     |
  | Constantes        | UPPER_SNAKE     | UPPER_SNAKE    | UPPER_SNAKE    |
  | Archivos          | kebab-case      | snake_case     | PascalCase     |
  | Componentes (UI)  | PascalCase      | N/A            | N/A            |
  | CSS classes       | kebab-case o BEM| kebab-case     | kebab-case     |

#### Idioma del Código
Definir y mantener consistencia:

  - Código (variables, funciones, clases): [Inglés / Español] → ELEGIR UNO
  - Comentarios: [Inglés / Español] → ELEGIR UNO
  - Commits: [Inglés / Español] → ELEGIR UNO
  - Documentación: [Inglés / Español] → ELEGIR UNO
  - UI/UX (textos al usuario): Según mercado objetivo

  Recomendación: Código siempre en inglés. Comentarios y commits en el idioma
  que todo el equipo domine. Documentación en el idioma del equipo.

### Estructura de Proyecto

#### Patrón de Arquitectura
Definir el patrón que sigue el proyecto y respetarlo:

  Opción A - Por capas (Layer-based):
    src/
    ├── controllers/    # Manejo de HTTP requests/responses
    ├── services/       # Lógica de negocio
    ├── repositories/   # Acceso a datos
    ├── models/         # Definición de entidades
    ├── middlewares/     # Middleware de la aplicación
    ├── utils/          # Funciones utilitarias
    ├── config/         # Configuración
    └── types/          # Tipos e interfaces (TS)

  Opción B - Por features/módulos (Feature-based):
    src/
    ├── users/
    │   ├── users.controller.ts
    │   ├── users.service.ts
    │   ├── users.repository.ts
    │   ├── users.model.ts
    │   ├── users.routes.ts
    │   ├── users.validation.ts
    │   └── users.test.ts
    ├── orders/
    │   ├── orders.controller.ts
    │   └── ...
    └── shared/
        ├── middlewares/
        ├── utils/
        └── types/

  Opción C - Hexagonal / Clean Architecture:
    src/
    ├── domain/           # Entidades y reglas de negocio (sin dependencias externas)
    │   ├── entities/
    │   ├── value-objects/
    │   └── ports/        # Interfaces/contratos
    ├── application/      # Casos de uso / servicios de aplicación
    │   └── use-cases/
    ├── infrastructure/   # Implementaciones concretas
    │   ├── persistence/
    │   ├── http/
    │   └── messaging/
    └── presentation/     # Controllers, resolvers, CLI
        ├── rest/
        └── graphql/

### Convenciones de Commits
Seguir Conventional Commits:

  Formato: <type>(<scope>): <description>

  Tipos permitidos:
    feat:     Nueva funcionalidad
    fix:      Corrección de bug
    docs:     Solo cambios en documentación
    style:    Cambios de formato (no afectan lógica)
    refactor: Cambio de código que no agrega feature ni corrige bug
    perf:     Mejora de performance
    test:     Agregar o corregir tests
    build:    Cambios en build system o dependencias
    ci:       Cambios en configuración de CI/CD
    chore:    Tareas de mantenimiento

  Reglas:
    - Descripción en imperativo: "add feature" no "added feature"
    - Primera línea máximo 72 caracteres
    - Body opcional para explicar el "por qué" (no el "qué")
    - Footer para referencias: "Closes #123", "BREAKING CHANGE: ..."

  Ejemplos:
    feat(auth): add JWT refresh token rotation
    fix(orders): prevent duplicate charge on retry
    refactor(users): extract validation to dedicated service
    docs(api): update authentication endpoints documentation

### Pull Requests
- Título descriptivo siguiendo el formato de commits
- Descripción con:
  - Qué cambia y por qué
  - Cómo probar los cambios
  - Screenshots si hay cambios visuales
  - Referencia al ticket/issue
- PRs pequeños y enfocados: idealmente < 400 líneas de cambio
- No mezclar refactoring con features en el mismo PR
- Resolver todos los comentarios de review antes de merge
- Squash merge para mantener historial limpio (o merge commit si se prefiere)

### Testing
Definir los requisitos mínimos del equipo:

  Cobertura mínima: [70% / 80% / 90%] → ELEGIR
  
  Qué debe tener tests:
    - Lógica de negocio (services): SIEMPRE
    - Endpoints/Controllers: SIEMPRE
    - Funciones utilitarias: SIEMPRE
    - Modelos/Entidades con lógica: SIEMPRE
    - Componentes UI con lógica: SIEMPRE
    - Integraciones con servicios externos: SIEMPRE (con mocks)
  
  Qué puede no tener tests:
    - Archivos de configuración
    - Tipos/Interfaces (TS)
    - Modelos sin lógica (solo definición de campos)
    - Código generado automáticamente

  Convención de nombres para archivos de test:
    Opción A: archivo.test.ts / archivo.spec.ts (junto al archivo)
    Opción B: __tests__/archivo.test.ts (en carpeta separada)
    → ELEGIR UNO y ser consistente

### Manejo de Dependencias
- Fijar versiones exactas en producción o usar lock files
- Revisar changelogs antes de actualizar dependencias mayores
- No agregar dependencias para funcionalidad trivial
- Evaluar tamaño, mantenimiento y seguridad antes de agregar una dependencia
- Documentar por qué se eligió una dependencia no obvia
- Actualizar dependencias regularmente (al menos mensualmente para patches de seguridad)

---

## 🔵 SUGGESTIONS (Definidos por el equipo)

### Code Review Checklist
Al hacer review, verificar:

  Funcionalidad:
    □ ¿El código hace lo que el ticket/issue describe?
    □ ¿Se manejan los edge cases?
    □ ¿Se manejan los errores apropiadamente?

  Calidad:
    □ ¿El código es legible y mantenible?
    □ ¿Los nombres son claros y descriptivos?
    □ ¿Hay duplicación que debería extraerse?
    □ ¿La complejidad es apropiada?

  Seguridad:
    □ ¿Se valida el input del usuario?
    □ ¿No hay secrets hardcodeados?
    □ ¿Se manejan permisos/autorización?

  Testing:
    □ ¿Hay tests para la nueva funcionalidad?
    □ ¿Los tests cubren casos edge?
    □ ¿Los tests existentes siguen pasando?

  Documentación:
    □ ¿Se actualizó la documentación si es necesario?
    □ ¿Los cambios de API están documentados?
    □ ¿Hay comentarios para lógica no obvia?

### Environments
Definir los ambientes del proyecto:

  | Ambiente    | Branch    | Propósito                        | Datos          |
  |-------------|-----------|----------------------------------|----------------|
  | Local       | cualquier | Desarrollo individual            | Seeds/Fixtures |
  | Development | develop   | Integración del equipo           | Datos de prueba|
  | Staging     | release/* | QA y validación pre-producción   | Copia de prod  |
  | Production  | main      | Usuarios finales                 | Datos reales   |

### Feature Flags
- Usar feature flags para funcionalidad que:
  - Se despliega incrementalmente
  - Necesita poder desactivarse rápidamente
  - Está en A/B testing
  - Es una migración gradual

### Monitoreo y Observabilidad
- Toda funcionalidad nueva debe incluir:
  - Logging apropiado (no excesivo)
  - Métricas relevantes (latencia, errores, throughput)
  - Alertas para condiciones anómalas
- Usar structured logging (JSON) en producción
- Incluir correlation IDs para trazar requests entre servicios

---

## 💡 NITS (Definidos por el equipo)

### Herramientas del Equipo
Documentar las herramientas acordadas:

  Formatter:       [Prettier / Black / gofmt / rustfmt]
  Linter:          [ESLint / Pylint+Flake8 / PHPStan / golangci-lint]
  Pre-commit:      [Husky + lint-staged / pre-commit framework]
  CI/CD:           [GitHub Actions / GitLab CI / Jenkins / CircleCI]
  Package Manager: [npm / yarn / pnpm / pip / composer]
  Node Version:    [Especificar versión, usar .nvmrc]
  
  Configuraciones deben estar commiteadas en el repo:
    .prettierrc / .eslintrc / .editorconfig / pyproject.toml / etc.

### Configuración del Editor
Incluir .editorconfig en el proyecto:

  # .editorconfig
  root = true

  [*]
  indent_style = space
  indent_size = 2
  end_of_line = lf
  charset = utf-8
  trim_trailing_whitespace = true
  insert_final_newline = true

  [*.{py,rs}]
  indent_size = 4

  [*.md]
  trim_trailing_whitespace = false

  [Makefile]
  indent_style = tab


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nesquitmx",
  "slug": "pr-code-reviewer",
  "displayName": "PR Code Reviewer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770920827483,
    "commit": "https://github.com/openclaw/skills/commit/f8be88f58349d1a61b507e028719d7bdab537411"
  },
  "history": []
}
```

