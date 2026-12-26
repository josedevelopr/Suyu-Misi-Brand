// Copia a public/ los artes que usa la web, siempre desde marca/ y docs/.
// Si cambia la marca: npm run artes
import { cp, mkdir, readFile, writeFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const raiz = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const pub = join(raiz, 'web', 'public');
const mascota = 'marca/07-mascota';
const copiar = async (de, a) => {
  await mkdir(dirname(join(pub, a)), { recursive: true });
  await cp(join(raiz, de), join(pub, a));
};

for (const f of ['favicon.ico', 'favicon.svg', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'maskable-512.png', 'site.webmanifest'])
  await copiar(`marca/05-iconos/${f}`, f);

await copiar('marca/03-lockups/suyu-misi-lockup-chicha.svg', 'arte/lockup-chicha.svg');
await copiar('marca/02-rotulo/suyu-misi-rotulo-chicha.svg', 'arte/rotulo-chicha.svg');
await copiar(`${mascota}/poses/suyu-misi-mascota-asomado-color.svg`, 'arte/misi-asomado.svg');
await copiar(`${mascota}/nalay/poses/suyu-misi-nalay-plan-color.svg`, 'arte/nalay-plan.svg');
await copiar(`${mascota}/nalay/poses/suyu-misi-nalay-version-final-color.svg`, 'arte/nalay-version-final.svg');

for (const e of ['neutro', 'inocente', 'sospecha', 'plan', 'burla', 'feliz', 'fan', 'foco', 'roche', 'llanto', 'lunes', 'furia', 'susto', 'ko', 'sueno'])
  for (const g of ['mascota', 'nalay'])
    await copiar(`${mascota}/personaje/emociones/suyu-misi-${g}-emocion-${e}.svg`, `arte/caras/${g}-${e}.svg`);

for (const m of ['01-polo-espalda-color', '05-gorra-bordada', 'nalay-05-taza'])
  await copiar(`docs/merch/mascota/${m}.svg`, `arte/merch/${m}.svg`);

// Sprites: mismo orden de cuadros que sprites.json, reducidos y en webp.
const dir = join(raiz, mascota, 'personaje/sprites');
const hojas = JSON.parse(await readFile(join(dir, 'sprites.json'), 'utf8'));
const datos = {};
await mkdir(join(pub, 'sprites'), { recursive: true });
for (const [nombre, lado] of Object.entries({ respirar: 512, zarpazo: 512, asomarse: 384, correr: 320, saltar: 320, susto: 320 })) {
  const h = hojas[`mascota/${nombre}`];
  await sharp(join(dir, h.image))
    .resize(lado * h.columns, lado * h.rows)
    .webp({ quality: 88 })
    .toFile(join(pub, 'sprites', `${nombre}.webp`));
  datos[nombre] = { lado, columnas: h.columns, cuadros: h.frames, fps: h.fps, bucle: h.loop, pivote: h.pivot };
}
await writeFile(join(raiz, 'web/src/scripts/sprites.json'), JSON.stringify(datos, null, 1) + '\n');
