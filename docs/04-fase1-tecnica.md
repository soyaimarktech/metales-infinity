# FASE 1 — Detalle técnico
## Asistente IA + Catálogo digital + Pago automático + Mini-CRM
### Metales Infinity · Documento operativo (interno AImarktech + guía de implementación)

> **Objetivo de la fase:** que Metales Infinity atienda, cotice, cobre y dé seguimiento **sin que Gael tenga que estar en el chat**. Meta medible: recuperar **3–4 horas al día** y capturar el 100% de los prospectos en un sistema (adiós libreta).

---

## 0. Punto de partida (lo que hay hoy)

| Área | Herramienta actual | Problema |
|---|---|---|
| Atención | WhatsApp + Messenger (manual) | 6 h/día de Gael |
| Pedidos | Libreta | Sin trazabilidad, se pierden prospectos |
| Cobro | Manual, sin anticipo | Riesgo de producir sin garantía |
| Envíos | SkydropX | Depende de Gael |
| Diseño | Gemini + Dall·E | OK, se conserva |
| Catálogo | 5 catálogos (archivos sueltos) | No hay versión digital consultable |

---

## 1. Arquitectura de la solución (visión general)

```
                 ┌──────────────────────────────┐
   Cliente  ───► │  WhatsApp Business / Messenger │
                 └───────────────┬────────────────┘
                                 │
                     ┌───────────▼───────────┐
                     │   ASISTENTE IA (bot)   │  ◄── FAQ, precios, tiempos
                     │  responde 24/7, cotiza │      base de conocimiento
                     └───────────┬───────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        ▼                        ▼                         ▼
 ┌─────────────┐       ┌──────────────────┐       ┌────────────────┐
 │  CATÁLOGO   │       │  LINK DE PAGO     │       │   MINI-CRM      │
 │  digital    │       │  (anticipo/total) │       │  (pedidos +     │
 │  con precios│       │                   │       │  seguimiento)   │
 └─────────────┘       └──────────────────┘       └────────────────┘
                                 │
                     ┌───────────▼───────────┐
                     │  Aviso a Gael solo si  │  ◄── escala a humano
                     │  se requiere decisión  │
                     └────────────────────────┘
```

**Principio de diseño:** el bot resuelve lo repetitivo (80% de los mensajes); **Gael solo interviene** en piezas personalizadas o decisiones especiales (20%).

---

## 2. Componente A — Asistente IA (WhatsApp + Messenger)

### Qué hace
- Responde **24/7** preguntas frecuentes: precios de catálogo, tiempos de producción, formas de pago, cobertura de envío.
- **Cotiza automáticamente** los productos de precio fijo (ej. juego de 20 = $3,000).
- Toma datos del pedido y los registra en el CRM.
- **Escala a Gael** cuando: es pieza 100% personalizada, hay una objeción, o el cliente pide hablar con una persona.
- Envía el **catálogo digital** y el **link de pago** cuando corresponde.

### Base de conocimiento que hay que cargar (entrevista a Gael)
- [ ] Lista de productos de precio fijo + precios (los 5 catálogos digitalizados).
- [ ] Reglas de personalizados (qué se puede / qué no, cómo se cotiza).
- [ ] Tiempos de producción por tipo de pieza.
- [ ] Formas de pago y política de **anticipo** (nueva).
- [ ] Zonas de envío, paqueterías y tiempos (SkydropX).
- [ ] Preguntas frecuentes reales (sacar de sus chats actuales de WhatsApp).
- [ ] Tono de marca (cómo habla Metales Infinity: cercano, ranchero, profesional).

### Opciones de herramienta (elegir según presupuesto)
| Enfoque | Herramientas típicas | Cuándo conviene |
|---|---|---|
| **No-code / rápido** | WhatsApp Business API vía plataforma tipo constructor de flujos + capa de IA | Arranque veloz, bajo mantenimiento |
| **IA conversacional** | Modelo LLM (asistente entrenado con su base) + conector de WhatsApp/Messenger | Respuestas más naturales, cotización flexible |
| **Híbrido (recomendado)** | Flujos guiados para lo estructurado (menú/catálogo/pago) + IA para preguntas abiertas | Mejor equilibrio costo/experiencia |

> **Importante:** WhatsApp Business API requiere un número y verificación del negocio. Messenger se conecta vía la página de Facebook que ya tiene. Definir esto en el kickoff.

### Reglas de escalamiento a humano (clave para que no falle)
1. Cliente escribe "quiero hablar con alguien" / "personalizado" → notifica a Gael.
2. El bot no entiende tras 2 intentos → notifica a Gael.
3. Monto alto o pedido mayorista/distribuidor → notifica a Gael.

---

## 3. Componente B — Catálogo digital

### Qué es
Un catálogo consultable (link único) donde el cliente ve piezas, variantes (6 tipos de abecedario/número) y **precios fijos**, y puede seleccionar lo que quiere.

