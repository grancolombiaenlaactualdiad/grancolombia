# Correcciones de las imágenes generadas (ronda 1)

Para la IA de imágenes (ChatGPT). Revisé las 79 imágenes de `generadas/`. La mayoría quedaron bien y **no se tocan**. Abajo están solo las que hay que corregir y 3 ciudades nuevas que faltan.

Repositorio: `grancolombiaenlaactualdiad/grancolombia`, rama `claude/project-thread-ipx0gs`, carpeta `fotos-ciudades/`.

## Cómo trabajar

1. Para cada ciudad de esta lista, abre la foto original indicada y la imagen generada actual (`generadas/<id>.jpg`).
2. Vuelve a generar la imagen **partiendo de la foto original**, aplicando las reglas generales de `PROMPT.md` (que parezca una foto real de hoy, misma luz y encuadre, conservar edificios reales, una torre emblemática sin exagerar) **más la corrección de esa ciudad**.
3. Guarda el resultado con el mismo nombre en `fotos-ciudades/generadas/<id>.jpg` (reemplaza el anterior). JPG, mínimo 1920 px de ancho.
4. Hazlas todas, una tras otra, sin preguntar.

Enlaces directos a las fotos originales: `https://raw.githubusercontent.com/grancolombiaenlaactualdiad/grancolombia/claude/project-thread-ipx0gs/fotos-ciudades/originales/<id>.jpg`

## Reglas que aplican a TODAS (revisa también las que no están en la lista)

- **Nada de autopistas ni viaductos sobre aeropuertos o pistas de aterrizaje.** Si la foto tiene un aeropuerto, la pista queda libre y despejada.
- **Ninguna avenida se corta de golpe.** Toda vía de varios carriles tiene que continuar hasta salir del encuadre o terminar en una intersección lógica. Revisa que no haya carriles que desaparecen "mágicamente".
- **Metro solo donde existe.** Solo pueden aparecer entradas de metro, metro elevado o estaciones de vidrio de metro en estas ciudades: Bogotá, Caracas, Quito, Ciudad de Panamá, Medellín, Cali, Guayaquil, Barranquilla, Cartagena, Maracaibo, Valencia, Barquisimeto, Sincelejo, Ciudad Guayana, Barcelona, Maracay, Villavicencio, Puerto España, Leticia, Pereira, Cúcuta, Bucaramanga, Ibagué, Esmeraldas, Manizales, Santo Domingo, Cuenca, Mérida, Santa Marta, San Cristóbal, Latacunga, Buenaventura, Magangué, Punto Fijo, Girardot, Maturín, Barrancabermeja, Manta, El Tigre, Santa Elena, Boa Vista, Florencia, La Dorada e Iquitos. En las demás ciudades: sin metro (tranvía o buses sí).
- **Nueva Grecia (Atenas/Porlamar y Cumaná):** arquitectura de la antigua Grecia (templos, columnas, ágoras, teatros), nunca rascacielos modernos. Las dos actuales ya cumplen.
- **Patrimonio:** los centros históricos se quedan bajos; las torres nuevas van detrás o a los lados, nunca encima del casco antiguo.
- **Cerros, puntas rocosas, ríos y costa** no se tapan con edificios.

## Ciudades a corregir

### Valledupar · `valledupar` (rehacer)
Original: `originales/valledupar.jpg`
- La versión actual no respeta la foto (cambió el ángulo y parece otra ciudad).
- Estilo **Los Ángeles (California)**: la gran mayoría del área son **viviendas y edificios de máximo 3 pisos**, calles arborizadas, avenidas anchas. **Pocos rascacielos, agrupados solo al fondo**, como el downtown de Los Ángeles visto desde lejos.
- El aeropuerto con su pista en primer plano se queda igual, sin autopistas ni viaductos encima. Las montañas (Sierra Nevada) al fondo.
- Tiene tranvía, **no metro**. Se puede quitar la neblina.

### Cuenca · `cuenca`
- Los rascacielos quedaron encima del centro histórico (Patrimonio de la Humanidad), justo al otro lado del río Tomebamba.
- El centro histórico debe quedar bajo: casas de teja, iglesias y las cúpulas azules de la Catedral Nueva bien visibles. Las torres solo al fondo, lejos del centro.

### Santa Marta · `santa-marta`
- Los cerros verdes junto a El Rodadero se cubrieron de torres y desapareció la punta rocosa del primer plano.
- Conserva los cerros y las puntas rocosas como en la original; las torres solo en la parte plana detrás de la playa.

### Santa Elena / Salinas · `santa-elena`
- Desapareció el promontorio del fondo (la punta con el faro). Vuelve a ponerlo como en la original, sin torres encima.

### Puerto Francisco de Orellana (Coca) · `puerto-francisco-de-orellana`
- En la original una pista de aeropuerto cruza la imagen de lado a lado (detrás del barrio, antes del río). En la generada quedó tapada por torres.
- Vuelve a poner la pista y el aeropuerto despejados, sin edificios ni autopistas encima; las torres a los lados y detrás.

### Changuinola / Bocas del Toro · `changuinola`
- La pista del aeropuerto de Isla Colón desapareció bajo torres, y hay demasiados rascacielos para una ciudad de 190 mil habitantes.
- Vuelve a poner la pista despejada. Casas caribeñas sobre el agua en la orilla y edificios de máximo 10–15 pisos, más dispersos.

