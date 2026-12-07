"""KwaZulu Plastics — shop catalogue.

Product NAMES and RANGES come from the client's current website. SIZES and PRICES below are DEMO values for the preview
only (DEMO_PRICES = True shows a "demo price" note everywhere). Replace them with KwaZulu Plastics' own price list before
going live, then set DEMO_PRICES = False.

price = Rands (incl. VAT unless the client says otherwise). None = "price on request" (ordered via quote / WhatsApp).
render = how the 3D product picture is drawn (see assets/js/parts3d.js).
"""
DEMO_PRICES = True

W, G, DG, B, BL, N, R, O, BR = 0xf2f4f7, 0x8e98a6, 0x4d5663, 0x23272e, 0x1689d8, 0x0b3d75, 0xd93b3b, 0xe8792b, 0x9a5a34

CATEGORIES = [
    ('pvc', 'PVC pipes & fittings', 'PVC pipe and fittings for plumbing above and below ground.', 'pipe'),
    ('poly', 'HDPE, LDPE & compression', 'Polyethylene pipe systems and the fittings that go with them.', 'elbow'),
    ('drainage', 'Drainage, civil & ducting', 'Underground and civil-works pipe, drainage and cable ducting.', 'drain'),
    ('rainwater', 'Rainwater goods', 'Everything that carries rainwater off the roof and away from the building.', 'gutter'),
    ('water', 'Boreholes, tanks & copper', 'Borehole materials, water storage and copper plumbing.', 'borehole'),
]

def v(*pairs):
    return [{'label': l, 'price': p} for l, p in pairs]