### Requisitos
- [ ] Digitalizar los 5 catálogos actuales (fotos ordenadas + descripciones + precios).
- [ ] Organizar por **nicho/uso**: ganadería (fierros), talabartería, calzado/piel, panadería, restaurante (acero inox).
- [ ] Mostrar el **diferenciador** en cada ficha: tipo de soldadura, calidad de corte, variedad.
- [ ] Botón directo a WhatsApp con el producto pre-cargado ("Quiero este →").

### Opciones de implementación
| Nivel | Herramienta | Nota |
|---|---|---|
| Mínimo viable | Catálogo de WhatsApp Business + PDF interactivo | Rápido, gratis, dentro de la app |
| Intermedio (recomendado) | Página web catálogo (una sola página, tipo landing) | Da imagen de marca; base para futura tienda |
| Avanzado (Fase 2/3) | Tienda en línea con carrito | Cuando ya haya volumen y formalización |

---

## 4. Componente C — Pago automático + anticipo

### Qué resuelve
Hoy cobra manual y **sin anticipo** → produce con riesgo. Se implementa:
- **Link de pago** que el bot envía al cerrar el pedido.
- Política de **anticipo** (sugerido: 50% para iniciar producción, resto contra envío) para blindar la operación.
- Confirmación automática de pago → registra en CRM y avisa a producción.

### Opciones de cobro (México)
- Pasarelas tipo **Mercado Pago / Clip / Stripe / PayPal** (links de cobro sin necesidad de tienda).
- Para EE.UU.: PayPal / Stripe (⚠️ ligado a la **formalización fiscal** — se aborda en Fase 3).

> **Nota fiscal:** el cobro formal y las facturas dependen del alta en Hacienda. En Fase 1 se puede arrancar con links de cobro simples; la formalización completa es parte de la ruta de escalamiento.

---

## 5. Componente D — Mini-CRM (reemplaza la libreta)

### Qué registra
- Cada **prospecto** que escribe (aunque no compre).
- Estado del pedido: cotizado → anticipo → en producción → enviado → entregado.
- Datos de contacto + qué pieza le interesa.
- **Fecha de recompra estimada** (pines cada 15 días, sellos cada 30–45) → dispara seguimiento.

### Qué desbloquea
- Saber **cuántos cotizaron y no compraron** (hoy invisible) → recuperar ventas perdidas.
- Base para la **máquina de recompra** de la Fase 3.

### Opciones
| Nivel | Herramienta |
|---|---|
| Mínimo | Hoja de cálculo estructurada (Google Sheets) conectada al bot |
| Recomendado | CRM ligero (tipo Trello/Notion/HubSpot free) o CRM del propio constructor de WhatsApp |

---

## 6. Plan de implementación (4 semanas)

| Semana | Entregable | Involucra a Gael |
|---|---|---|
| **1** | Kickoff + digitalizar catálogos + extraer FAQ de chats reales + definir política de anticipo | Entrevista 1–2 h |
| **2** | Construir base de conocimiento + configurar bot (flujos + IA) + conectar WhatsApp/Messenger | Validar respuestas |
| **3** | Catálogo digital + link de pago + CRM conectados; pruebas internas | Revisión 30 min |
| **4** | Piloto en vivo (bot atiende con supervisión) + ajustes + capacitación a Gael/familiar | Capacitación 1 h |

---

## 7. Cómo se mide el éxito (KPIs de la fase)

| KPI | Antes | Meta post-Fase 1 |
|---|---|---|
| Horas/día de Gael en chat | 6 h | ≤ 2 h |
| % mensajes resueltos por el bot | 0% | ≥ 70% |
| Prospectos registrados | 0 (libreta) | 100% en CRM |
| Pedidos con anticipo | 0% | ≥ 80% |
| Tiempo de primera respuesta | Variable | Inmediato (24/7) |

---

## 8. Riesgos y cómo se manejan

| Riesgo | Mitigación |
|---|---|
| Bot responde mal y molesta al cliente | Piloto supervisado semana 4 + reglas de escalamiento claras |
| Gael no confía y quiere responder todo | Coaching de mentalidad (Fase 0) + mostrarle métricas de tiempo ahorrado |
| Verificación de WhatsApp API tarda | Arrancar en paralelo con Messenger + catálogo mientras se aprueba |
| Tema fiscal para cobros/EE.UU. | Cobro simple en Fase 1; formalización en Fase 3 con contador aliado |

---

## 9. Lo que necesito de Gael para arrancar
- [ ] Acceso a la página de Facebook/Messenger.
- [ ] Número para WhatsApp Business.
- [ ] Los 5 catálogos (fotos + precios).
- [ ] Export/captura de conversaciones frecuentes (para FAQ real).
- [ ] Definir % de anticipo y formas de pago aceptadas.
- [ ] 3–4 horas de su tiempo repartidas en el mes.

> Con esto, en **30 días** Metales Infinity tiene su primer sistema de ventas que trabaja solo.
