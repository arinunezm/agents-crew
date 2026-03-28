#!/usr/bin/env python
"""
NeMo AI Crew — Entry Point
Ejecuta diferentes crews según el contexto:
  - daily: Operaciones diarias (8am scan + seguimientos + orquestación)
  - sales: Prospección de nuevos leads
  - marketing: Generación de contenido (LinkedIn, materiales)
  - retention: Health check de clientes + pipeline update

Uso:
  python main.py daily
  python main.py sales
  python main.py marketing
  python main.py retention
"""

import sys
from nemo_crew.crew import NemoCrew


def run():
    """Entry point para ejecutar crews de NeMo."""
    crew_type = sys.argv[1] if len(sys.argv) > 1 else "daily"

    nemo = NemoCrew()

    if crew_type == "daily":
        print("🌅 Ejecutando Daily Operations Crew...")
        print("   → Operations Agent: morning scan")
        print("   → Sales Agent: client follow-ups")
        print("   → Customer Success: onboarding check")
        print("   → CEO Agent: daily orchestration")
        result = nemo.daily_operations_crew().kickoff()

    elif crew_type == "sales":
        print("🤝 Ejecutando Sales Crew...")
        print("   → Sales Agent: prospect new leads")
        print("   → Content Agent: create sales material")
        result = nemo.sales_crew().kickoff()

    elif crew_type == "marketing":
        print("📣 Ejecutando Marketing Crew...")
        print("   → Content Agent: LinkedIn post")
        print("   → CEO Agent: strategic review")
        result = nemo.marketing_crew().kickoff()

    elif crew_type == "retention":
        print("⭐ Ejecutando Retention Crew...")
        print("   → Customer Success: retention monitor")
        print("   → Operations: pipeline update")
        print("   → CEO: strategic review")
        result = nemo.retention_crew().kickoff()

    else:
        print(f"❌ Crew '{crew_type}' no reconocido.")
        print("   Opciones: daily | sales | marketing | retention")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("✅ Crew completado")
    print("=" * 60)
    print(result)


if __name__ == "__main__":
    run()