PRODUCTS = [
 # ---------------- PVC
 dict(slug='pvc-pressure-pipe', cat='pvc', name='PVC pipe', unit='per 6 m length',
      desc='PVC pipe for plumbing, building and civil work. Sold in 6 m lengths with a socket on one end.',
      render=('pipe', {'color': W, 'r': 0.5, 'len': 5}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('20 mm', 89), ('25 mm', 119), ('32 mm', 169), ('40 mm', 229), ('50 mm', 299), ('63 mm', 449), ('75 mm', 589), ('110 mm', 1150)), featured=True),
 dict(slug='pvc-elbow-90', cat='pvc', name='PVC solvent cement elbow 90°', unit='each',
      desc='Solvent cement bend for changing direction in PVC pipe runs.',
      render=('elbow', {'color': W, 'r': 0.5}, {'ry': -0.7, 'rx': 0.3}),
      variants=v(('20 mm', 9), ('25 mm', 12), ('32 mm', 18), ('40 mm', 26), ('50 mm', 38), ('110 mm', 145)), featured=True),
 dict(slug='pvc-tee', cat='pvc', name='PVC solvent cement tee (junction)', unit='each',
      desc='Equal tee junction for branching a PVC line. Joins with solvent cement.',
      render=('tee', {'color': W, 'r': 0.5}, {'ry': -0.6, 'rx': 0.35}),
      variants=v(('20 mm', 12), ('25 mm', 16), ('32 mm', 24), ('40 mm', 34), ('50 mm', 49), ('110 mm', 189))),
 dict(slug='pvc-coupling', cat='pvc', name='PVC solvent cement socket (coupling)', unit='each',
      desc='Straight socket for joining two lengths of PVC pipe.',
      render=('coupling', {'color': W, 'r': 0.5}, {'ry': -0.6, 'rx': 0.35}),
      variants=v(('20 mm', 6), ('25 mm', 8), ('32 mm', 12), ('40 mm', 17), ('50 mm', 24), ('110 mm', 89))),
 dict(slug='pvc-ball-valve', cat='pvc', name='PVC ball valve', unit='each',
      desc='Quarter-turn PVC ball valve for opening and closing a line.',
      render=('valve', {'color': G, 'handle': R, 'r': 0.45}, {'ry': -0.55, 'rx': 0.3}),
      variants=v(('20 mm', 79), ('25 mm', 99), ('32 mm', 139), ('40 mm', 199), ('50 mm', 279)), featured=True),
 dict(slug='bsp-male-adaptor', cat='pvc', name='BSP threaded male adaptor', unit='each',
      desc='Connects PVC pipe to a British Standard Pipe (BSP) threaded fitting.',
      render=('adaptor', {'color': W, 'r': 0.45}, {'ry': -0.6, 'rx': 0.3}),
      variants=v(('20 mm × ½"', 11), ('25 mm × ¾"', 14), ('32 mm × 1"', 19), ('40 mm × 1¼"', 27), ('50 mm × 1½"', 36))),
 dict(slug='sv-pipe', cat='pvc', name='SV (soil & vent) pipe', unit='per 6 m length',
      desc='Soil and vent pipe for building drainage.',
      render=('pipe', {'color': G, 'r': 0.6, 'len': 5}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('50 mm', 259), ('110 mm', 699))),
 dict(slug='pvc-welding-rod', cat='pvc', name='PVC welding rod', unit='per 1 kg pack',
      desc='Welding rod for joining and repairing PVC with a hot-air welder.',
      render=('rods', {'color': G}, {'ry': -0.5, 'rx': 0.4}),
      variants=v(('3 mm round', 189), ('4 mm round', 189))),
 # ---------------- Poly
 dict(slug='hdpe-pipe', cat='poly', name='HDPE pipe', unit='per 100 m roll',
      desc='High-density polyethylene pipe on a roll.',
      render=('coil', {'color': B, 'stripe': BL, 'r': 0.24}, {'rx': 0.55, 'ry': 0.2, 'zoom': 0.95}),
      variants=v(('20 mm', 899), ('25 mm', 1199), ('32 mm', 1799), ('40 mm', 2699), ('50 mm', 3999)), featured=True),
 dict(slug='ldpe-pipe', cat='poly', name='LDPE pipe', unit='per 100 m roll',
      desc='Low-density polyethylene pipe on a roll.',
      render=('coil', {'color': B, 'r': 0.2}, {'rx': 0.55, 'ry': 0.2, 'zoom': 0.95}),
      variants=v(('15 mm', 349), ('20 mm', 449), ('25 mm', 599))),
 dict(slug='compression-coupling', cat='poly', name='Compression coupling', unit='each',
      desc='Push-together compression coupling for joining poly pipe.',
      render=('compression', {'r': 0.45}, {'ry': -0.55, 'rx': 0.35}),
      variants=v(('20 mm', 39), ('25 mm', 49), ('32 mm', 69), ('40 mm', 109), ('50 mm', 159)), featured=True),
 dict(slug='compression-saddle', cat='poly', name='Compression saddle', unit='each',
      desc='Clamps onto an existing pipe so you can branch off it.',
      render=('saddle', {'r': 0.7}, {'ry': -0.6, 'rx': 0.4}),
      variants=v(('50 × 20 mm', 69), ('63 × 25 mm', 89), ('110 × 25 mm', 149))),
 dict(slug='nylon-fitting', cat='poly', name='Nylon fittings', unit='each',
      desc='Nylon tee for poly pipe connections.',
      render=('tee', {'color': 0xe9e2cf, 'r': 0.4}, {'ry': -0.6, 'rx': 0.35}),
      variants=v(('15 mm', 9), ('20 mm', 12), ('25 mm', 16))),
 dict(slug='cascade-clamp', cat='poly', name='Cascade clamp', unit='each',
      desc='Stainless band clamp for securing pipe connections.',
      render=('clamp', {'r': 0.7}, {'ry': -0.9, 'rx': 0.3}),
      variants=v(('12–22 mm', 12), ('16–27 mm', 14), ('20–32 mm', 16))),
 # ---------------- Drainage
 dict(slug='underground-pipe', cat='drainage', name='Underground sewer pipe', unit='per 6 m length',
      desc='Pipe for below-ground installation.',
      render=('pipe', {'color': BR, 'r': 0.6, 'len': 5}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('110 mm', 749), ('160 mm', 1499)), featured=True),
 dict(slug='stormwater-pipe', cat='drainage', name='Underground stormwater pipe', unit='per 6 m length',
      desc='For carrying stormwater away underground.',
      render=('pipe', {'color': DG, 'r': 0.65, 'len': 5}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('110 mm', 699), ('160 mm', 1399))),
 dict(slug='subsoil-drain', cat='drainage', name='Slotted sub-soil drainage pipe', unit='per metre',
      desc='Slotted pipe that drains water out of the soil.',
      render=('corrugated', {'r': 0.6, 'len': 5}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('110 mm', 39), ('160 mm', 69))),
 dict(slug='cable-duct', cat='drainage', name='Cable ducting', unit='per 6 m length',
      desc='Ducting that protects underground cables.',
      render=('pipe', {'color': O, 'r': 0.55, 'len': 5}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('50 mm', 189), ('75 mm', 289), ('110 mm', 549), ('160 mm', 1099))),
 dict(slug='long-radius-cable-bend', cat='drainage', name='Long-radius cable bend', unit='each',
      desc='Long-radius bends for cable ducting, 50 mm to 160 mm.',
      render=('longbend', {'color': O, 'r': 0.45}, {'ry': -0.4, 'rx': 0.3}),
      variants=v(('50 mm', 59), ('75 mm', 89), ('110 mm', 149), ('160 mm', 289))),
 # ---------------- Rainwater
 dict(slug='down-pipe', cat='rainwater', name='Down pipe', unit='per 3 m length',
      desc='Carries roof water from the gutter to the ground.',
      render=('downpipe', {'color': W, 'r': 0.5, 'len': 5}, {'ry': -0.4, 'rx': 0.2}),
      variants=v(('75 mm', 149), ('100 mm', 219)), featured=True),
 dict(slug='rainwater-head', cat='rainwater', name='Rainwater head', unit='each',
      desc='Collects water at the top of a down pipe.',
      render=('head', {'color': W}, {'ry': -0.6, 'rx': 0.35}),
      variants=v(('75 mm', 129), ('100 mm', 169))),
 dict(slug='down-pipe-offset', cat='rainwater', name='Down pipe offset', unit='each',
      desc='Moves a down pipe around walls and ledges.',
      render=('offset', {'color': W, 'r': 0.45}, {'ry': -0.4, 'rx': 0.2}),
      variants=v(('75 mm', 49), ('100 mm', 79))),
 dict(slug='down-pipe-shoe', cat='rainwater', name='Down pipe shoe', unit='each',
      desc='Directs water out at the foot of a down pipe.',
      render=('shoe', {'color': W, 'r': 0.45}, {'ry': -0.4, 'rx': 0.2}),
      variants=v(('75 mm', 39), ('100 mm', 59))),
 dict(slug='spreader', cat='rainwater', name='Spreader', unit='each',
      desc='Spreads water onto a lower roof.',
      render=('spreader', {'color': W, 'r': 0.42}, {'ry': -0.6, 'rx': 0.35}),
      variants=v(('75 mm', 69), ('100 mm', 89))),
 # ---------------- Water
 dict(slug='borehole-casing', cat='water', name='Borehole casing', unit='per 5.8 m length',
      desc='Casing that lines and protects a borehole.',
      render=('pipe', {'color': BL, 'r': 0.7, 'len': 4.6}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('110 mm', 899), ('125 mm', 1099), ('140 mm', 1349), ('165 mm', 1799))),
 dict(slug='borehole-screen', cat='water', name='Borehole screen', unit='per 5.8 m length',
      desc='Slotted screen that lets water into the borehole and keeps sand out.',
      render=('screen', {}, {'ry': -0.5, 'rx': 0.25}),
      variants=v(('110 mm', 999), ('125 mm', 1199), ('140 mm', 1499), ('165 mm', 1999))),
 dict(slug='water-tank', cat='water', name='Plastic water tank', unit='each',
      desc='Plastic tank for water storage. Ask us for sizes and a delivered price.',
      render=('tank', {}, {'ry': -0.4, 'rx': 0.2, 'zoom': 0.95}),
      variants=v(('Ask for sizes', None)), featured=True),
 dict(slug='copper-pipe', cat='water', name='Copper pipe', unit='per 5.5 m length',
      desc='Copper pipe for plumbing.',
      render=('copperpipe', {}, {'ry': -0.5, 'rx': 0.35}),
      variants=v(('15 mm', 289), ('22 mm', 549), ('28 mm', 799))),
 dict(slug='copper-elbow', cat='water', name='Copper elbow', unit='each',
      desc='Copper 90° elbow for capillary or compression joints.',
      render=('copperelbow', {}, {'ry': -0.6, 'rx': 0.3}),
      variants=v(('15 mm', 19), ('22 mm', 39), ('28 mm', 69))),
]

