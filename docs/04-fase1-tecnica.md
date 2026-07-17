# FASE 1 — Detalle técnico
## Sistema de ventas: WhatsApp + Catálogo + Pago + CRM (con capa de orquestación)
### Metales Infinity · Documento operativo (interno Aimarktech + guía de implementación)

> **Objetivo de la fase:** que Metales Infinity **atienda, cotice, cobre y dé seguimiento sin que Gael tenga que estar en el chat**. Meta medible: bajar de **6 h/día → ≤ 2 h/día** y capturar el **100% de los prospectos** en un sistema (adiós libreta).
>
> **Fuente de verdad del proyecto:** `entregables/Diagnostico-Estrategico-Metales-Infinity-v3.pdf`. Este documento es el detalle técnico de ejecución de la Fase 1 alineado a esa versión.

---

## 0. Prioridad y alcance (importante)

- **Lo crítico primero:** quitarle tiempo a Gael, dar orden y automatizar lo automatizable. Eso es esta Fase 1.
- **Lo fiscal (SAT) va en paralelo y SIN urgencia:** no bloquea el mercado nacional. Solo es prerrequisito si/ cuando se active la venta formal a EE.UU.
- **EE.UU. es fase futura / opcional:** cuando Gael lo decida como prioridad, con el orden **SAT → pasarela formal → logística/marketing USA**. Fuera del alcance de estos primeros 90 días.

---

## 1. Punto de partida (lo que hay hoy)

| Área | Herramienta actual | Problema |
|---|---|---|
| Atención | WhatsApp + Messenger (manual) | ~6 h/día de Gael |
| Pedidos | Libreta | Sin trazabilidad, se pierden prospectos |
| Cobro | Manual, sin anticipo | Riesgo de producir sin garantía |
| Envíos | SkydropX | Único proceso ya automatizado |
| Diseño | Gemini + Dall·E | OK, se conserva y se amplía |
| Catálogo | 5 catálogos (archivos sueltos) | No hay versión digital consultable |

---

## 2. Arquitectura de la solución (con capa de orquestación)

El salto de valor no es tener 6 herramientas sueltas, sino **conectarlas** con una capa de orquestación (n8n / Make) para que el pedido fluya solo.

```
                 ┌──────────────────────────────────┐
   Cliente  ───► │  WhatsApp Business / Messenger     │
                 └───────────────┬────────────────────┘
                                 │ (la mayoría de chats los inicia el cliente
                                 │  → ventana de servicio = mensajería casi gratis)
                     ┌───────────▼───────────┐
                     │  ATENCIÓN + BOT        │  ◄── FASE A: WhatsApp App nativo
                     │  (reglas → luego IA)   │      FASE B: API + bot (reglas/IA)
                     └───────────┬───────────┘
                                 │
                 ┌───────────────▼─────────────────┐
                 │   CAPA 0 · ORQUESTACIÓN (n8n)     │  ◄── conecta todo
                 └───┬───────────┬───────────┬───────┘
                     ▼           ▼           ▼
             ┌────────────┐ ┌──────────┐ ┌──────────────┐
             │  CATÁLOGO  │ │  PAGO +  │ │   CRM         │
             │ (3 niveles)│ │ anticipo │ │ (Notion/Trello)│
             └────────────┘ └──────────┘ └──────┬───────┘
                                                 │
                                          ┌──────▼───────┐
                                          │  SkydropX     │  (envío)
                                          └──────────────┘
                                 │
                     ┌───────────▼───────────┐
                     │  Aviso a Gael solo si  │  ◄── escala a humano
                     │  se requiere decisión  │      (personalizados/objeción)
                     └────────────────────────┘
```

**Principio de diseño:** el sistema resuelve lo repetitivo (catálogo de precio fijo); **Gael solo interviene** en piezas personalizadas o decisiones especiales.

---

## 3. Stack por capas (7 capas)

| # | Capa | Herramienta | Beneficio |
|---|------|-------------|-----------|
| **0** | **Orquestación** | **n8n (autoalojado, gratis) / Make** | Conecta WhatsApp → CRM → pago → SkydropX. Convierte herramientas sueltas en un sistema. |
| 1 | CRM simple | Notion / Trello | Reemplaza la libreta. Cada prospecto, pedido y cotización registrado y buscable. |
| 2 | Catálogo digital | 3 niveles (ver §5) | Piezas + precios consultables y compartibles con un link. |
| 3 | Atención + Bot | WhatsApp Business App → luego API + bot | Absorbe lo repetitivo. Arranca por reglas; IA solo si el presupuesto lo permite. |
| 4 | Cotización + anticipo | Mercado Pago / PayPal (links) | Link de pago con 50% anticipo. Elimina cancelaciones y ordena el flujo de caja. |
| 5 | IA para diseño | Gemini / DALL·E | Mockups rápidos para cerrar personalizados (el archivo de producción aún se vectoriza). |
| 6 | Dashboard | Google Sheets / Looker Studio (gratis) | Pedidos, ingresos, ticket, conversión. Decisiones con datos. |

---

## 4. Atención + Bot: arrancar barato, escalar solo si conviene

### FASE A — WhatsApp Business App nativo (GRATIS, desde el día 1)
Usar las funciones que ya existen sin costo ni API:
- **Catálogo nativo** de WhatsApp Business.
- **Respuestas rápidas** (precios, tiempos, formas de pago).
- **Etiquetas** (prospecto, cotizado, anticipo, en producción, enviado).
- **Mensajes de ausencia / bienvenida.**

Esto solo ya recorta varias horas al día, sin gastar un peso.

