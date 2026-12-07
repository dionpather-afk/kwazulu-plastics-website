/* KwaZulu Plastics — 3D pipe & fitting models (three.js). Used by the home-page hero and to render product pictures.
   Every part is built from simple shapes in code: no downloaded models, no licences to worry about. */
import * as THREE from './vendor/three.module.min.js';

export { THREE };

export const COLORS = {
  white: 0xf2f4f7, grey: 0x8e98a6, darkgrey: 0x4d5663, black: 0x23272e, blue: 0x1689d8,
  navy: 0x0b3d75, red: 0xd93b3b, orange: 0xe8792b, brown: 0x9a5a34, copper: 0xc46f3e, brass: 0xc9a43a, green: 0x2f8a4c,
};

export function plastic(color, opts = {}) {
  return new THREE.MeshPhysicalMaterial(Object.assign({ color, roughness: 0.38, metalness: 0, clearcoat: 0.55, clearcoatRoughness: 0.25 }, opts));
}
export function metal(color) { return new THREE.MeshPhysicalMaterial({ color, roughness: 0.28, metalness: 1, clearcoat: 0.3 }); }
const holeMat = () => new THREE.MeshStandardMaterial({ color: 0x0b0f14, roughness: 1 });

/* Hollow tube along Y, centred: outer radius r, wall t, length h (lathe of a rectangle). */
export function tube(r, t, h, mat, seg = 64) {
  const pts = [new THREE.Vector2(r - t, -h / 2), new THREE.Vector2(r, -h / 2), new THREE.Vector2(r, h / 2), new THREE.Vector2(r - t, h / 2), new THREE.Vector2(r - t, -h / 2)];
  const m = new THREE.Mesh(new THREE.LatheGeometry(pts, seg), mat);
  m.castShadow = m.receiveShadow = true;
  return m;
}
/* A pipe end with a socket (slightly wider collar), pointing up +Y. */
function socket(r, t, len, mat) {
  const g = new THREE.Group();
  g.add(tube(r * 1.16, t * 1.3, len, mat));
  const inner = new THREE.Mesh(new THREE.CircleGeometry(r * 0.98, 48), holeMat());
  inner.rotation.x = -Math.PI / 2; inner.position.y = len / 2 - r * 0.6; g.add(inner);
  return g;
}
function bend(R, r, angle, mat, seg = 64) {
  const m = new THREE.Mesh(new THREE.TorusGeometry(R, r, 32, seg, angle), mat);
  m.castShadow = m.receiveShadow = true; return m;
}
function along(curve, r, mat, seg = 120) {
  const m = new THREE.Mesh(new THREE.TubeGeometry(curve, seg, r, 40, false), mat);
  m.castShadow = m.receiveShadow = true; return m;
}
function endHole(r, pos, dir) {
  const d = new THREE.Mesh(new THREE.CircleGeometry(r, 48), holeMat());
  d.position.copy(pos); d.lookAt(pos.clone().add(dir)); return d;
}

/* ------------------------------------------------------------------ parts */
const P = {};

