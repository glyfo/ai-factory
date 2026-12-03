# Contribuir a AI Factory

## Reglas para definiciones de producción

- Conserva IDs estables. Renombrar un ID rompe referencias y requiere una migración explícita.
- Usa versiones semánticas en Factory, Line, Stage, Skill y Artifact.
- Declara un Artifact antes de usarlo en una Line o Stage.
- Todo Stage debe tener objetivo, entradas, salidas, modo de ejecución y criterios de aceptación verificables.
- No pongas el nombre de un modelo o proveedor en el contrato del Stage. Esa decisión pertenece a la implementación.
- Agrega o actualiza pruebas cuando cambien referencias, contratos o criterios de aceptación.

## Antes de abrir una revisión

```bash
python scripts/validate_definitions.py
python -m unittest discover -s tests -v
```

No incluyas credenciales, datos de clientes, trazas de producción ni Artifacts con información sensible.
