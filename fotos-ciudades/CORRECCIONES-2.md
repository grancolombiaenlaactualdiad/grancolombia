# Ronda 2 · Capitales que faltan (7)

Para la IA de imágenes (ChatGPT). Estas 7 capitales de departamento todavía no tienen imagen. Repositorio `grancolombiaenlaactualdiad/grancolombia`, rama `main`, carpeta `fotos-ciudades/`.

## Cómo trabajar

1. **Busca tú en internet una foto real** de cada ciudad, tomada **desde un mirador alto, un edificio o un dron**, donde se vea buena parte de la ciudad. **Nada de fotos satelitales ni de calle.** Fuentes: Wikimedia Commons, Flickr, páginas de la alcaldía o de turismo, noticias con fotos de dron.
   - Si la autora ya subió una foto en `fotos-ciudades/originales/<id>.jpg`, usa esa.
   - Abajo dejo las únicas fotos útiles que encontré en Wikimedia Commons.
2. Edita esa foto con las reglas de `PROMPT.md`: tiene que parecer una **foto real de hoy**, con la misma luz y el mismo encuadre. Conserva los edificios reales y agrega torres alrededor. Va **una torre emblemática** que no sobresalga demasiado. Sin neón ni fantasía.
3. Si de verdad no encuentras ninguna foto que sirva, crea una **vista aérea fotorrealista** respetando la geografía real de la ciudad: el río, la costa, los cerros y el trazado del centro.
4. Guarda el resultado en `fotos-ciudades/generadas/<id>.jpg`, en JPG horizontal de mínimo 1920 px de ancho. Al final, anota en este archivo qué foto base usaste para cada ciudad (enlace y autor).
5. Respeta las reglas de `CORRECCIONES.md`: no pongas autopistas sobre aeropuertos, no cortes avenidas y pon metro solo donde existe.

## Ciudades

### Sincelejo · `sincelejo` (capital de Sucre, 4.030.325 hab. en el atlas)
- No encontré ninguna foto aérea útil en Commons.
- Ciudad de colinas suaves en la sabana de Sucre, a unos 30 km del golfo de Morrosquillo. Tiene la catedral de San Francisco de Asís y la plaza Majagual.
- **Estilo:** gran metrópoli tipo Nanning (China): muchas torres residenciales modernas y avenidas anchas y arborizadas. **Tiene metro.**

### Montería · `monteria` (capital de Córdoba, 2.208.343 hab.)
- No encontré ninguna foto aérea útil en Commons. Busca fotos de dron sobre el **río Sinú** y la **Ronda del Sinú**.
- La ciudad está en las dos orillas del Sinú, en una llanura plana.
- **Estilo:** torres a lo largo del río, con un malecón verde tipo River Walk de San Antonio, más Nanning. **Tiene tranvía, no metro.**

### Soacha · `soacha` (capital de Cundinamarca, 1.887.160 hab.)
- No encontré ninguna foto aérea útil en Commons.
- Está al sur de Bogotá, pegada a la ciudad, en la sabana. Tiene cerros secos al sur y al occidente y el río Bogotá cerca.
- **Estilo:** distrito de negocios nuevo como Futian, en Shenzhen: torres de vidrio y autopistas. Que se note conectada con Bogotá. Sin metro propio: usa buses o el tren de cercanías.

### Arauca · `arauca` (capital de Arauca, 1.194.708 hab.)
- No encontré ninguna foto aérea útil en Commons.
- Ciudad llanera plana junto al **río Arauca**, en la frontera con Venezuela. Tiene el puente internacional José Antonio Páez y el aeropuerto Santiago Pérez.
- **Estilo:** ciudad petrolera moderna como Houston, junto al río. **Tiene tranvía, no metro.** Sin autopistas sobre el aeropuerto.

### Esmeraldas · `esmeraldas` (capital de Esmeraldas, 3.576.959 hab.)
- Foto de Commons (panorámica nocturna): https://upload.wikimedia.org/wikipedia/commons/c/c5/Esmeraldas_City.JPG ([página](https://commons.wikimedia.org/wiki/File:Esmeraldas_City.JPG)). Si encuentras una de día desde un cerro o de dron, mejor. Si usas la nocturna, deja la imagen de noche, pero realista.
- Ciudad costera del Pacífico, en la desembocadura del río Esmeraldas, con cerros verdes y la playa de Las Palmas.
- **Estilo:** ciudad de playa como Sanya (China), con torres y resorts modernos frente al mar. **Tiene metro.**