P.pipe = (o) => {           // a straight length, lying along X
  const g = new THREE.Group(), r = o.r || 0.5, len = o.len || 5, mat = plastic(o.color ?? COLORS.white);
  const t = tube(r, r * 0.12, len, mat); t.rotation.z = Math.PI / 2; g.add(t);
  if (o.stripe) g.add(stripe(r, len, o.stripe));
  if (o.socket !== false) { const s = socket(r, r * 0.12, r * 1.4, mat); s.rotation.z = -Math.PI / 2; s.position.x = len / 2; g.add(s); }
  if (o.slots) g.add(slots(r, len * 0.8, o.slots));
  return g;
};
function stripe(r, len, color) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(len * 0.98, r * 0.09, r * 0.25), plastic(color));
  m.position.y = r * 1.0; return m;
}
function slots(r, len, rows) {
  const g = new THREE.Group(), mat = holeMat(), n = Math.round(len / (r * 0.55));
  for (let k = 0; k < rows; k++) {
    const a = (k / rows) * Math.PI * 2;
    for (let i = 0; i < n; i++) {
      const s = new THREE.Mesh(new THREE.BoxGeometry(r * 0.08, r * 0.05, r * 0.55), mat);
      const x = -len / 2 + (i + 0.5) * (len / n);
      s.position.set(x, Math.cos(a) * r * 1.0, Math.sin(a) * r * 1.0); s.rotation.x = a; g.add(s);
    }
  }
  return g;
}
P.corrugated = (o) => {       // slotted sub-soil drain: ribbed pipe with slots
  const g = new THREE.Group(), r = o.r || 0.6, len = o.len || 5, mat = plastic(o.color ?? COLORS.black, { roughness: 0.6, clearcoat: 0.2 });
  const core = tube(r * 0.93, r * 0.1, len, mat); core.rotation.z = Math.PI / 2; g.add(core);
  const n = Math.round(len / (r * 0.32));
  for (let i = 0; i < n; i++) { const rib = new THREE.Mesh(new THREE.TorusGeometry(r * 0.96, r * 0.07, 12, 48), mat); rib.rotation.y = Math.PI / 2; rib.position.x = -len / 2 + (i + 0.5) * len / n; rib.castShadow = true; g.add(rib); }
  g.add(slots(r * 0.96, len * 0.95, 4));
  g.add(endHole(r * 0.82, new THREE.Vector3(len / 2 + 0.01, 0, 0), new THREE.Vector3(1, 0, 0)));
  return g;
};
P.elbow = (o) => {            // bend (90° by default) with a socket on each end
  const g = new THREE.Group(), r = o.r || 0.5, R = o.R || r * 1.6, ang = o.angle || Math.PI / 2, mat = plastic(o.color ?? COLORS.white);
  const L = o.sock ?? r * 1.5;
  g.add(bend(R, r, ang, mat));
  const s1 = socket(r, r * 0.12, L, mat); s1.rotation.z = Math.PI; s1.position.set(R, -L / 2, 0); g.add(s1);
  const s2 = socket(r, r * 0.12, L, mat); s2.rotation.z = ang;
  s2.position.set(R * Math.cos(ang) - Math.sin(ang) * L / 2, R * Math.sin(ang) + Math.cos(ang) * L / 2, 0); g.add(s2);
  return g;
};
P.longbend = (o) => P.elbow(Object.assign({ R: (o.r || 0.5) * 6 }, o));
P.tee = (o) => {
  const g = new THREE.Group(), r = o.r || 0.5, mat = plastic(o.color ?? COLORS.white), L = r * 2.4;
  const run = tube(r * 1.16, r * 0.15, L * 2, mat); run.rotation.z = Math.PI / 2; g.add(run);
  const br = tube(r * 1.16, r * 0.15, L, mat); br.position.y = L / 2; g.add(br);
  g.add(endHole(r * 0.98, new THREE.Vector3(L + 0.01, 0, 0), new THREE.Vector3(1, 0, 0)));
  g.add(endHole(r * 0.98, new THREE.Vector3(-L - 0.01, 0, 0), new THREE.Vector3(-1, 0, 0)));
  g.add(endHole(r * 0.98, new THREE.Vector3(0, L + 0.01, 0), new THREE.Vector3(0, 1, 0)));
  const hub = new THREE.Mesh(new THREE.SphereGeometry(r * 1.17, 48, 24), mat); hub.castShadow = true; g.add(hub);
  return g;
};
P.coupling = (o) => {
  const g = new THREE.Group(), r = o.r || 0.5, mat = plastic(o.color ?? COLORS.white);
  const c = tube(r * 1.2, r * 0.2, r * 3.2, mat); c.rotation.z = Math.PI / 2; g.add(c);
  const band = tube(r * 1.27, r * 0.07, r * 0.4, mat); band.rotation.z = Math.PI / 2; g.add(band);
  return g;
};
P.compression = (o) => {      // poly compression coupling: two nuts and a body
  const g = new THREE.Group(), r = o.r || 0.45, body = plastic(o.color ?? COLORS.black, { roughness: 0.5 }), nut = plastic(o.nut ?? COLORS.blue);
  const b = tube(r * 1.25, r * 0.3, r * 3, body); b.rotation.z = Math.PI / 2; g.add(b);
  for (const s of [-1, 1]) {
    const n = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.6, r * 1.6, r * 1.3, 8), nut); n.rotation.z = Math.PI / 2; n.position.x = s * r * 1.9; n.castShadow = true; g.add(n);
    const p = tube(r, r * 0.12, r * 2.2, plastic(COLORS.black)); p.rotation.z = Math.PI / 2; p.position.x = s * r * 3.4; g.add(p);
    g.add(endHole(r * 0.86, new THREE.Vector3(s * (r * 4.5 + 0.01), 0, 0), new THREE.Vector3(s, 0, 0)));
  }
  return g;
};
P.valve = (o) => {
  const g = new THREE.Group(), r = o.r || 0.45, mat = plastic(o.color ?? COLORS.grey), hmat = plastic(o.handle ?? COLORS.red);
  const body = new THREE.Mesh(new THREE.SphereGeometry(r * 1.7, 48, 32), mat); body.scale.set(1.25, 1, 1); body.castShadow = true; g.add(body);
  for (const s of [-1, 1]) {
    const so = tube(r * 1.25, r * 0.2, r * 2, mat); so.rotation.z = Math.PI / 2; so.position.x = s * r * 2.6; g.add(so);
    const nut = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.45, r * 1.45, r * 0.7, 8), mat); nut.rotation.z = Math.PI / 2; nut.position.x = s * r * 2.0; g.add(nut);
    g.add(endHole(r * 1.0, new THREE.Vector3(s * (r * 3.6 + 0.01), 0, 0), new THREE.Vector3(s, 0, 0)));
  }
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.35, r * 0.35, r * 1.2, 24), mat); stem.position.y = r * 2.0; g.add(stem);
  const lever = new THREE.Mesh(new THREE.BoxGeometry(r * 4.2, r * 0.45, r * 0.9), hmat); lever.position.set(r * 1.2, r * 2.7, 0); lever.castShadow = true; g.add(lever);
  return g;
};
P.adaptor = (o) => {          // BSP threaded adaptor: socket + hex + thread
  const g = new THREE.Group(), r = o.r || 0.45, mat = plastic(o.color ?? COLORS.white);
  const s = tube(r * 1.2, r * 0.2, r * 2, mat); s.rotation.z = Math.PI / 2; s.position.x = -r * 1.6; g.add(s);
  g.add(endHole(r, new THREE.Vector3(-r * 2.6 - 0.01, 0, 0), new THREE.Vector3(-1, 0, 0)));
  const hex = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.55, r * 1.55, r * 0.9, 6), mat); hex.rotation.z = Math.PI / 2; hex.castShadow = true; g.add(hex);
  for (let i = 0; i < 7; i++) { const th = new THREE.Mesh(new THREE.TorusGeometry(r * 0.95, r * 0.09, 10, 40), mat); th.rotation.y = Math.PI / 2; th.position.x = r * 0.7 + i * r * 0.26; g.add(th); }
  const core = tube(r * 0.95, r * 0.2, r * 1.9, mat); core.rotation.z = Math.PI / 2; core.position.x = r * 1.45; g.add(core);
  g.add(endHole(r * 0.72, new THREE.Vector3(r * 2.41, 0, 0), new THREE.Vector3(1, 0, 0)));
  return g;
};
P.saddle = (o) => {
  const g = new THREE.Group(), r = o.r || 0.7, mat = plastic(o.color ?? COLORS.black, { roughness: 0.5 }), acc = plastic(o.nut ?? COLORS.blue);
  const pipe = tube(r, r * 0.1, r * 5, plastic(COLORS.black, { roughness: 0.6 })); pipe.rotation.z = Math.PI / 2; g.add(pipe);
  for (const s of [-1, 1]) { const half = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.12, r * 1.12, r * 1.6, 48, 1, true, s > 0 ? 0 : Math.PI, Math.PI), mat); half.rotation.z = Math.PI / 2; half.material.side = THREE.DoubleSide; g.add(half); }
  for (const z of [-1, 1]) for (const x of [-1, 1]) { const bolt = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.1, r * 0.1, r * 2.5, 12), metal(0xcfd5dc)); bolt.position.set(x * r * 0.55, 0, z * r * 1.2); g.add(bolt);
    const nt = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.18, r * 0.18, r * 0.15, 6), metal(0xcfd5dc)); nt.position.set(x * r * 0.55, r * 1.2, z * r * 1.2); g.add(nt); }
  const pad = new THREE.Mesh(new THREE.BoxGeometry(r * 1.6, r * 0.25, r * 2.7), mat); pad.position.y = r * 1.08; pad.castShadow = true; g.add(pad);
  const out = tube(r * 0.5, r * 0.12, r * 1.4, mat); out.position.y = r * 1.6; g.add(out);
  const nut = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.75, r * 0.75, r * 0.6, 8), acc); nut.position.y = r * 2.3; g.add(nut);
  return g;
};
P.clamp = (o) => {            // cascade / hose clamp
  const g = new THREE.Group(), r = o.r || 0.7, m = metal(0xcfd5dc);
  const band = new THREE.Mesh(new THREE.TorusGeometry(r, r * 0.06, 8, 80), m); band.scale.set(1, 1, 3); band.castShadow = true; g.add(band);
  const house = new THREE.Mesh(new THREE.BoxGeometry(r * 0.6, r * 0.35, r * 0.45), m); house.position.y = r * 1.1; g.add(house);
  const screw = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.1, r * 0.1, r * 0.9, 16), metal(0xb0b7c0)); screw.rotation.z = Math.PI / 2; screw.position.y = r * 1.1; g.add(screw);
  const hx = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.17, r * 0.17, r * 0.15, 6), metal(0xb0b7c0)); hx.rotation.z = Math.PI / 2; hx.position.set(r * 0.5, r * 1.1, 0); g.add(hx);
  g.rotation.y = 0.6;
  return g;
};
P.rods = (o) => {
  const g = new THREE.Group(), mat = plastic(o.color ?? COLORS.grey);
  for (let i = 0; i < 9; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 6, 16), mat); c.rotation.z = Math.PI / 2 + (i - 4) * 0.012; c.position.set((i % 3) * 0.06, (i % 3) * 0.12 - 0.1, (Math.floor(i / 3) - 1) * 0.14); c.castShadow = true; g.add(c); }
  return g;
};
P.coil = (o) => {             // HDPE / LDPE roll
  const g = new THREE.Group(), r = o.r || 0.22, turns = 6, R = 2.0, mat = plastic(o.color ?? COLORS.black, { roughness: 0.45 });
  const pts = []; for (let i = 0; i <= turns * 80; i++) { const a = (i / 80) * Math.PI * 2; pts.push(new THREE.Vector3(Math.cos(a) * R, (i / (turns * 80)) * turns * r * 2.05, Math.sin(a) * R)); }
  g.add(along(new THREE.CatmullRomCurve3(pts), r, mat, turns * 90));
  if (o.stripe) { const p2 = pts.map(p => new THREE.Vector3(p.x * 1.0, p.y + r * 0.92, p.z * 1.0)); g.add(along(new THREE.CatmullRomCurve3(p2), r * 0.12, plastic(o.stripe), turns * 90)); }
  g.position.y = -turns * r; return g;
};
P.offset = (o) => {
  const g = new THREE.Group(), r = o.r || 0.5, mat = plastic(o.color ?? COLORS.white);
  const c = new THREE.CubicBezierCurve3(new THREE.Vector3(0, 2.2, 0), new THREE.Vector3(0, 0.6, 0), new THREE.Vector3(1.6, 0.4, 0), new THREE.Vector3(1.6, -1.2, 0));
  g.add(along(c, r, mat));
  const s = socket(r, r * 0.12, r * 1.4, mat); s.position.set(0, 2.2 + r * 0.6, 0); g.add(s);
  g.position.x = -0.8; return g;
};
P.shoe = (o) => {
  const g = new THREE.Group(), r = o.r || 0.5, mat = plastic(o.color ?? COLORS.white);
  const c = new THREE.QuadraticBezierCurve3(new THREE.Vector3(0, 1.8, 0), new THREE.Vector3(0, 0, 0), new THREE.Vector3(1.4, -0.3, 0));
  g.add(along(c, r, mat));
  const lip = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.05, r * 1.45, r * 0.9, 48, 1, true), mat); lip.material.side = THREE.DoubleSide;
  lip.rotation.z = Math.PI / 2 + 0.2; lip.position.set(1.55, -0.33, 0); g.add(lip);
  const s = socket(r, r * 0.12, r * 1.4, mat); s.position.set(0, 1.8 + r * 0.6, 0); g.add(s);
  g.position.x = -0.6; return g;
};
P.head = (o) => {             // rainwater head
  const g = new THREE.Group(), mat = plastic(o.color ?? COLORS.white);
  const sh = new THREE.Shape(); sh.moveTo(-1.4, 1); sh.lineTo(1.4, 1); sh.lineTo(0.6, -0.6); sh.lineTo(-0.6, -0.6); sh.closePath();
  const box = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 1.2, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04 }), mat); box.position.z = -0.6; box.castShadow = true; g.add(box);
  const open = new THREE.Mesh(new THREE.PlaneGeometry(2.5, 1.0), holeMat()); open.rotation.x = -Math.PI / 2; open.position.y = 1.05; g.add(open);
  const out = tube(0.42, 0.06, 1.4, mat); out.position.y = -1.3; g.add(out);
  return g;
};
P.spreader = (o) => {
  const g = new THREE.Group(), r = o.r || 0.45, mat = plastic(o.color ?? COLORS.white);
  const c = new THREE.QuadraticBezierCurve3(new THREE.Vector3(0, 1.6, 0), new THREE.Vector3(0, 0, 0), new THREE.Vector3(1.0, -0.1, 0));
  g.add(along(c, r, mat));
  const fan = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.18, 2.2), mat); fan.position.set(1.7, -0.15, 0); fan.castShadow = true; g.add(fan);
  for (let i = -3; i <= 3; i++) { const h = new THREE.Mesh(new THREE.CircleGeometry(0.1, 16), holeMat()); h.rotation.x = Math.PI / 2; h.position.set(1.7 + (i % 2) * 0.3, -0.25, i * 0.28); g.add(h); }
  g.position.x = -0.8; return g;
};
P.downpipe = (o) => { const g = P.pipe(Object.assign({ len: 5, r: 0.5 }, o)); g.rotation.z = 0.35; return g; };
P.screen = (o) => P.pipe(Object.assign({ slots: 6, color: COLORS.blue, r: 0.7, len: 4.6 }, o));
P.tank = (o) => {
  const g = new THREE.Group(), mat = plastic(o.color ?? COLORS.green, { roughness: 0.55, clearcoat: 0.2 });
  const body = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 3.4, 64), mat); body.castShadow = true; g.add(body);
  for (let i = 0; i < 5; i++) { const rib = new THREE.Mesh(new THREE.TorusGeometry(1.62, 0.07, 10, 64), mat); rib.rotation.x = Math.PI / 2; rib.position.y = -1.3 + i * 0.65; g.add(rib); }
  const dome = new THREE.Mesh(new THREE.SphereGeometry(1.6, 64, 16, 0, Math.PI * 2, 0, Math.PI / 5), mat); dome.position.y = 1.7 - 1.6 * Math.cos(Math.PI / 5) + 0.05; g.add(dome);
  const lid = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.25, 48), plastic(COLORS.black)); lid.position.y = 2.05; g.add(lid);
  const tap = tube(0.15, 0.04, 0.5, plastic(COLORS.white)); tap.rotation.x = Math.PI / 2; tap.position.set(0, -1.3, 1.75); g.add(tap);
  return g;
};
P.copperpipe = (o) => {
  const g = new THREE.Group(), m = metal(COLORS.copper);
  for (let i = 0; i < 3; i++) { const t = tube(0.28, 0.04, 6, m); t.rotation.z = Math.PI / 2; t.position.set(i * 0.15, i * 0.0, (i - 1) * 0.62); g.add(t); }
  return g;
};
P.copperelbow = (o) => {
  const g = new THREE.Group(), r = 0.42, m = metal(COLORS.copper);
  g.add(bend(r * 1.4, r, Math.PI / 2, m));
  for (const [x, y, rz] of [[r * 1.4, -0.3, 0], [-0.3, r * 1.4, Math.PI / 2]]) { const s = tube(r * 1.08, r * 0.1, 0.7, m); s.position.set(x, y, 0); s.rotation.z = rz; g.add(s); }
  g.add(endHole(r * 0.95, new THREE.Vector3(r * 1.4, -0.66, 0), new THREE.Vector3(0, -1, 0)));
  g.add(endHole(r * 0.95, new THREE.Vector3(-0.66, r * 1.4, 0), new THREE.Vector3(-1, 0, 0)));
  return g;
};
P.fabrication = (o) => {      // a fabricated PVC part: box with flanged outlet
  const g = new THREE.Group(), mat = plastic(o.color ?? COLORS.grey, { roughness: 0.5 });
  const box = new THREE.Mesh(new THREE.BoxGeometry(3, 2, 2), mat); box.castShadow = true; g.add(box);
  const out = tube(0.5, 0.08, 1.6, mat); out.rotation.z = Math.PI / 2; out.position.x = 2.2; g.add(out);
  const fl = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 0.18, 48), mat); fl.rotation.z = Math.PI / 2; fl.position.x = 3.0; g.add(fl);
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const b = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.3, 12), metal(0xcfd5dc)); b.rotation.z = Math.PI / 2; b.position.set(3.0, Math.cos(a) * 0.75, Math.sin(a) * 0.75); g.add(b); }
  g.add(endHole(0.42, new THREE.Vector3(3.1, 0, 0), new THREE.Vector3(1, 0, 0)));
  const lid = new THREE.Mesh(new THREE.BoxGeometry(3.1, 0.12, 2.1), mat); lid.position.y = 1.06; g.add(lid);
  g.position.x = -0.7; return g;
};

export function buildPart(type, opts = {}) {
  const f = P[type] || P.pipe;
  const g = f(opts);
  const wrap = new THREE.Group(); wrap.add(g);
  // centre it
  const box = new THREE.Box3().setFromObject(wrap), c = box.getCenter(new THREE.Vector3());
  g.position.sub(c);
  return wrap;
}
export const PART_TYPES = Object.keys(P);
