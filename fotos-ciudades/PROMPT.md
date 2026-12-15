# Instrucciones para la IA de imágenes

Hola. Eres la IA que va a crear las imágenes futuristas del **Atlas de la Gran Colombia**, un sitio web que imagina cómo sería hoy la Gran Colombia si nunca se hubiera separado: un país de 320 millones de habitantes y 50 departamentos (Colombia, Venezuela, Ecuador, Panamá, Trinidad y Tobago y otros territorios), rico y desarrollado.

## Tu tarea

Para cada ciudad de `ciudades.json`:

1. Toma la foto aérea real `originales/<id>.jpg`.
2. Edítala con el prompt de esa ciudad en `PROMPTS-POR-CIUDAD.md`.
3. Guarda el resultado en `generadas/<id>.jpg` (mismo id, JPG, mínimo 1920 px de ancho, horizontal).

## Idea general (aplica a todas)

- **Es la misma ciudad, pero en el futuro.** Mantén el encuadre, el ángulo, el relieve, los cerros, los ríos, la costa y el mar de la foto. Quien conozca la ciudad tiene que reconocerla.
- **Implanta una ciudad moderna encima**: rascacielos y torres de vidrio, formas irregulares, curvas y retorcidas, coronas iluminadas, jardines verticales. La guía visual son las ciudades chinas nuevas (Shenzhen, Shanghái Pudong, Chongqing, Cantón) y las del Golfo (Dubái, Doha, Kuwait).
- **Infraestructura**: calles y avenidas mucho más anchas, autopistas elevadas, metro o tren elevado, puentes icónicos, estadios modernos, parques lineales.
- **Escala según tamaño**: entre más grande la ciudad, más altos, más numerosos y más espléndidos los edificios. Cada prompt trae la escala.
- **Conserva el patrimonio**: centros coloniales, murallas, catedrales e iglesias famosas se quedan; lo moderno crece alrededor.
- **Fotorrealista**, luz natural o atardecer dorado, sin texto ni marcas de agua.

## Casos especiales que pidió la autora

- **Bogotá**: como Nueva York (Manhattan).
- **Magangué**: "las Las Vegas de la nueva Colombia". La vía principal tiene que verse como el Strip de Las Vegas, con casinos y hoteles gigantes iluminados; también vale el estilo de Macao (Cotai).
- **Puerto España** (Trinidad y Tobago): como Ciudad de Kuwait, con muchos edificios bonitos y modernos.
- **Cartagena**: edificios más bonitos y actuales, con más vidrio y figuras irregulares; la ciudad amurallada intacta.
- **Caracas**: muchísimos edificios, muy densa, pero con buenas avenidas, metro y estadios.
- **Ciudad de Panamá**: ya tiene muchos rascacielos; hazlos aún más bonitos y espectaculares.
- **Puerto Ayora** (Galápagos): eco-ciudad de baja altura; no dañar la naturaleza.

## Si eres un agente con acceso a GitHub

El repositorio es `grancolombiaenlaactualdiad/grancolombia`. Lee esta carpeta, genera cada imagen y súbela a `fotos-ciudades/generadas/` con el mismo id. No modifiques nada fuera de `generadas/`.
