# Misi y Nalay: hoja de personaje

Base para dibujar, animar y generar contenido nuevo con Misi y Nalay. La personalidad, los nombres y las versiones de imprenta están en [`mascota.md`](mascota.md).

![Movimientos](personaje/movimientos.gif)

## Poses T

![Pose T de Misi](personaje/pose-t.png)
![Pose T de Nalay](personaje/pose-t-nalay.png)

Cinco vistas: frente, tres cuartos, perfil, tres cuartos de espalda y espalda. La M y la altura no cambian en ningún giro.

**La muesca va siempre en su oreja izquierda.** De frente queda a la derecha del dibujo; de espaldas, a la izquierda. Al espejar un sprite cambia de lado: en el juego se acepta, en piezas finales se corrige.

## Construcción

![Construcción](personaje/construccion.png)

| Medida | Valor |
|---|---|
| Alto total | 1,6 cabezas |
| Cuerpo con patas | 0,6 cabezas |
| Ancho de cabeza | 0,86 de su alto |
| Diámetro del ojo | 0,4 del ancho de cabeza |
| Brazo | 0,4 cabezas; se estira en la comedia |
| Línea de Nalay | 3,5 % del ancho de cabeza |

## Emociones

![Emociones](personaje/emociones.png)

| Emoción | Fórmula | Cola |
|---|---|---|
| Ajá | Ojo abierto + boca recta | `? o ~` |
| Yo no fui | Pupila arriba y afuera + boca en o | `~` |
| Sospecha | Párpado a 45 % + sonrisa de lado | `…` |
| Tiene un plan | Un párpado caído + dientes | `~` |
| Burla | Un ojo apretado + lengua | `~` |
| Contento | Ojos en arco + risa | `!` |
| Fan | Estrellas del rótulo + risa | `!` |
| Concentrado | Párpado recto a 35 % + boca en w | `…` |
| Roche | Pupila afuera + rayado rosa | `~` |
| Llanto | Ojos cerrados + dos chorros | `…` |
| Lunes | Párpado caído a 55 % + boca recta | `~` |
| Furia | Párpados en V + boca en zigzag | `!` |
| Susto | Ojos enteros + la mandíbula cae | `!` |
| KO | Espirales o equis | `…` |
| Sueño | Ojos cerrados + boca mínima | `Z` |

Para caras nuevas, combina las piezas de `cara-por-partes`: 13 ojos y 10 bocas que comparten el mismo lienzo. Orden de capas: base de cabeza, ojos, cachetes y nariz, boca. La boca `grito` va sobre `base-cabeza-susto`.

## Movimientos

| Movimiento | Cuadros | Por segundo | Bucle | Poses clave |
|---|---|---|---|---|
| Respirar | 12 | 8 | sí | Reposo, Infla, Lleno, Parpadeo, Suelta |
| Caminar | 8 | 12 | sí | Contacto, Baja, Paso, Sube, Contacto, Baja, Paso, Sube |
| Correr | 8 | 14 | sí | Contacto, Empuje, Impulso, Vuelo, Contacto, Empuje, Impulso, Vuelo |
| Saltar | 14 | 14 | no | Reposo, Anticipa, Despega, Sube, Cima, Cae, Aplasta, Reposo |
| Zarpazo | 12 | 14 | no | Guardia, Anticipa, Garras, Golpe, Arrastre, Recupera |
| Susto | 14 | 14 | no | Reposo, Encoge, Salta, Cuelga, Cae, Aplasta, Lunes |
| Asomarse | 18 | 12 | sí | Orejas, Ojos, Llega, Mira a un lado, Mira al otro, Parpadea, Se esconde |

![Base](personaje/movimientos-base.png)
![Acción](personaje/movimientos-accion.png)
![Comedia](personaje/movimientos-comedia.png)

Son borradores: sirven para probar en el juego y como guía para el dibujo final.

- **Sprites:** `sprites/mascota` y `sprites/nalay`, cuadros de 512 px con fondo transparente. `sprites.json` trae columnas, cuadros, velocidad, bucle, pivote (0 a 1, desde arriba a la izquierda) y poses clave.
- **Piezas sueltas:** `piezas/`, de frente y de perfil. `rig.json` trae posición, pivote, orden y pieza madre.
- **Línea blanca:** en el Misi negro, cada `*-separacion` va justo debajo de su pieza y se mueve con ella. Recórtala con el torso y el collar para el acabado original; sin recorte se ve como un borde blanco, que también funciona.

## Color

| Color | Uso |
|---|---|
| Tinta `#121317` | Cuerpo y línea |
| Blanco `#FFFFFF` | Ojos, separaciones y relleno de Nalay |
| Rojo chicha `#E61E1E` | Collar y boca |
| Verde estrella `#43FA1A` | Estrella |
| Rosa `#F73F92` | Lengua y roche |
| Cian `#03CBDE` | Agua: sudor y llanto |
| Amarillo `#FDE105` | Destello y fondos |

## Generar contenido nuevo

1. Adjunta la hoja limpia: `referencia/suyu-misi-mascota-hoja-limpia-3200.png` o `suyu-misi-nalay-hoja-limpia-3200.png`.
2. Pega el texto que corresponde.
3. Agrega tu escena: acción + emoción + signo de la cola + encuadre + fondo.
4. Revisa el resultado con la lista de abajo.

**Misi**

> Misi, an original black cat mascot. Flat vector cartoon, manga humor. Large head shaped like a bold letter M: two tall rounded ears, deep V between them, wide flat cheeks. Big white half-dome eyes with a perfectly flat bottom edge, both sitting on one horizontal line, small black half-moon pupils. Tiny white nose, short white mouth line, two slanted white dashes on each cheek. Small notch bitten out of the outer edge of his left ear. Solid black body, small sack-shaped torso, thin noodle arms, stubby legs, head taller than body. Red collar with a green five-point star. Tail bends into a punctuation mark. White gap lines where limbs overlap.

**Nalay**

> Nalay, an original cat mascot hand-drawn with a black marker, companion of Misi. White fill, slightly wobbly black outline. Large head shaped like a letter M with pointed ears and a deep V between them. Tiny black half-moon dot eyes with a flat bottom edge, small mouth, two whiskers crossing each cheek. Small notch bitten out of the outer edge of his left ear. Small sack-shaped torso, thin arms, stubby legs. Solid black tail bent into a punctuation mark. Red collar with a green five-point star.

**Evitar**

> Pink inner ears, round full eyes, gradients, shading, fur texture, 3D, extra stars, notch on the other ear. Only for Misi: white muzzle, white belly, white paws.

**Revisa antes de usar**

- [ ] La cabeza es una M ancha.
- [ ] Los ojos tienen base recta (salvo susto y KO).
- [ ] La muesca está en su oreja izquierda.
- [ ] Un solo collar rojo con una estrella verde.
- [ ] La cola dice algo.

## Regenerar

Desde `fuente/mascota`, con `numpy`, `shapely`, `pillow` y `rsvg-convert`:

```bash
python3 partes.py ../../marca/07-mascota/personaje
python3 sprites.py ../../marca/07-mascota/personaje/sprites
```

`rig.py` define el esqueleto y `movs.py` cada movimiento.
