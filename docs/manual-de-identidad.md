# Suyu Misi: manual de identidad

![Lámina de marca](presentacion.png)

Documentos hermanos: [definición de marca](definicion-de-marca.md) (quiénes somos, actividad, tono), [merch](merch.md) (líneas, cápsula héroe y lookbook), [mascotas](mascota.md) (Misi y Nalay) y [hoja de personaje](personaje.md) (poses, emociones y movimientos). Este manual manda en el sistema visual.

## 1. Esencia

**Suyu Misi** es un estudio independiente de videojuegos y aplicaciones con base en Lima, Perú. Su identidad combina la limpieza de un estudio indie moderno con el oficio manual y el carácter popular de la gráfica chicha peruana.

**Idea del logo:** la M de *Misi* es un gato que se asoma desde un destello.

## 2. Dos niveles

| | Core | Expresiva |
|---|---|---|
| Registro | Blanco o negro sólido, sin sombras ni contornos | Color plano chicha, sombra negra sólida, ilustración, rodillo o tiza |
| Carácter | Técnico, limpio y sobrio | Cercano, lúdico y vibrante |
| Uso | Inicio de juego, tiendas, apps, documentación | Web del estudio, tráilers, afiches, stickers, redes, merch |

Core es la versión por defecto. No mezcles los dos niveles en un mismo lockup.

## 3. El sistema

### Isotipo
- Destello de **16 puntas**: 8 largas y 8 cortas, alternadas.
- **Core:** puntas suaves. **Chicha:** puntas afiladas en el color y contorno negro parejo.
- **Ojos:** en el isotipo y el compacto, el negativo es la inversión exacta del positivo. El gato solo y el micro llevan pupila en ambos modos.

### Cortes por tamaño

| Tamaño del símbolo | Archivo |
|---|---|
| 48 px o más | `suyu-misi-isotipo-*` |
| De 32 a 47 px | `suyu-misi-compacto-*` |
| De 20 a 31 px | `suyu-misi-gato-*` |
| 16 px | `suyu-misi-micro-*` |

El compacto simplifica el destello a 8 puntas y agranda el gato para que los ojos se lean. No lo uses en tamaños mayores.

### Rótulo
- **Suyu** arriba y **MISI** abajo, con dos estrellas de cinco puntas.
- **Core:** tinta plana. **Chicha:** rojo plano, sombra negra y estrellas verdes.
- Es un dibujo, no una fuente: no lo reescribas.

### Lockups
- **Horizontal (principal):** web, cabeceras, Steam, itch.io.
- **Apilado:** inicio de juego, formatos verticales o cuadrados, empaques.
- **Isotipo solo:** avatares, iconos y sellos.
- **Rótulo solo:** cuando el isotipo ya aparece en la misma pieza.

### Afiches y banners (regla 1:2)
Un tercio para el isotipo como sello y dos tercios para el nombre o el mensaje, para que no compitan en peso.

## 4. Espacio libre y tamaño mínimo

**Espacio libre:** el ancho de una estrella del rótulo por cada lado. Los rótulos y lockups Core y los de Lab ya lo incluyen; el isotipo y las versiones chicha no.

| Pieza | Ancho mínimo |
|---|---|
| Lockup horizontal | 130 px o 33 mm |
| Lockup apilado | 90 px o 23 mm |
| Lab horizontal | 180 px o 45 mm |
| Lab apilado | 120 px o 30 mm |
| Avatar de Lab | 80 px |

Por debajo de esas medidas, usa solo el símbolo. Son mínimos recomendados: haz una prueba de imprenta antes de una tirada grande.

## 5. Color

| Color | HEX | RGB | Texto encima |
|---|---|---|---|
| Negro | `#000000` | 0, 0, 0 | blanco |
| Blanco | `#FFFFFF` | 255, 255, 255 | negro |
| Rojo chicha | `#E61E1E` | 230, 30, 30 | blanco o negro, en tamaño grande |
| Verde estrella | `#43FA1A` | 67, 250, 26 | negro |
| Amarillo chispa | `#FDE105` | 253, 225, 5 | negro |
| Cian | `#03CBDE` | 3, 203, 222 | negro |
| Rosa | `#F73F92` | 247, 63, 146 | negro |
| Tinta (solo el gato chicha y las mascotas) | `#121317` | 18, 19, 23 | blanco |

El verde neón no se reproduce en CMYK: pide una tinta directa fluorescente y elígela con un muestrario físico.

## 6. Suyu Misi Lab
- Es la misma marca con un descriptor, no un logo aparte.
- «LAB» va siempre fuera del rótulo, en letra recta, separado por una línea en los lockups.
- Úsalo en prototipos, herramientas, repos y documentación. Los juegos y apps publicados llevan **Suyu Misi**, sin Lab.

## 7. Tipografía de apoyo (propuesta)
**Lexend** para títulos y textos, **JetBrains Mono** para código e interfaz. Confirma sus licencias al descargarlas.

En la web del estudio los títulos van en **Titan One** y los textos en Lexend; las dos tienen licencia SIL Open Font License 1.1. Reglas de la web: [`DESIGN.md`](../DESIGN.md).

## 8. Versión expresiva
- **Chicha:** `*-chicha` en las carpetas 01, 02 y 03. Antes de un corte de vinilo, une las formas de la sombra.
- **Rodillo y tiza:** `06-expresiva/`, en PNG transparente de 2048 px. Úsalas grandes para que se vea la textura.
- **Ilustración eléctrica:** arte de campaña dibujado a mano, con proporciones propias. No sustituye al isotipo.

### Mascotas

![Misi y Nalay](nalay.png)

| | Misi | Nalay (Nala) |
|---|---|---|
| Nombre | *Misi*: «gato» en quechua | De *yanallay*: «ensayar» o «probar» en quechua |
| Trazo | Negro entero, plano | Línea a plumón, relleno blanco y cola negra |
| Acompaña (propuesta) | Suyu Misi: lo publicado | Suyu Misi Lab: lo que está en prueba |
| Archivos | `marca/07-mascota` | `marca/07-mascota/nalay` |

- Los dos comparten la cabeza en M, la oreja mordida, el collar rojo con estrella verde y la cola que habla.
- No sustituyen al isotipo ni van dentro de un lockup.

## 9. Evita
- Deformar, rotar o recolorear el logo.
- Añadir brillos, degradados o biseles.
- Usar el destello de 16 puntas por debajo de 48 px, o cualquier destello por debajo de 32 px.
- Mezclar en una pieza el isotipo y el compacto, o versiones anteriores del logo.
- Colocar el logo sobre fotos recargadas sin una zona lisa.

## 10. Iconos web
Copia a la raíz del sitio los PNG, `favicon.ico` y `site.webmanifest` de `marca/05-iconos/`, y pega `head.html` dentro de `<head>`.

## 11. Nombres de archivo
`suyu-misi-<pieza>-<variante>[-<ancho en px>].<ext>`, en minúsculas y sin tildes. Ejemplo: `suyu-misi-lockup-horizontal-negativo-800.png`. Las mascotas usan `suyu-misi-mascota-*` para Misi y `suyu-misi-nalay-*` para Nalay. En `05-iconos/` se respetan los nombres que esperan navegadores y tiendas.

## 12. Pendiente
- Confirmar la tipografía de apoyo.
- Animación de 2 segundos para el inicio de juego.
