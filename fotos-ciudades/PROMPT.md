# Instrucciones para la IA de imágenes

Hola. Eres la IA que va a crear las imágenes futuristas del **Atlas de la Gran Colombia**, un sitio web que imagina cómo sería hoy la Gran Colombia si nunca se hubiera separado: un país de 320 millones de habitantes y 50 departamentos (Colombia, Venezuela, Ecuador, Panamá, Trinidad y Tobago y otros territorios), rico y desarrollado.

## Tu tarea

Para cada ciudad de `ciudades.json`:

1. Toma la foto aérea real `originales/<id>.jpg`.
2. Edítala con el prompt de esa ciudad en `PROMPTS-POR-CIUDAD.md`.
3. Guarda el resultado en `generadas/<id>.jpg` (mismo id, JPG, mínimo 1920 px de ancho, horizontal).

## Lo más importante: que parezca REAL

La autora quiere que cada imagen parezca una **foto real tomada hoy**, no una ilustración futurista. Quien la vea tiene que creer que la ciudad es así.

- **Misma foto**: mismo encuadre, ángulo, lente, hora del día, luz, clima, nubes y colores. Si la original es de día con nubes, el resultado también.
- **Arquitectura que existe hoy**: torres como las de Shenzhen, Shanghái, Dubái, Ciudad de Panamá, Santiago o Nueva York. Algunas formas curvas o irregulares, pero la mayoría rectas y creíbles.
- **Prohibido**: neón, brillos y contornos iluminados, cúpulas de vidrio, puentes flotantes, vegetación sobre todos los edificios, torres de ciencia ficción, saturación exagerada, aspecto de render o videojuego, convertir el día en atardecer.
- **Edificios reales se quedan**: conserva los edificios que ya existen en la foto (torres actuales, barrios, casas, edificios antiguos) y agrega las torres nuevas alrededor y entre ellos.
- **Una torre emblemática, sin exagerar**: de diseño original (no copia de una torre famosa), en el centro financiero, apenas un poco más alta que las demás. Las otras torres del centro también son altas: skyline parejo y denso, como Shenzhen o Manhattan.
- **Densidad creíble**: las torres nuevas se concentran en el centro financiero y las avenidas principales, y bajan de altura hacia las afueras y los cerros.
- **Lugares reales**: cerros, ríos, costa, calles principales, centro histórico, iglesias y plazas siguen en su sitio. Quien conozca la ciudad tiene que reconocerla.
- **Qué se añade**: más edificios altos y modernos, avenidas más anchas, viaductos, metro, un estadio moderno si cabe en la vista. Entre más grande la ciudad, más y más altas las torres (cada prompt trae la escala).
- Sin texto ni marcas de agua.

Si el resultado sale muy de fantasía, pide en el mismo chat: *"Hazla mucho más realista: que parezca una foto real de hoy, con la misma luz y colores de la original, sin neón ni brillos, con edificios que existan en ciudades reales."*

## Imagen de referencia

La versión aprobada de Bogotá (cielo nublado igual al original, cerros y barrios reales, densidad de torres de vidrio y una torre emblemática) es el estilo para todas las demás.

## Hacerlas todas de una (modo agente)

Si usas el modo agente de ChatGPT (o cualquier IA que pueda abrir enlaces y trabajar sola), pega esto en un chat nuevo:

```
Lee las instrucciones de https://github.com/grancolombiaenlaactualdiad/grancolombia/blob/claude/project-thread-ipx0gs/fotos-ciudades/PROMPT.md y los prompts de https://github.com/grancolombiaenlaactualdiad/grancolombia/blob/claude/project-thread-ipx0gs/fotos-ciudades/PROMPTS-POR-CIUDAD.md.
Para cada ciudad que tenga foto, descarga la foto de https://raw.githubusercontent.com/grancolombiaenlaactualdiad/grancolombia/claude/project-thread-ipx0gs/fotos-ciudades/originales/<id>.jpg, edítala con su prompt (estilo realista como la de Bogotá aprobada) y entrégamela con el nombre <id>.jpg.
Hazlas todas, una tras otra, sin preguntarme nada. Al final dame todas juntas en un .zip.
```

## Cómo seguir con las demás ciudades en el mismo chat

Sube la foto `originales/<id>.jpg` y escribe:

*"Perfecto, así me gusta. Ahora haz lo mismo con esta foto de <CIUDAD>, con el mismo estilo realista que la de Bogotá: misma luz y colores de la foto, conserva sus edificios reales y agrega torres nuevas alrededor, una torre emblemática original que no sobresalga demasiado (las demás también altas), sin neón ni fantasía."* y pega debajo el prompt de esa ciudad de `PROMPTS-POR-CIUDAD.md`.

## Casos especiales que pidió la autora

- **Bogotá**: como Nueva York (Manhattan).
- **Magangué**: "la Las Vegas de la nueva Colombia". Su avenida principal de unos 5 km (de la entrada por la carretera 78 hasta el río Magdalena) es un bulevar muy ancho: 8 carriles por sentido para carros y, en el centro, tranvía con un carril por sentido sobre césped. A los lados, hoteles-casino gigantes como el Strip de Las Vegas o Macao (Cotai). Aquí sí van letreros y fachadas de casino, pero como se ven de verdad en el Strip real, no de fantasía.
- **Puerto España** (Trinidad y Tobago): como Ciudad de Kuwait, con muchos edificios bonitos y modernos.
- **Cartagena**: edificios más bonitos y actuales, con más vidrio y figuras irregulares; la ciudad amurallada intacta.
- **Caracas**: muchísimos edificios, muy densa, pero con buenas avenidas, metro y estadios.
- **Ciudad de Panamá**: ya tiene muchos rascacielos; hazlos aún más bonitos y espectaculares.
- **Puerto Ayora** (Galápagos): eco-ciudad de baja altura; no dañar la naturaleza.

## Si eres un agente con acceso a GitHub

El repositorio es `grancolombiaenlaactualdiad/grancolombia`. Lee esta carpeta, genera cada imagen y súbela a `fotos-ciudades/generadas/` con el mismo id. No modifiques nada fuera de `generadas/`.
