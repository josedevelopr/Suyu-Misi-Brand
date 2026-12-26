# Suyu Misi: identidad de marca

Logo, variantes e iconos oficiales de **Suyu Misi**, estudio independiente de videojuegos y aplicaciones de Lima, Perú.

![Lámina de marca](docs/presentacion.png)

## Qué archivo usar

| Necesito | Carpeta |
|---|---|
| Símbolo solo | [`marca/01-isotipo`](marca/01-isotipo) |
| Nombre solo | [`marca/02-rotulo`](marca/02-rotulo) |
| Símbolo y nombre (uso principal) | [`marca/03-lockups`](marca/03-lockups) |
| Suyu Misi Lab | [`marca/04-lab`](marca/04-lab) |
| Favicon, icono de app y avatar | [`marca/05-iconos`](marca/05-iconos) |
| Afiches, stickers y redes | [`marca/06-expresiva`](marca/06-expresiva) y los archivos `*-chicha` |
| Mascota Misi | [`marca/07-mascota`](marca/07-mascota) |
| Mascota Nalay (Nala) | [`marca/07-mascota/nalay`](marca/07-mascota/nalay) |
| Poses T, emociones, sprites y piezas para animar | [`marca/07-mascota/personaje`](marca/07-mascota/personaje) |

- `positivo`: negro, para fondos claros. `negativo`: blanco, para fondos oscuros.
- SVG para pantalla, PDF para imprenta, PNG si no se acepta vector.

Tamaños mínimos, colores y reglas: [manual de identidad](docs/manual-de-identidad.md).

## Mascotas

![Misi y Nalay](docs/nalay.png)

**Misi** es el gato del logo con cuerpo. **Nalay** (Nala) es el segundo gato; su nombre viene de *yanallay*, «ensayar» o «probar» en quechua. Quiénes son: [mascotas](docs/mascota.md). Cómo dibujarlos y animarlos: [hoja de personaje](docs/personaje.md).

## Estructura

```
marca/    archivos finales, listos para usar
docs/     manual de identidad, mascotas y lámina general
fuente/   geometría, artes originales y scripts que generan marca/
web/      sitio del estudio (Astro); sus reglas están en DESIGN.md
```

## Regenerar

No edites `marca/` a mano: cambia `fuente/` y vuelve a generar. Necesitas Python 3 y `rsvg-convert` (`brew install librsvg`).

```bash
python3 fuente/generar_kit.py   # carpetas 01 a 05
python3 fuente/lamina.py        # docs/presentacion.html
```

Las texturas necesitan además las dependencias de Python:

```bash
python3 -m venv .venv && .venv/bin/pip install -r fuente/requirements.txt
.venv/bin/python fuente/texturas.py   # rodillo y tiza, carpeta 06
```

Las mascotas tienen su propio código en `fuente/mascota`; los pasos están en [mascotas](docs/mascota.md) y [hoja de personaje](docs/personaje.md).

`docs/presentacion.png` es una captura de `presentacion.html` a 1420 px de ancho. `fuente/vectorizar_rotulo.py` solo hace falta si cambia el dibujo del rótulo. La ilustración eléctrica es un arte original y no se genera.
