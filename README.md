# Jira & GitHub - Buscaminas

Repositorio base para una demo de integracion entre Jira y GitHub.

La idea es que cada tarea de Jira genere una rama, commits y pull request con la clave del ticket, por ejemplo `SCRUM-7`.

## Estado actual

Este repo esta intencionalmente en modo bare-bones. No implementa el juego todavia.

Incluye solo:

- paquete Python minimo
- entorno musical base
- punto de entrada ejecutable
- prueba smoke con `unittest`
- documento de cronograma inicial

## Requisitos

- Python 3.11 o superior

## Ejecutar

```powershell
python -m buscaminas
```

## Probar

```powershell
python -m unittest discover -s tests
```

## Flujo sugerido para Jira + GitHub

1. Crear una rama usando la clave de Jira:

```powershell
git checkout -b SCRUM-7-preparar-menus-botones
```

2. Hacer commits mencionando la clave:

```powershell
git commit -m "SCRUM-7 preparar base de menus"
```

3. Abrir un pull request con la clave en el titulo:

```text
SCRUM-7 Preparar funcionalidad de menus y botones
```

## Estructura

- `buscaminas/`: codigo Python del proyecto.
- `assets/audio/`: recursos de musica y efectos de sonido.
- `tests/`: pruebas iniciales.
- `docs/audio.md`: convenciones del entorno musical.
- `docs/cronograma.md`: tareas del cronograma para orientar ramas y PRs.
