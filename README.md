# NeMo AI Crew

5 agentes autónomos operando como empresa digital para NeMo.

## Agentes

| Agente | Rol | Tareas |
|--------|-----|--------|
| CEO Agent | Orquestación y decisiones | Daily briefing, strategic review |
| Sales Agent | Ventas y prospección | Follow-ups, lead generation |
| Content Agent | Marketing y contenido | LinkedIn posts, sales materials |
| Operations Agent | Operaciones diarias | Morning scan, pipeline updates |
| Customer Success | Onboarding y retención | Onboarding check, retention monitor |

## Setup

```bash
# 1. Instalar dependencias
pip install crewai[tools]

# 2. Copiar variables de entorno
cp .env.example .env
# Editar .env con tus API keys

# 3. Ejecutar un crew
python -m nemo_crew.main daily      # Operaciones diarias
python -m nemo_crew.main sales      # Prospección
python -m nemo_crew.main marketing  # Contenido
python -m nemo_crew.main retention  # Retención
```

## Deploy en CrewAI Platform

1. Ir a app.crewai.com → "Deploy from Code"
2. Conectar repo de GitHub o subir ZIP
3. Configurar environment variables
4. Activar scheduling (daily, weekly)

## Estructura

```
nemo-crew/
├── pyproject.toml          # Dependencias y config
├── .env.example            # Variables de entorno
├── README.md               # Este archivo
└── src/nemo_crew/
    ├── main.py             # Entry point
    ├── crew.py             # Definición de agentes, tareas y crews
    ├── config/
    │   ├── agents.yaml     # Configuración de 5 agentes
    │   └── tasks.yaml      # Definición de 10 tareas
    ├── tools/              # Herramientas custom (TODO)
    └── crews/              # Sub-crews adicionales (TODO)
```

## Repos de referencia

- [crewAIInc/crewAI-examples](https://github.com/crewAIInc/crewAI-examples) — Templates oficiales
- [Getting-Automated/sales-team-ai-agents](https://github.com/Getting-Automated/sales-team-ai-agents) — Patrón de Sales
- [shaadclt/Customer-Outreach-Campaign-crewAI](https://github.com/shaadclt/Customer-Outreach-Campaign-crewAI) — Outreach

## Costo estimado

~$70-175 USD/mes (DeepSeek V4 + Hetzner hosting)
