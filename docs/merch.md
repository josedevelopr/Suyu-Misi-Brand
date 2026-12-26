# Suyu Misi — merch v1.0

Documento separado de la definición general ([`definicion-de-marca.md`](definicion-de-marca.md)), a pedido de Jose el 2026-12-25. Aquí vive todo el manejo de merch; la definición general solo fija el principio de arquitectura.

## Principio
El merch vende **Suyu Misi**, no el Lab. El Lab en ropa es uniforme y señal de comunidad dev/stream, no la línea principal de venta. Core es la tirada base (1 tinta, barata de producir, usable a diario); Expresiva es drop/campaña (color, edición limitada).

## Dirección de diseño actual [corrección de Jose, 2026-12-25]
Nada de polos simples de corte regular. La base es streetwear actual: **box fit / boxy cropped, hombros caídos, mangas anchas, cuello rib grueso y tela heavyweight de 240–280 GSM** que mantiene la forma. El lenguaje gráfico sigue la misma lógica: frente sobrio con isotipo chico bordado y gráfico grande en la espalda, puff print en relieve, bordado, lavados vintage (washed) y estampado tonal. Las fotos de polo regular de la primera ronda quedan como referencia de logo, no de prenda.

## Líneas
1. **Base Core (permanente):** polo negro boxy heavyweight, frente con isotipo chico bordado y espalda con lockup apilado grande en puff; polo crema boxy cropped con isotipo bordado al frente y lockup grande en espalda; gorra negra con isotipo bordado frontal sin rótulo; crewneck boxy con isotipo bordado (quiet streetwear).
2. **Drop Expresiva (limitado):** polo charcoal lavado boxy con ilustración eléctrica grande en espalda y print vintage; polo rojo boxy con isotipo tonal en puff y lettering chico; stickers y afiches con rodillo/tiza y versiones `*-chicha`.
3. **Variaciones sutiles y casacas [pedido de Jose, 2026-12-25]:** solo el logo, en chico y con rasgos de marca repartidos en la prenda —isotipo bordado en pecho, manga, puño o entre omóplatos; estrellas del rótulo como detalle; franjas y paneles en colores chicha; tonal sobre tonal en puff o bordado; etiqueta tejida en ruedo—. Casacas en la línea: denim boxy, bomber, cortavientos color block y work jacket de canvas. El logo sutil es la versión «quiet» de la marca; el gráfico grande de espalda es la versión cartel.
4. **Lab / comunidad (no venta principal):** hoodie negro lavado oversized boxy, frente isotipo chico + LAB bordado y espalda lockup grande; pensado para stream, eventos dev y equipo. Si se vende, como pieza de comunidad, no como logo principal.

## Reglas de aplicación en ropa
- Una pieza, un nivel: Core o Expresiva, nunca mezclados.
- Isotipo solo en gorra/bordado: el rótulo no lee a ese tamaño; revisar que los ojos del gato sobrevivan el bordado en prueba física.
- Tamaños orientativos: gráfico de espalda 30–34 cm de ancho; isotipo de pecho 7–10 cm; isotipo central crewneck 12–15 cm; gorra 5–6 cm de alto. Prenda base: boxy heavyweight 240–280 GSM, hombro caído.
- Técnicas: puff print y bordado como acabados principales; serigrafía 1 tinta o DTG a color según línea; lavado vintage solo en drops.
- Verde estrella neón en tela: no asumir el HEX; elegir hilo/tinta con muestra física.
- Antes de cualquier tirada: prueba física de tamaño, contraste, técnica y lavado. Ningún mockup plano sustituye la muestra.
- Etiqueta/nuca [propuesta]: isotipo micro o compacto en nuca o manga como firma, sin competir con el frente.

## Cápsula héroe (modelos más vendidos, investigado 2026-12-25)
La evidencia de mercado manda el surtido: en tiendas de creadores el polo es el producto N.º 1 (54,6 % de ventas), el hoodie es el N.º 2 y el de mayor ganancia por unidad, y gorras/beanies son el tercer pilar; stickers funcionan como add-on y las bolsas vienen creciendo fuerte. En print-on-demand 2026 los best-sellers son polos heavyweight/premium, hoodies y crewnecks, gorras bordadas, sticker packs y totes. Para un estudio indie se suman pins esmaltados y stickers como merch coleccionable y marketing ambiental.

Cápsula de lanzamiento (6 piezas, en este orden de prioridad):
1. **Polo boxy heavyweight negro** — isotipo chico bordado al frente, lockup grande en puff en espalda. El volumen.
2. **Polo charcoal lavado boxy** — ilustración eléctrica grande en espalda, print vintage. La pieza de drop.
3. **Hoodie oversized boxy negro lavado (Lab)** — isotipo+LAB al frente, lockup en espalda. La mayor ganancia por unidad y el uniforme dev.
4. **Crewneck boxy gris bordado + gorra dad cap negra bordada** — quiet streetwear, bordado premium.
5. **Bomber negra** — pieza statement limitada, no de volumen; las casacas (denim, cortavientos, work jacket) rotan como drops.
6. **Accesorios add-on** — sticker pack troquelado, pin esmaltado gato-M, tote canvas y taza. Nunca stickers sueltos: en pack o como inserto en cada pedido.

Regla de surtido: 70 % cápsula héroe permanente, 30 % drops limitados (Expresiva, casacas, lavados). Cada drop se anuncia como cartel chicha; la cápsula se vende en Core sobrio.

## Ejemplos
**Mascotas:** aplicaciones de Misi y de Nalay (Nala) en [`merch/mascota/`](merch/mascota/): polos, gorra, pin, tote, tazas, libreta, stickers y la tira «No tocar». Reglas de uso en [`mascota.md`](mascota.md).

Ejemplos de uso en estilo realista generados con Gemini a pedido de Jose (2026-12-25): primera ronda de polo regular en ronda vigente boxy/sutil/casacas en [`merch/boxy/`](merch/boxy/) (12 piezas) y lookbook editorial con modelos estilizados en [`merch/lookbook/`](merch/lookbook/) (6 fotos, cápsula héroe, calles de Lima con afiches chicha), cada carpeta con su hoja de contacto `00-hoja-contacto.jpg` (versiones web; originales en alta con Jose/Mell), usando las piezas de referencia; el contorno de puntas sale levemente redibujado por la generación, no es el vector exacto. Son referencia de composición y estilo, no arte final de imprenta; el arte final sale del kit del repo (`marca/`) en SVG/PDF.


![Hoja de contacto boxy y sutil](merch/boxy/00-hoja-contacto.jpg)

![Lookbook cápsula héroe](merch/lookbook/00-hoja-contacto.jpg)