### Ciudad Bolívar · `ciudad-bolivar`
- Las torres de la derecha quedaron metidas en el casco histórico junto al Orinoco.
- El casco histórico (casas coloniales de colores, catedral, Paseo Orinoco) se queda bajo; las torres solo detrás, lejos del río.

### Bilwi · `bilwi`
- Quedó como un suburbio de Florida con un centro comercial y parqueaderos; no parece una ciudad caribeña de 740 mil habitantes.
- Mantén el ala del avión y el ángulo. En primer plano un barrio de casas caribeñas modernas de 1–3 pisos; hacia el fondo, edificios de 10–25 pisos y el centro de la ciudad. Menos parqueaderos.

### Apartadó · `apartado`
- En la acera de la derecha hay una entrada de vidrio de estación de metro. Apartadó **no tiene metro**: cámbiala por un paradero de bus normal.

### Turbo · `turbo`
- Abajo a la derecha hay una caseta de vidrio tipo entrada de metro. Turbo **no tiene metro**: cámbiala por un paradero de bus normal.

### Tucupita · `tucupita`
- En el centro de la avenida hay una entrada de vidrio de metro. Tucupita **no tiene metro**: quítala y deja el separador arborizado.

### Loja · `loja` (rehacer con otra foto)
- **La foto original era de Loja, España, no de Loja, Ecuador.** Hay que rehacerla con esta foto real de Loja, Ecuador:
  https://upload.wikimedia.org/wikipedia/commons/f/fc/Vista_a_la_ciudad_de_Loja_desde_UTPL_-_panoramio.jpg
- Ciudad grande (950 mil habitantes en el atlas) en un valle andino: conserva los cerros alrededor y el centro histórico con la catedral; torres modernas hacia los lados del valle. Tiene tranvía, **no metro**.

## Ciudades nuevas

### Magangué · `magangue` (nueva)
Original: `originales/magangue.jpg` (vista de dron sobre el río Magdalena).
- Usa el prompt de Magangué de `PROMPTS-POR-CIUDAD.md`: "la Las Vegas de la nueva Colombia".
- La avenida principal de unos 5 km, desde la entrada por la carretera 78 hasta el río, es un bulevar muy ancho: **8 carriles por sentido** para carros y, en el centro, **tranvía con un carril por sentido sobre césped**.
- A ambos lados, hoteles-casino gigantes como los del Strip de Las Vegas o Macao (Cotai), pero reales, no de fantasía. Conserva el río, la catedral y la ciénaga. Tiene metro.
- Guarda en `generadas/magangue.jpg`.

### Pedernales (Ecuador) · `pedernales` (nueva)
Foto de referencia de la ciudad: https://upload.wikimedia.org/wikipedia/commons/6/61/Pedernales_%28Ecuador%29.jpg
- Pedernales está **justo sobre la línea del Ecuador**, en la costa de Manabí. En la Gran Colombia es el **puerto espacial más grande del continente**: desde el Ecuador los lanzamientos salen más baratos.
- Imagen aérea amplia y fotorrealista, de día: un complejo **más grande que Cabo Cañaveral**, con **muchas plataformas de lanzamiento** (unas 10–15) repartidas a lo largo de la costa, torres de servicio, cohetes en las plataformas (uno despegando con su columna de humo es opcional), un gran **centro de control de misiones**, edificios de ensamblaje vertical gigantes, hangares, tanques de combustible, carreteras internas y una pista larga.
- Varias empresas: la agencia espacial del Estado y empresas privadas nacionales que lanzan satélites (logos genéricos, sin marcas reales).
- **Al fondo, la ciudad de Pedernales**, que es mediana (unos 165 mil habitantes urbanos en el atlas): pocos edificios altos (10–20 pisos), la mayoría de baja altura, junto a la playa.
- Vegetación costera tropical, mar Pacífico a un lado. Nada de ciencia ficción: tiene que parecer una foto real de un puerto espacial de hoy.
- Guarda en `generadas/pedernales.jpg`.

### Puerto Cabello (Venezuela) · `puerto-cabello` (nueva)
Foto base: https://upload.wikimedia.org/wikipedia/commons/a/a7/Puerto_Cabello.jpg
- Edita esa foto. Puerto Cabello es **el puerto más grande de la Gran Colombia**.
- Haz el puerto **muy, muy grande**, extendiéndose a lo largo de la costa hacia el este (hacia Aragua): terminales de contenedores con muchas grúas pórtico y pilas de contenedores de colores, terminal de vehículos con miles de carros, terminal de granel con silos y cintas, buques portacontenedores enormes atracados y esperando en la bahía.
- Ciudad grande y rica (más de 400 mil habitantes urbanos): **muchos edificios altos** detrás del puerto y en el centro. Conserva el casco histórico y el castillo si se ven. Tiene tranvía, **no metro**.
- Guarda en `generadas/puerto-cabello.jpg`.

## Resumen

Rehacer o corregir: valledupar, cuenca, santa-marta, santa-elena, puerto-francisco-de-orellana, changuinola, ciudad-bolivar, bilwi, apartado, turbo, tucupita, loja (12).
Nuevas: magangue, pedernales, puerto-cabello (3).