### Machala · `machala` (capital de Loja en el atlas, 1.044.242 hab.)
- En Commons solo hay vistas casi satelitales, que no sirven. Busca una foto desde un edificio o de dron.
- Ciudad plana en la costa del golfo de Guayaquil, rodeada de bananeras. Tiene Puerto Bolívar y los manglares cerca.
- **Estilo:** ciudad portuaria moderna como Xiamen, con un puerto grande en Puerto Bolívar. **Tiene tranvía, no metro.**

### Bartica · `bartica` (capital de Guayana Esequiba, 878.940 hab.)
- Fotos de Commons desde lo alto de un edificio:
  - https://upload.wikimedia.org/wikipedia/commons/2/27/Bartica_town_1.jpg ([página](https://commons.wikimedia.org/wiki/File:Bartica_town_1.jpg))
  - https://upload.wikimedia.org/wikipedia/commons/0/0c/Bartica_town_2.jpg ([página](https://commons.wikimedia.org/wiki/File:Bartica_town_2.jpg))
- Pueblo junto a la confluencia de los ríos Esequibo, Mazaruni y Cuyuní, con selva alrededor y casas caribeñas de colores.
- **Estilo:** Manaos moderna, una ciudad fluvial de torres medianas (15–30 pisos) en la confluencia de los ríos. Con muelles y ferris. **Tiene tranvía, no metro.**

## Fotos base y resultados

Las siete capitales tienen una imagen principal. Las dos vistas adicionales conservan el nombre de su foto base y no sustituyen la imagen principal. Las referencias proceden de [los créditos de originales](originales/CREDITOS.json) de la revisión `3fdc0d0`. Las imágenes del atlas son recreaciones digitales.

| Ciudad | Foto base | Autor según los créditos | Resultado |
| --- | --- | --- | --- |
| Sincelejo | [Vista aérea de Sincelejo](https://guialugaresturisticos.com/turismo-colombia/sucre/sincelejo/) | No indicado | [sincelejo.jpg](generadas/sincelejo.jpg) |
| Montería | [Vista aérea de Montería (río Sinú)](https://trola.net/images/co/lo/colombia_monteria.webp) | No indicado | [monteria.jpg](generadas/monteria.jpg) |
| Soacha | [Panorámica de Soacha desde un mirador](https://rtvc-informativo.s3.amazonaws.com/assets/public/migrados/bogota-panoramica-soacha.jpg) | No indicado | [soacha.jpg](generadas/soacha.jpg) |
| Arauca | [Arauca..Tierra Soñada por el Sol (miniatura del video)](https://www.youtube.com/watch?v=S2CwBHVgAD8) | Alfonso Giraldo Calderón | [arauca.jpg](generadas/arauca.jpg) |
| Esmeraldas | [Esmeraldas de noche desde el aire](https://i.pinimg.com/originals/3b/8b/d5/3b8bd5bfa448982c3adc6a49faffb7a6.jpg) | Desconocido | [esmeraldas.jpg](generadas/esmeraldas.jpg) |
| Machala | [Vista aérea de Machala](https://www.atptour.com/en/tournaments/machala/9169/overview) | No indicado | [machala.jpg](generadas/machala.jpg) |
| Bartica | [Bartica desde el aire (DPI Guyana)](https://dpi.gov.gy/wp-content/uploads/2019/12/IMG-20191228.jpg) | Department of Public Information | [bartica.jpg](generadas/bartica.jpg) |
| Esmeraldas (vista nocturna adicional) | [File:Esmeraldas City.JPG](https://commons.wikimedia.org/wiki/File:Esmeraldas_City.JPG) | KelvinLemos | [esmeraldas-cc.jpg](generadas/esmeraldas-cc.jpg) |
| Magangué (segunda vista aérea) | [Magangué desde el aire](https://www.eluniversal.com.co/multimedia/galerias-de-fotos/2016/05/11/la-belleza-de-los-pueblos-de-bolivar-en-imagenes/) | Jairo A. Cárdenas A. | [magangue-aerea-2.jpg](generadas/magangue-aerea-2.jpg) |

La vista nocturna adicional de Esmeraldas es una adaptación de la foto de KelvinLemos y se distribuye bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Se añadieron torres e iluminación urbana.
