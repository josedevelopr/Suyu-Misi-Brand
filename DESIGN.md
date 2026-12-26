---
name: Suyu Misi
description: Web del estudio en nivel Expresiva, como una pared de carteles que se puede tocar.
colors:
  negro: "#000000"
  tinta: "#121317"
  blanco: "#FFFFFF"
  rojo: "#E61E1E"
  verde: "#43FA1A"
  amarillo: "#FDE105"
  cian: "#03CBDE"
  rosa: "#F73F92"
typography:
  display:
    fontFamily: "Titan One, Lexend Variable, sans-serif"
    fontWeight: 400
    lineHeight: 0.98
  body:
    fontFamily: "Lexend Variable, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.55
rounded:
  none: "0"
---

# Diseño web de Suyu Misi

Manda el [manual de identidad](docs/manual-de-identidad.md). Aquí va solo lo propio de la web. Los valores viven en `web/src/styles/global.css`.

## Overview
**Pared de carteles.** Cada sección es un cartel de un solo color, a todo el ancho y separado por un marco negro. La página se prueba antes de leerse: en la portada, Misi está junto a un botón que dice «No tocar».

## Colors
- Un color pleno por sección. Dos secciones seguidas no repiten color.
- Amarillo es el fondo de Misi y cian el de Nalay cuando aparecen juntos.
- Texto en tinta sobre amarillo, cian, rosa y blanco. Texto en blanco sobre rojo y negro, desde 18 px y peso 500.
- Verde solo en estrellas. No se usa como fondo de sección.
- Sin degradados.

## Typography
- **Titan One:** solo títulos y letreros cortos. Gruesa, redondeada y juguetona, de videojuego; contrasta con la cursiva del rótulo. Elegida por Jose el 2026-12-26. Un solo peso: no aplicar negrita.
- **Lexend:** todo lo demás. 500 en textos sobre color, 700 en botones y menú.
- El rótulo es un dibujo: nunca se escribe «Suyu Misi» en Titan One como si fuera el logo.

## Layout
- Títulos a la izquierda. Columnas desiguales 5/7 o 7/5; una sola columna desde 800 px hacia abajo.
- Margen lateral `--borde`, aire vertical `--aire`, marco `--marco`.

## Elevation & Depth
Sin sombras difusas. Solo la sombra negra sólida de la marca, y solo en botones: al presionar, el botón baja y la tapa.

## Components
- **Botón:** rojo, borde negro de 4 px, esquinas rectas. Al pasar el cursor, negro con letra amarilla.
- **Opción de cara:** blanca con borde; la elegida va en tinta.
- **Escena:** piso negro, sprites de `marca/07-mascota`, minijuego que empieza solo si la persona lo pide.

## Do's and Don'ts
- Usar los artes de `marca/` mediante `npm run artes`; no redibujar ni recolorear.
- Misi con lo publicado, Nalay con el Lab. Una mascota por escena, salvo en la sección de caras.
- Decir el estado real de cada proyecto: beta, en desarrollo, en diseño.
- Con «reducir movimiento» activo, los sprites quedan quietos.
- No poner rayos de sol detrás de las mascotas ni etiquetas pequeñas sobre los títulos.
