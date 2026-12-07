/* Home-page hero: floating 3D pipes and fittings you can drag to spin. Falls back to the drawn picture if WebGL is unavailable. */
import { THREE, buildPart, COLORS } from './parts3d.js';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';

const host = document.querySelector('[data-hero3d]');
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function start() {
  if (!host) return;
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (e) { return; }
  const W = () => host.clientWidth, H = () => Math.max(320, Math.min(560, host.clientWidth * 0.85));
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setSize(W(), H());
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.1;
  renderer.domElement.className = 'hero-canvas';
  renderer.domElement.setAttribute('role', 'img');
  renderer.domElement.setAttribute('aria-label', '3D pipes, fittings and a valve slowly turning');

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(5, 8, 7); scene.add(key);
  const rim = new THREE.DirectionalLight(0x8fd0ff, 1.4); rim.position.set(-6, 2, -4); scene.add(rim);

  const cam = new THREE.PerspectiveCamera(32, W() / H(), 0.1, 100);
  cam.position.set(0, 1.2, 14); cam.lookAt(0, 0, 0);

  const rig = new THREE.Group(); scene.add(rig);
  const parts = [
    ['elbow', { color: COLORS.white, r: 0.7 }, [-1.6, 1.4, 0.4], 0.95],
    ['valve', { color: COLORS.grey, handle: COLORS.red, r: 0.5 }, [2.3, 1.7, -0.6], 0.95],
    ['tee', { color: COLORS.white, r: 0.55 }, [2.4, -1.6, 0.8], 0.9],
    ['pipe', { color: COLORS.blue, r: 0.55, len: 5.5 }, [-0.4, -0.2, -1.4], 1.0],
    ['compression', { r: 0.5 }, [-2.6, -2.0, 0.6], 0.85],
    ['coupling', { color: COLORS.orange, r: 0.5 }, [0.6, 2.9, -1.8], 0.7],
    ['copperelbow', {}, [-3.6, 0.4, -1.0], 0.75],
  ];
  const items = parts.map(([t, o, p, s], i) => {
    const g = buildPart(t, o); g.position.set(...p); g.scale.setScalar(s);
    g.rotation.set(Math.random() * 6, Math.random() * 6, Math.random() * 6);
    g.userData = { base: new THREE.Vector3(...p), spin: new THREE.Vector3((Math.random() - .5) * .006, (Math.random() - .5) * .008 + .003, (Math.random() - .5) * .004), phase: i * 1.3 };
    rig.add(g); return g;
  });

  host.classList.add('live');
  host.appendChild(renderer.domElement);
  const hint = host.querySelector('.hero-hint'); if (hint) hint.hidden = false;

  // drag to spin, with inertia
  let dragging = false, lx = 0, ly = 0, vx = 0.002, vy = 0;
  const el = renderer.domElement;
  el.addEventListener('pointerdown', e => { dragging = true; lx = e.clientX; ly = e.clientY; el.setPointerCapture(e.pointerId); if (hint) hint.hidden = true; });
  el.addEventListener('pointermove', e => { if (!dragging) return; vx = (e.clientX - lx) * 0.004; vy = (e.clientY - ly) * 0.003; lx = e.clientX; ly = e.clientY; });
  el.addEventListener('pointerup', () => { dragging = false; });
  el.addEventListener('pointercancel', () => { dragging = false; });
  let mx = 0, my = 0;
  window.addEventListener('pointermove', e => { mx = (e.clientX / innerWidth - .5); my = (e.clientY / innerHeight - .5); }, { passive: true });

  let visible = true, t0 = performance.now();
  new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible) loop(); }).observe(host);
  addEventListener('resize', () => { renderer.setSize(W(), H()); cam.aspect = W() / H(); cam.updateProjectionMatrix(); render(); });

  function render() { renderer.render(scene, cam); }
  function loop() {
    if (!visible) return;
    const t = (performance.now() - t0) / 1000;
    if (!reduce) {
      rig.rotation.y += vx; rig.rotation.x = THREE.MathUtils.clamp(rig.rotation.x + vy, -0.5, 0.5);
      if (!dragging) { vx += (0.0025 - vx) * 0.03; vy *= 0.92; }
      items.forEach(g => { const u = g.userData; g.rotation.x += u.spin.x; g.rotation.y += u.spin.y; g.rotation.z += u.spin.z;
        g.position.y = u.base.y + Math.sin(t * 0.9 + u.phase) * 0.18; });
      cam.position.x += (mx * 1.6 - cam.position.x) * 0.04; cam.position.y += (1.2 - my * 1.2 - cam.position.y) * 0.04; cam.lookAt(0, 0, 0);
    }
    render();
    if (!reduce) requestAnimationFrame(loop);
  }
  loop();
}
if (host) ('requestIdleCallback' in window ? requestIdleCallback(start, { timeout: 1500 }) : setTimeout(start, 300));
