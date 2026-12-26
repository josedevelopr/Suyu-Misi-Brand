import datos from './sprites.json';

export type Nombre = keyof typeof datos;
export const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;

const cache = new Map<Nombre, HTMLImageElement>();
export function hoja(nombre: Nombre) {
  let img = cache.get(nombre);
  if (!img) {
    img = new Image();
    img.src = `/sprites/${nombre}.webp`;
    cache.set(nombre, img);
  }
  return img;
}

/** Dibuja un cuadro con el pivote (los pies) en x, y. */
export function dibujar(c: CanvasRenderingContext2D, nombre: Nombre, cuadro: number, x: number, y: number, lado: number) {
  const img = hoja(nombre);
  if (!img.complete || !img.naturalWidth) return;
  const d = datos[nombre];
  const n = d.bucle ? cuadro % d.cuadros : Math.min(cuadro, d.cuadros - 1);
  c.drawImage(
    img, (n % d.columnas) * d.lado, Math.floor(n / d.columnas) * d.lado, d.lado, d.lado,
    x - lado * d.pivote.x, y - lado * d.pivote.y, lado, lado,
  );
}

export const cuadroEn = (nombre: Nombre, segundos: number) => Math.floor(segundos * datos[nombre].fps);

/** Anima los canvas sueltos: <canvas data-sprite="correr" data-fijo="6">. */
export function animarSueltos() {
  for (const lienzo of document.querySelectorAll<HTMLCanvasElement>('canvas[data-sprite]')) {
    const nombre = lienzo.dataset.sprite as Nombre;
    const d = datos[nombre];
    const c = lienzo.getContext('2d')!;
    lienzo.width = lienzo.height = d.lado;
    const pintar = (n: number) => {
      c.clearRect(0, 0, d.lado, d.lado);
      dibujar(c, nombre, n, d.lado * d.pivote.x, d.lado * d.pivote.y, d.lado);
    };
    let id = 0;
    let previo = -1;
    const paso = (t: number) => {
      const n = cuadroEn(nombre, t / 1000);
      if (n !== previo && hoja(nombre).complete) pintar((previo = n));
      id = requestAnimationFrame(paso);
    };
    new IntersectionObserver(([e]) => {
      cancelAnimationFrame(id);
      if (!e.isIntersecting) return;
      if (quieto) hoja(nombre).decode().then(() => pintar(Number(lienzo.dataset.fijo ?? 0)));
      else id = requestAnimationFrame(paso);
    }).observe(lienzo);
  }
}
