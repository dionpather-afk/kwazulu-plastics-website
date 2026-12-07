/* Product page: "Spin in 3D" swaps the picture for a live 3D model the customer can turn and zoom. Loaded only when clicked. */
const stage = document.querySelector('[data-stage]');
const btn = stage && stage.querySelector('[data-spin3d]');
if (btn) btn.addEventListener('click', async () => {
  btn.disabled = true; btn.textContent = 'Loading 3D…';
  let THREE, buildPart, RoomEnvironment;
  try {
    ({ THREE, buildPart } = await import('./parts3d.js'));
    ({ RoomEnvironment } = await import('./vendor/RoomEnvironment.js'));
  } catch (e) { btn.textContent = '3D not available'; return; }
  const [type, opts, view] = JSON.parse(stage.getAttribute('data-part'));
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); } catch (e) { btn.textContent = '3D not available on this device'; return; }
  const w = stage.clientWidth, h = Math.round(w * 0.75);
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); renderer.setSize(w, h);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  const scene = new THREE.Scene(); scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  const key = new THREE.DirectionalLight(0xffffff, 1.8); key.position.set(4, 8, 6); scene.add(key);
  const part = buildPart(type, opts || {}); part.rotation.set(view.rx ?? .35, view.ry ?? -.6, view.rz ?? .1); scene.add(part);
  const box = new THREE.Box3().setFromObject(part), size = box.getSize(new THREE.Vector3()).length();
  const cam = new THREE.PerspectiveCamera(30, w / h, 0.1, 200); let dist = size * 1.9; cam.position.set(0, size * 0.25, dist); cam.lookAt(0, 0, 0);
  const img = stage.querySelector('[data-stage-img]'); img.style.display = 'none';
  renderer.domElement.className = 'stage-canvas'; renderer.domElement.setAttribute('aria-label', '3D model: drag to turn, scroll or pinch to zoom');
  stage.insertBefore(renderer.domElement, btn); stage.classList.add('is-3d');
  btn.textContent = 'Drag to turn · scroll to zoom'; btn.classList.add('hint');
  let drag = false, lx = 0, ly = 0, vx = 0.01, vy = 0, pts = new Map(), pinch = 0;
  const el = renderer.domElement;
  el.addEventListener('pointerdown', e => { drag = true; lx = e.clientX; ly = e.clientY; pts.set(e.pointerId, e); el.setPointerCapture(e.pointerId); });
  el.addEventListener('pointermove', e => {
    if (pts.size === 2) { pts.set(e.pointerId, e); const [a, b] = [...pts.values()]; const d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY); if (pinch) zoom((pinch - d) * 0.01 * size * 0.1); pinch = d; return; }
    if (!drag) return; vx = (e.clientX - lx) * 0.01; vy = (e.clientY - ly) * 0.01; lx = e.clientX; ly = e.clientY; });
  const up = e => { drag = false; pts.delete(e.pointerId); pinch = 0; };
  el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  function zoom(dz) { dist = Math.min(size * 4, Math.max(size * 0.9, dist + dz)); }
  el.addEventListener('wheel', e => { e.preventDefault(); zoom(e.deltaY * 0.002 * size); }, { passive: false });
  (function loop() {
    part.rotation.y += vx; part.rotation.x += vy;
    if (!drag) { vx += (0.004 - vx) * 0.04; vy *= 0.9; }
    cam.position.set(0, dist * 0.13, dist); cam.lookAt(0, 0, 0);
    renderer.render(scene, cam); requestAnimationFrame(loop);
  })();
});
