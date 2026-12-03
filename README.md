# AI Factory

AI Factory convierte inteligencia en capacidad de producción reutilizable. Define qué producir, cómo conectar transformaciones y cómo comprobar cada resultado sin atar el dominio a un modelo, proveedor o sistema de orquestación.

Esta es una implementación de referencia del Core Domain Specification v0.6.0. Está pensada para que un equipo pueda definir una fábrica, revisarla en control de versiones y ejecutarla con la tecnología que corresponda. Consulta [el dominio y sus invariantes](docs/core-domain.md) para la especificación de referencia.

## El modelo en una vista

```text
Factory
  └── Line
        └── Stage ─── usa ─── Skill
              │
              └── consume y produce ─── Artifact
```

| Entidad | Responsabilidad | Pregunta que responde |
| --- | --- | --- |
| Factory | Organiza producción para un dominio. | ¿Qué producimos y para qué? |
| Line | Coordina transformaciones para entregar Artifacts. | ¿Cómo se organiza la producción? |
| Stage | Transforma Artifacts con un contrato verificable. | ¿Qué transformación debemos hacer? |
| Skill | Empaqueta conocimiento o ejecución reutilizable. | ¿Qué trabajo podemos reutilizar? |
| Artifact | Materializa entradas, salidas, evidencia y resultados. | ¿Qué consumimos o producimos? |

El Core Domain no agrega entidades para agentes, modelos, herramientas, ejecuciones o evaluadores. Esos elementos pertenecen a la implementación, la operación o los mecanismos de aceptación.

## El proceso

```text
Factory Engineering
  descubre y prueba un proceso
          ↓
Definiciones versionadas
  Factories, Lines, Stages, Skills y contratos de Artifacts
          ↓
Factory Operations
  ejecuta cada Stage con el mecanismo menos costoso que cumple el contrato
          ↓
Artifacts y evidencia operacional
  calidad, costo, fallas y revisión humana
          ↓
Factory Engineering mejora una nueva versión
```

El resultado de ingeniería no es solo una salida puntual. Es una definición capaz de producir esa salida de forma repetible.

## Principios de diseño

- Diseña a partir del Artifact deseado. Selecciona tecnología después.
- Declara los contratos en los límites entre Stages y Lines.
- Reutiliza Artifacts válidos y Skills compatibles antes de producir otros nuevos.
- Mantén estable el propósito de un Stage. Puedes reemplazar su implementación si sigue cumpliendo sus contratos y criterios de aceptación.
- Usa la estrategia de ejecución menos costosa que cumpla calidad, seguridad y confiabilidad medidas.
- Publica una versión nueva solo después de validar la definición y los resultados.

## Recorrido del ejemplo

La Factory de Media incluye la Line `newsletter-to-video`.

```text
newsletter + brand_profile
        ↓
content.extract → content_brief
        ↓
narrative.design → narrative
        ↓
storyboard.design + visual.storytelling → storyboard
        ↓
assets.generate + audio.generate → media-assets + voice-audio
        ↓
video.compose → timeline
        ↓
video.render → video
        ├── thumbnail.generate → thumbnail
        └── subtitles.generate → subtitles
```

La Line produce `video`, `thumbnail` y `subtitles`. Cada Stage declara sus entradas, salidas, Skills y criterios de aceptación. El validador confirma que cada referencia apunta a una definición del repositorio.

## Estructura del repositorio

```text
ai-factory/
├── factories/       Definiciones de cada Factory, sus Lines y Stages
├── skills/          Conocimiento y operaciones reutilizables
├── artifacts/       Tipos de Artifact y sus contratos
├── schemas/         Contratos JSON Schema para las cinco entidades
├── docs/             Decisiones y planes de implementación
├── tests/            Comprobaciones de integridad de las definiciones
└── scripts/          Validadores locales
```

Los registros de ejecución, infraestructura y almacenamiento de resultados no pertenecen a esta estructura. Cada implementación puede organizarlos de forma independiente.

## Inicio rápido

Requiere Python 3.10 o posterior. No tiene dependencias de ejecución.

```bash
python scripts/validate_definitions.py
python -m unittest discover -s tests -v
```

Para crear una nueva Factory:

1. Crea `factories/<id>/factory.yaml` con propósito, versión, salidas y Lines.
2. Define la Line en `factories/<id>/lines/<id>.yaml` y declara sus entradas, salidas y Stages.
3. Define cada Stage en `factories/<id>/stages/<id>.yaml`. Todo Stage necesita objetivo, entradas, salidas, estrategia de ejecución y aceptación.
4. Agrega tipos de Artifact en `artifacts/<id>/artifact.yaml` antes de referenciarlos.
5. Crea o reutiliza Skills bajo `skills/`.
6. Ejecuta el validador antes de abrir una revisión.

## Contratos y compatibilidad

Un Artifact tiene un tipo y puede tener muchas instancias. Sus roles cambian según el contexto. Un `newsletter` puede ser salida de investigación, entrada de una Line de video y evidencia de una evaluación. No se duplica por cambiar de rol.

Cada contrato especifica formato, estructura, restricciones y reglas de validación. Un consumidor depende del contrato, no del modelo o proveedor que produjo la instancia.

## Estrategias de ejecución

| Modo | Uso esperado |
| --- | --- |
| `exploratory` | Descubrir un proceso o resolver un problema abierto. |
| `adaptive` | Elegir métodos dentro de límites autorizados. |
| `guided` | Ejecutar un procedimiento ya estructurado. |
| `deterministic` | Ejecutar una transformación conocida con código o una API. |

El modo describe cómo se ejecuta un Stage. No cambia la entidad ni su contrato.

## Contribuir

Lee [CONTRIBUTING.md](CONTRIBUTING.md). Las definiciones usan IDs estables y versiones semánticas para que una revisión pueda rastrear los cambios entre Factory, Line, Stage, Skill y Artifact.

## Relación con Atom

AI Factory define la producción. Atom puede proporcionar capacidades técnicas para ejecutar Skills, pero su arquitectura interna no forma parte de este dominio. Un Skill puede llamar a Atom mediante una interfaz compatible sin acoplar el resto de las definiciones a Atom.

## Referencias

Las definiciones usan JSON Schema Draft 2020-12. [Las referencias de arquitectura](docs/references.md) incluyen documentación para contratos, evaluación, trazabilidad y gestión de riesgos.
