# Suyu Misi: mascotas Misi y Nalay

![Rasgos de Misi](mascota.png)

Aprobadas el 2026-12-26. Para dibujarlas, animarlas o generar contenido nuevo: [hoja de personaje](personaje.md).

## Misi

**Misi** («gato» en quechua) es el gato que se asoma en el isotipo, ahora con cuerpo. No reemplaza al isotipo: lo acompaña en el nivel Expresiva y en el merch.

### Personalidad

| | |
|---|---|
| Oficio | Probar lo que hace el estudio. Nadie se lo pidió. |
| Virtud | Curiosidad: primero toca, después lee el cartel. |
| Defecto | Nunca fue él. |
| Humor | Seco. Habla poco y mira mucho. |
| Debilidad | Las estrellas verdes, el café ajeno y «un nivel más». |

### Rasgos que no cambian

1. **Cabeza en M:** la silueta del isotipo con mandíbula. No se deforma ni gira; de perfil se ven las dos orejas.
2. **Ojos con horizonte:** base recta. Solo la rompen el susto y el KO.
3. **Oreja mordida:** a la derecha del dibujo; de espaldas pasa a la izquierda.
4. **Collar rojo `#E61E1E` con estrella verde `#43FA1A`:** su único color fijo.
5. **Cola que habla:** `?` curioso, `!` alerta, `~` tranquilo, `…` pensando, `Z` dormido.

El cuerpo es negro entero (tinta `#121317`): sin hocico, panza ni patas blancas, y sin rosa en las orejas.

## Nalay

![Misi y Nalay](nalay.png)

**Nalay**, o **Nala** en corto, es el segundo gato de la marca. Su nombre viene de *yanallay*, «ensayar» o «probar» en quechua. Se dibuja a plumón: se le acabó la tinta y solo le alcanzó para la cola.

- **Comparte con Misi:** cabeza en M, oreja mordida, collar con estrella y la cola que habla.
- **Lo suyo:** línea a mano, relleno blanco, orejas en punta, ojos de punto con base recta y bigotes que cruzan el borde.
- **Dónde va (propuesta):** Misi firma lo publicado (Suyu Misi). Nalay acompaña lo que está en prueba (Suyu Misi Lab): prototipos, devlogs, stream y merch dev.
- **Una tinta:** en prenda clara va la línea negra; en prenda negra, la línea blanca sin relleno, y se ve como un gato negro.
- **Línea fina:** para bordado o tamaños chicos, usa solo la cara y prueba una muestra antes de producir.

## Versiones de archivo

Valen para las dos mascotas.

| Archivo | Uso |
|---|---|
| `*-color` | Fondos claros y lisos |
| `*-contorno` | Fondos oscuros o de color, fotos y stickers; el borde blanco sirve de guía de troquel |
| `*-1tinta-positivo` | Una tinta negra sobre prenda clara |
| `*-1tinta-negativo` | Una tinta blanca sobre prenda negra; el gato es la tela |

## Tamaño mínimo (sugerido, por confirmar con prueba física)

- Cuerpo entero: 40 mm de alto.
- Solo la cara: 15 mm.
- Menos de 15 mm: usar el isotipo.

## Carpetas

- `marca/07-mascota/poses`: 9 poses en 4 versiones.
- `marca/07-mascota/caras`: 13 caras en 4 versiones.
- `marca/07-mascota/giros` y `colas`: giro del personaje y signos.
- `marca/07-mascota/png`: PNG con fondo transparente.
- `marca/07-mascota/nalay`: 9 poses y 14 caras de Nalay en 4 versiones, con sus PNG.
- `marca/07-mascota/personaje`: poses T, emociones, piezas y sprites de los dos.
- `fuente/mascota`: código que genera los SVG. Desde esa carpeta: `python3 exportar.py ../../marca/07-mascota` y `python3 linea.py ../../marca/07-mascota/nalay`.
