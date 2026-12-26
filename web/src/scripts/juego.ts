import { cuadroEn, dibujar, hoja, quieto } from './sprites';

type Fase = 'espera' | 'golpe' | 'corre' | 'susto' | 'fin';
interface Cosa { tipo: 'taza' | 'pila' | 'estrella'; x: number; y: number; w: number; h: number }

const PISO = 28;
const GRAVEDAD = 2600;
const IMPULSO = 890;

export function montarJuego(escena: HTMLElement) {
  const $ = <T extends HTMLElement>(s: string) => escena.querySelector<T>(s)!;
  const lienzo = $<HTMLCanvasElement>('canvas');
  const c = lienzo.getContext('2d')!;
  const boton = $<HTMLButtonElement>('.no-tocar');
  const marcador = $('.marcador');
  const ayuda = $('.ayuda');
  const fin = $('.fin');
  const resultado = $('.fin p');
  const otra = $<HTMLButtonElement>('.fin button');

  let W = 0, H = 0;
  let fase: Fase = 'espera';
  let reloj = 0, previo = 0, id = 0;
  let zoom = 0; // 0 = Misi grande en espera, 1 = Misi en carrera
  let y = 0, vy = 0, velocidad = 0, estrellas = 0, faltan = 0;
  let cosas: Cosa[] = [];

  const mezcla = (a: number, b: number) => a + (b - a) * (1 - Math.pow(1 - zoom, 3));
  const lado = () => mezcla(Math.min(430, (H - PISO) * 1.22, W * 0.72), W < 600 ? 165 : 200);
  const gatoX = () => mezcla(W * (W < 800 ? 0.34 : 0.6), Math.max(80, W * 0.14));

  function medir() {
    const r = lienzo.getBoundingClientRect();
    const dpr = Math.min(devicePixelRatio, 2);
    W = r.width; H = r.height;
    lienzo.width = W * dpr; lienzo.height = H * dpr;
    c.setTransform(dpr, 0, 0, dpr, 0, 0);
    pintar();
  }

  function cambiar(f: Fase) { fase = f; reloj = 0; }

  function empezar() {
    for (const n of ['correr', 'saltar', 'susto'] as const) hoja(n);
    cosas = []; y = vy = estrellas = 0; faltan = 1.4;
    velocidad = W < 600 ? 270 : 400;
    boton.hidden = true; fin.hidden = true;
    marcador.hidden = ayuda.hidden = false;
    marcador.textContent = 'Estrellas: 0';
    lienzo.tabIndex = 0;
    lienzo.focus({ preventScroll: true });
    cambiar('golpe');
    arrancar();
  }

  function terminar() {
    let record = estrellas;
    try {
      record = Math.max(estrellas, Number(localStorage.getItem('misi-record')) || 0);
      localStorage.setItem('misi-record', String(record));
    } catch { /* sin almacenamiento: no hay récord */ }
    resultado.textContent = `Estrellas: ${estrellas}. Tu récord: ${record}.`;
    marcador.hidden = ayuda.hidden = true;
    fin.hidden = false;
    otra.focus({ preventScroll: true });
    cambiar('fin');
  }

  function saltar() {
    if (fase === 'corre' && y === 0) vy = IMPULSO;
  }

  function crear() {
    const alta = Math.random() < 0.4;
    cosas.push({ tipo: alta ? 'pila' : 'taza', x: W + 60, y: 0, w: alta ? 46 : 44, h: alta ? 58 : 42 });
    if (Math.random() < 0.75) cosas.push({ tipo: 'estrella', x: W + 60 + velocidad * (Math.random() < 0.5 ? 0 : 0.62), y: 165, w: 38, h: 38 });
    faltan = 1.15 + Math.random() * 0.9;
  }

  function mover(dt: number) {
    reloj += dt;
    if (fase === 'golpe') {
      zoom = Math.min(1, zoom + dt * 2.2);
      if (reloj > 0.65) { zoom = 1; cambiar('corre'); }
      return;
    }
    if (fase === 'susto') {
      if (reloj > 1) terminar();
      return;
    }
    if (fase !== 'corre') return;

    velocidad = Math.min(velocidad + dt * 9, W < 600 ? 460 : 780);
    if (vy || y) { y += vy * dt; vy -= GRAVEDAD * dt; if (y <= 0) y = vy = 0; }
    if ((faltan -= dt) <= 0) crear();

    const x = gatoX();
    cosas = cosas.filter((o) => {
      o.x -= velocidad * dt;
      const toca = Math.abs(o.x - x) < o.w / 2 + 20 && y < o.y + o.h - 8 && y + 135 > o.y;
      if (toca && o.tipo === 'estrella') {
        marcador.textContent = `Estrellas: ${++estrellas}`;
        return false;
      }
      if (toca) { y = vy = 0; cambiar('susto'); }
      return o.x > -80;
    });
  }

  function trazo(relleno: string) {
    c.fillStyle = relleno; c.strokeStyle = '#121317'; c.lineWidth = 4; c.lineJoin = 'round';
    c.fill(); c.stroke();
  }
  function estrella(x: number, yy: number, r: number) {
    c.beginPath();
    for (let i = 0; i < 10; i++) {
      const a = -Math.PI / 2 + (i * Math.PI) / 5, q = i % 2 ? r * 0.45 : r;
      c.lineTo(x + Math.cos(a) * q, yy + Math.sin(a) * q);
    }
    c.closePath();
  }

  function pintarCosa(o: Cosa, piso: number) {
    const b = piso - o.y;
    if (o.tipo === 'estrella') { estrella(o.x, b - o.h / 2, o.h / 2); trazo('#43FA1A'); return; }
    if (o.tipo === 'taza') {
      c.beginPath(); c.arc(o.x + 20, b - 22, 11, -Math.PI / 2, Math.PI / 2); c.lineWidth = 6; c.strokeStyle = '#121317'; c.stroke();
      c.beginPath(); c.roundRect(o.x - 20, b - o.h, 40, o.h - 2, 6); trazo('#03CBDE');
      estrella(o.x, b - o.h / 2, 9); c.fillStyle = '#fff'; c.fill();
      return;
    }
    for (let i = 0; i < 5; i++) {
      c.beginPath(); c.rect(o.x - 23 + (i % 2) * 4, b - 12 * (i + 1) + 1, 42, 11); trazo('#fff');
    }
  }

  function pintar() {
    const piso = H - PISO;
    c.clearRect(0, 0, W, H);
    c.fillStyle = '#000'; c.fillRect(0, piso, W, PISO);
    c.fillStyle = '#FDE105';
    const corrido = fase === 'corre' ? (performance.now() / 1000 * velocidad) % 120 : 0;
    if (fase !== 'espera') for (let x = -corrido; x < W; x += 120) c.fillRect(x, piso + 12, 56, 5);
    for (const o of cosas) pintarCosa(o, piso);

    const x = gatoX(), l = lado(), s = quieto && fase === 'espera' ? 0 : reloj;
    if (fase === 'golpe') dibujar(c, 'zarpazo', cuadroEn('zarpazo', s) + 2, x, piso, l);
    else if (fase === 'corre' && y > 0) dibujar(c, 'saltar', vy > 300 ? 5 : vy > -300 ? 7 : 9, x, piso - y, l);
    else if (fase === 'corre') dibujar(c, 'correr', cuadroEn('correr', s), x, piso, l);
    else if (fase === 'susto' || fase === 'fin') dibujar(c, 'susto', fase === 'fin' ? 13 : cuadroEn('susto', s), x, piso, l);
    else dibujar(c, 'respirar', cuadroEn('respirar', s), x, piso, l);
  }

  function paso(t: number) {
    const dt = Math.min(0.034, (t - previo) / 1000);
    previo = t;
    mover(dt);
    pintar();
    id = requestAnimationFrame(paso);
  }
  function arrancar() { cancelAnimationFrame(id); previo = performance.now(); id = requestAnimationFrame(paso); }

  boton.addEventListener('click', empezar);
  otra.addEventListener('click', empezar);
  lienzo.addEventListener('pointerdown', saltar);
  addEventListener('keydown', (e) => {
    if (fase !== 'corre' || document.activeElement !== lienzo) return;
    if (e.code === 'Space' || e.code === 'ArrowUp') { e.preventDefault(); if (!e.repeat) saltar(); }
    if (e.code === 'Escape') terminar();
  });
  new ResizeObserver(medir).observe(escena);
  hoja('zarpazo');
  hoja('respirar').decode().then(pintar);
  // Fuera de pantalla no corre: el juego queda en pausa.
  new IntersectionObserver(([e]) => {
    if (e.isIntersecting && !(quieto && fase === 'espera')) arrancar();
    else cancelAnimationFrame(id);
  }, { threshold: 0.15 }).observe(escena);
}
