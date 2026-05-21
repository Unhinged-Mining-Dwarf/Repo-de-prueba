# Entorno musical

Tarea Jira: `SCRUM-13`

Este documento define la base para trabajar musica y efectos de sonido sin implementar todavia el motor de reproduccion.

## Estructura

- `assets/audio/music/`: musica de fondo.
- `assets/audio/sfx/`: efectos de sonido.
- `assets/audio/audio_manifest.json`: inventario de recursos esperados.
- `buscaminas/audio.py`: utilidades para cargar y validar el manifiesto.

## Convenciones

- Musica: preferir `.ogg`.
- Efectos cortos: preferir `.wav`.
- Nombres de archivo en minusculas, sin espacios.
- Cada recurso nuevo debe registrarse en `audio_manifest.json`.

## Recursos iniciales esperados

- `menu_theme`: musica del menu principal.
- `click`: botones y casillas.
- `flag`: marcar bandera.
- `mine`: revelar mina.
- `win`: victoria.
