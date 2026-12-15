# Fotos de ciudades: de la foto aérea real a la ciudad futurista

Esta carpeta guarda las fotos aéreas reales de las 50 capitales y de 55 ciudades grandes (no capitales, de más de 500 mil habitantes en el atlas y lejos de su capital), y las instrucciones para que una IA de imágenes las convierta en la versión futurista de la Gran Colombia.

## Carpetas y archivos

| Ruta | Qué es |
|---|---|
| `ciudades.json` | Lista de las 105 ciudades: id, departamento, tipo (capital/ciudad), población en el atlas y estilo de referencia. |
| `originales/<id>.jpg` | Foto aérea real (Wikimedia Commons, licencia libre). **No se publica**: solo sirve de base. |
| `originales/CREDITOS.json` | Autor, licencia y enlace de cada foto original. |
| `PROMPT.md` | Instrucciones generales para la IA de imágenes (léelo primero). |
| `PROMPTS-POR-CIUDAD.md` | Un prompt listo para copiar por cada ciudad. |
| `generadas/<id>.jpg` | **Aquí va el resultado** de la IA, con el mismo `<id>` que la foto original. Esto es lo que se publica en la web. |

## Flujo

1. Abre la IA de imágenes (recomendado: Gemini / Nano Banana; alternativa: ChatGPT imágenes).
2. Sube `originales/<id>.jpg` y pega el bloque de esa ciudad de `PROMPTS-POR-CIUDAD.md`.
3. Si el resultado no reconoce la ciudad o exagera, pide ajustes ("mantén las montañas", "más torres de vidrio", etc.).
4. Guarda la imagen como `generadas/<id>.jpg` (JPG, 1920 px de ancho o más) y súbela al repositorio.
5. Claude toma las de `generadas/` y las pone en la página de cada departamento.