# Delivery options (DEMO fees — confirm with the client). kind: collect | flat | quote
DELIVERY = [
    {'id': 'collect', 'name': 'Collect from our Umbilo store', 'fee': 0, 'kind': 'collect', 'note': 'We WhatsApp you when your order is ready to collect.'},
    {'id': 'durban', 'name': 'Delivery — Durban & surrounds', 'fee': 350, 'kind': 'flat', 'note': 'Our own delivery, usually within 1–3 working days.'},
    {'id': 'kzn', 'name': 'Delivery — rest of KwaZulu-Natal', 'fee': 650, 'kind': 'flat', 'note': 'Usually 2–5 working days.'},
    {'id': 'national', 'name': 'Delivery — rest of South Africa', 'fee': None, 'kind': 'quote', 'note': 'Long lengths need a special courier. We confirm the delivery cost before you pay.'},
]
FREE_DELIVERY_OVER = 5000      # demo: free Durban delivery on orders over R5 000 (set None to switch off)

# ---------------------------------------------------------------- part numbers & specifications
# SKU = PLACEHOLDER part numbers made by TLC (shown as "placeholder" on the preview). Replace with KwaZulu Plastics' own codes.
# SPECS: only facts that are true of the product type. Anything that depends on their actual stock (pressure class,
# SANS standard, brand) is shown as "To be confirmed" until the client gives us their spec sheets.
PLACEHOLDER_SKUS = True
MATERIAL = {
    'pvc-pressure-pipe': 'PVC', 'pvc-elbow-90': 'PVC', 'pvc-tee': 'PVC', 'pvc-coupling': 'PVC', 'pvc-ball-valve': 'PVC',
    'bsp-male-adaptor': 'PVC', 'sv-pipe': 'PVC', 'pvc-welding-rod': 'PVC', 'hdpe-pipe': 'HDPE (high-density polyethylene)',
    'ldpe-pipe': 'LDPE (low-density polyethylene)', 'compression-coupling': 'Polypropylene / polyethylene', 'compression-saddle': 'Polypropylene / polyethylene',
    'nylon-fitting': 'Nylon', 'cascade-clamp': 'Stainless steel', 'underground-pipe': 'PVC', 'stormwater-pipe': 'PVC',
    'subsoil-drain': 'Polyethylene / PVC', 'cable-duct': 'PVC', 'long-radius-cable-bend': 'PVC', 'down-pipe': 'PVC',
    'rainwater-head': 'PVC', 'down-pipe-offset': 'PVC', 'down-pipe-shoe': 'PVC', 'spreader': 'PVC', 'borehole-casing': 'PVC',
    'borehole-screen': 'PVC', 'water-tank': 'Polyethylene', 'copper-pipe': 'Copper', 'copper-elbow': 'Copper',
}
JOINING = {
    'pvc-pressure-pipe': 'Solvent cement (socket end)', 'pvc-elbow-90': 'Solvent cement', 'pvc-tee': 'Solvent cement', 'pvc-coupling': 'Solvent cement',
    'pvc-ball-valve': 'To be confirmed', 'bsp-male-adaptor': 'Solvent cement × BSP male thread', 'sv-pipe': 'To be confirmed', 'pvc-welding-rod': 'Hot-air welding',
    'hdpe-pipe': 'Compression fittings', 'ldpe-pipe': 'Compression / insert fittings', 'compression-coupling': 'Compression', 'compression-saddle': 'Bolted clamp, compression outlet',
    'nylon-fitting': 'Insert (barbed)', 'cascade-clamp': 'Screw band', 'cable-duct': 'To be confirmed', 'long-radius-cable-bend': 'To be confirmed',
    'copper-pipe': 'Capillary or compression fittings', 'copper-elbow': 'Capillary or compression',
}
CAT_CODE = {'pvc': 'PVC', 'poly': 'PE', 'drainage': 'DRN', 'rainwater': 'RW', 'water': 'WTR'}

def _sku(p, i, label):
    import re
    stem = ''.join(w[0] for w in re.findall(r'[A-Za-z]+', p['slug']))[:4].upper()
    num = re.sub(r'[^0-9x×]', '', label.replace('×', 'X'))[:8] or str(i + 1)
    return f"KZP-{CAT_CODE[p['cat']]}-{stem}-{num}"

for _p in PRODUCTS:
    for _i, _v in enumerate(_p['variants']):
        _v['sku'] = _sku(_p, _i, _v['label'])
    sizes = [x['label'] for x in _p['variants']]
    _p['specs'] = [
        ('Material', MATERIAL.get(_p['slug'], 'To be confirmed')),
        ('Joining', JOINING.get(_p['slug'], 'To be confirmed')),
        ('Sold', _p['unit']),
        ('Sizes', ', '.join(sizes) if sizes and sizes[0] != 'Ask for sizes' else 'Ask us'),
        ('Pressure class / standard', 'To be confirmed by KwaZulu Plastics'),
        ('Colour', 'As pictured — may vary'),
    ]