### FASE B — WhatsApp Business API + bot (cuando el volumen lo justifique)
- **Dato clave de costo (verificar vigente):** desde el 1-jul-2025 Meta cobra WhatsApp API **por mensaje**, y las **conversaciones de servicio** (las que inicia el cliente y se responden en la ventana de 24 h) son **gratuitas**, más 1,000 conversaciones gratis/mes. Como casi todos los chats de Metales Infinity los inicia el cliente, **la mensajería es prácticamente gratis**. Solo pagarían *plantillas* proactivas (recordatorios/marketing).
- **Bot por reglas/menús primero** (casi gratis). La **IA conversacional** encarece (una plataforma con IA puede costar ~$500–$1,000 MXN/mes o más); solo activarla si el presupuesto de herramientas lo permite.

### Reglas de escalamiento a humano
1. Cliente pide "personalizado" o "hablar con alguien" → notifica a Gael.
2. El bot no entiende tras 2 intentos → notifica a Gael.
3. Monto alto / mayorista / distribuidor → notifica a Gael.

---

## 5. Catálogo digital en 3 niveles (progresivo)

| Nivel | Herramienta | Cuándo |
|---|---|---|
| **1 — Inmediato** | Catálogo nativo de **WhatsApp Business** (gratis) | Semana 1 |
| **2 — Marca** | **Microsite / landing** con precios + botón "pedir por WhatsApp" (Netlify, gratis) | ~Semana 3 |
| **3 — Tienda** | **Shopify / Tiendanube** con carrito | Cuando haya volumen que lo justifique |

En cada ficha: mostrar el **diferenciador** (soldadura de alta calidad, corte preciso, variedad de 6 tipos) y organizar por **nicho** (ganadería/fierros, talabartería, calzado-piel, panadería, restaurante-acero inox).

> Para un negocio de pedido + anticipo, el flujo **catálogo → WhatsApp → link de pago** suele convertir mejor que un carrito frío al inicio. No forzar el e-commerce.

---

## 6. Cotización y pago: automático vs. asistido

- **Automático (precio fijo):** juegos de catálogo (ej. juego de 20 = $3,000). El sistema cotiza y manda link de pago solo.
- **Asistido (personalizados):** el cliente manda su idea, **Gael valida factibilidad** y precio; la IA de diseño ayuda con un mockup para cerrar más rápido. **No se promete 100% automático** en personalizados.
- **Anticipo:** política sugerida **50% para iniciar producción, 50% contra envío**.
- **Pasarela:** Mercado Pago / PayPal por **links de cobro** (sin necesidad de tienda). Se puede arrancar con cuenta personal para el mercado nacional.

> **Nota fiscal:** el cobro formal con facturas (CFDI) depende del alta en el SAT. NO es prerrequisito para arrancar el cobro con anticipo en el mercado nacional; sí lo es para la venta formal a EE.UU. (fase futura).

---

## 7. Mini-CRM (reemplaza la libreta)

**Registra:** cada prospecto (aunque no compre), estado del pedido (cotizado → anticipo → producción → enviado → entregado), contacto, pieza de interés y **fecha estimada de recompra** (pines cada 15 días, sellos cada 30–45).

**Desbloquea:** saber cuántos cotizaron y no compraron (hoy invisible) y la **máquina de recompra**.

**Herramienta:** Notion o Trello (o CRM del propio constructor de WhatsApp). Conectado vía la capa de orquestación.

---

## 8. Plan de implementación (semanas)

| Semana | Entregable | Involucra a Gael |
|---|---|---|
| **1** | WhatsApp Business App nativo + digitalizar catálogos + FAQ real + CRM (Notion) + definir % anticipo | Entrevista 1–2 h |
| **2** | Microsite/catálogo nivel 2 + link de pago (Mercado Pago) + plantillas de marca | Validar contenido |
| **3** | Capa de orquestación (n8n): WhatsApp → CRM → pago → SkydropX + dashboard | Revisión 30 min |
| **4** | Bot por reglas + piloto en vivo (supervisado) + máquina de recompra + capacitación | Capacitación 1 h |

> El chatbot con IA y la tienda con carrito (nivel 3) se evalúan **después**, según volumen y presupuesto. El SAT avanza en paralelo, sin bloquear nada de lo anterior.

---

## 9. KPIs de la fase

| KPI | Antes | Meta post-Fase 1 |
|---|---|---|
| Horas/día de Gael en chat | 6 h | ≤ 2 h |
| % mensajes resueltos sin Gael | 0% | ≥ 60–70% |
| Prospectos registrados | 0 (libreta) | 100% en CRM |
| Pedidos con anticipo | 0% | ≥ 80% |
| Orquestación funcionando | No | Pedido fluye WhatsApp→CRM→pago→envío |

---

## 10. Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| Bot responde mal | Empezar por reglas + piloto supervisado + escalamiento claro |
| Gael no confía y quiere responder todo | Coaching (mentalidad) + mostrar métricas de tiempo ahorrado |
| Costo del chatbot IA sube el presupuesto | Arrancar sin IA (reglas); activar IA solo si cabe |
| Verificación de WhatsApp API tarda | Arrancar con App nativa + Messenger + catálogo mientras tanto |

---

## 11. Lo que necesito de Gael para arrancar
- [ ] Acceso a la página de Facebook/Messenger.
- [ ] Número para WhatsApp Business.
- [ ] Los 5 catálogos (fotos + precios).
- [ ] Capturas de conversaciones frecuentes (para el FAQ real).
- [ ] Definir % de anticipo y formas de pago aceptadas.
- [ ] 3–4 horas de su tiempo repartidas en el mes.

> Con esto, en **~30 días** Metales Infinity tiene su primer sistema de ventas que trabaja por él —con orden, automatización y mejor relación con sus clientes—, sin depender de trámites fiscales ni de la expansión a EE.UU.
