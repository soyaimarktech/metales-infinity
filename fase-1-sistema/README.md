# Fase 1 — Sistema de ventas (IA + Catálogo + Pago + CRM)

Carpeta de trabajo donde se construye el sistema que destraba las ventas de Metales Infinity.
Especificación completa: [`../docs/04-fase1-tecnica.md`](../docs/04-fase1-tecnica.md).

## Objetivo
Que el negocio **atienda, cotice, cobre y dé seguimiento sin que Gael esté en el chat**.
Meta medible: bajar de **6 h/día → ≤ 2 h/día** y registrar el 100% de prospectos (adiós libreta).

## Componentes a construir

- [ ] **Asistente IA** (WhatsApp + Messenger): responde precios/tiempos/pagos 24/7, cotiza precio fijo, escala a Gael lo personalizado.
- [ ] **Catálogo digital**: piezas + variantes (6 tipos) + precios, organizado por nicho, con botón directo a WhatsApp.
- [ ] **Pago automático + anticipo**: link de cobro; política sugerida 50% anticipo / 50% contra envío.
- [ ] **Mini-CRM**: reemplaza la libreta; estados del pedido y fecha estimada de recompra.

## Insumos que necesitamos de Gael (checklist de arranque)
- [ ] Acceso a la página de Facebook/Messenger.
- [ ] Número para WhatsApp Business.
- [ ] Los 5 catálogos (fotos + precios).
- [ ] Capturas de conversaciones frecuentes (para el FAQ real).
- [ ] Definir % de anticipo y formas de pago aceptadas.

## Estructura sugerida (se irá llenando)
```
fase-1-sistema/
├── base-conocimiento/    ← FAQ, precios, tiempos, políticas (fuente del bot)
├── catalogo/             ← catálogo digital (contenido + assets)
├── flujos-bot/           ← flujos de conversación y reglas de escalamiento
└── crm/                  ← plantilla/estructura del CRM
```

## KPIs de la fase
| KPI | Antes | Meta |
|---|---|---|
| Horas/día de Gael en chat | 6 h | ≤ 2 h |
| % mensajes resueltos por el bot | 0% | ≥ 70% |
| Prospectos registrados | 0 (libreta) | 100% en CRM |
| Pedidos con anticipo | 0% | ≥ 80% |
