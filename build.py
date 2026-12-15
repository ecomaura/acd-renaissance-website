import os,html,urllib.parse
V="1.1.1";WA="918411935923";MAIL="contact@acd-renaissance.com"
E=html.escape
PHOTO_IDS={"hero":31352672,"about":9242818,"cleanroom":8538592,"consult":34054501,"s-pcb":9242818,"s-semi":12863111,"s-battery":36594160,"s-cleanroom":8538592,"s-mes":31352672,"s-spares":40342985}
PRODUCT_PHOTOS=[31352672,31352672,31352672,34221993,34221993,31352672,31352672,37492293,37492293,34221993,12863111,12863111,37492293,12863111,12863111,12863111,12863111,34221993,34221993,34221993,5953729,2182863,2182863,36594160,8973132,8973132,8973132,8973132,8973132,34221993,34221993,2182863,2182863,2182863,12863111,12863111,12863111,36594160,36594160,36594160,8538592,5953729,40342985,40342985]
def photo_url(n):
    pid=PHOTO_IDS.get(n)
    if pid is None and n.startswith('p') and n[1:].isdigit():
        i=int(n[1:])
        pid=PRODUCT_PHOTOS[i] if i<len(PRODUCT_PHOTOS) else None
    return f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1400' if pid else f'assets/img/{n}.svg?v={V}'
I={
'chip':'<rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
'layers':'<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
'bat':'<rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 11v2M10 9l-2 3h4l-2 3"/>',
'room':'<path d="M3 21V8l9-5 9 5v13M9 21v-6h6v6"/>',
'mon':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M7 12l3-3 3 2 4-4"/>',
'box':'<path d="m21 8-9-5-9 5v8l9 5 9-5V8Z"/><path d="m3 8 9 5 9-5M12 13v8"/>',
'arr':'<path d="M5 12h14M13 6l6 6-6 6"/>','mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
'ph':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
'pin':'<path d="M12 21s7-6.2 7-11a7 7 0 0 0-14 0c0 4.800 7 11 7 11Z"/><circle cx="12" cy="10" r="2.500"/>',
'ok':'<path d="m5 12 5 5 9-10"/>','menu':'<path d="M4 7h16M4 12h16M4 17h16"/>','x':'<path d="M6 6l12 12M18 6 6 18"/>',
'eye':'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
'cog':'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>',
'sh':'<path d="M12 3 4 6v6c0 5 3.500 8 8 9 4.500-1 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
'tr':'<path d="M3 17 9 11l4 4 8-8M15 7h6v6"/>','flask':'<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>',
'wrench':'<path d="M14 6a4 4 0 0 0 5 5l-9 9a2.100 2.100 0 0 1-3-3l9-9a4 4 0 0 1-2-2Z"/>'}
def ic(n,c=''):return f'<svg class="ico {c}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
WAP="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"
def wai(c=''):return f'<svg class="ico {c}" viewBox="0 0 24 24" aria-hidden="true"><path d="{WAP}"/></svg>'
def wal(t):return f'https://wa.me/{WA}?text='+urllib.parse.quote(t)

# placeholders + logo
def ph(n,label,w=800,h=500,a="#16315a",b="#0f2340"):
    open(f'assets/img/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#g)"/><g stroke="#ffffff" stroke-opacity=".06">'+''.join(f'<path d="M{x} 0V{h}"/>' for x in range(0,w,40))+''.join(f'<path d="M0 {y}H{w}"/>' for y in range(0,h,40))+f'</g><text x="{w/2}" y="{h/2}" fill="#fff" fill-opacity=".55" font-family="Arial,sans-serif" font-size="{w//22}" text-anchor="middle">{E(label)}</text><text x="{w/2}" y="{h/2+w//16}" fill="#f5b300" fill-opacity=".8" font-family="Arial,sans-serif" font-size="{w//40}" text-anchor="middle">Image placeholder</text></svg>')
open('assets/logo.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 56"><path d="M4 22c0-8 8-13 17-9-2 6-8 11-17 9Z" fill="#1f6fd1"/><circle cx="29" cy="11" r="8" fill="#17a34a"/><path d="M14 30c6-3 13 1 15 9 0 8-5 14-11 14-5-6-6-17-4-23Z" fill="#e11d2e"/><path d="M22 30c-3-3-5-6-6-8 6 0 11 3 13 8-3 1-5 1-7 0Z" fill="#f08a00"/><text x="40" y="37" font-family="Arial,sans-serif" font-weight="700" font-size="23" fill="#f5b300">Renaissance</text></svg>')
ph('hero','Hero background (electronics factory floor)',1920,900,"#1a3a6e","#0b1b33")
ph('about','Company / team photo');ph('cleanroom','Cleanroom facility');ph('consult','Consultancy & facility set-up')

SOL=[('PCB Assembly & Inspection','SMT, THT, odd-form placement, custom feeding systems and complete AOI / SPI / ICT / FCT / X-Ray inspection.','SMT, THT, Odd-Form, AOI / SPI / ICT / FCT / X-Ray','chip','pcb'),
('Semiconductor Packaging','Advanced packaging platforms: SiP, PoP, Flip-Chip, WLP, MEMS, Multi-Die, FHE and IGBT with direct-die feeding.','SiP, PoP, Flip-Chip, WLP, MEMS, Multi-Die, FHE, IGBT','layers','semi'),
('Battery Manufacturing','EV and lithium battery module assembly, inspection and testing, plus solar PV module manufacturing lines.','EV & Lithium Battery, Module Assembly & Inspection','bat','battery'),
('Cleanroom & MEP','Turnkey cleanroom design and build, HVAC, fire fighting, utility piping and process cooling.','Cleanroom Facility Design, HVAC & MEP Execution','room','cleanroom'),
('MES & Traceability','Warehouse, shopfloor and quality management with full track and trace across your line.','Warehouse, Shopfloor, Track & Trace, Quality','mon','mes'),
('Spares & Consumables','Genuine spares and consumables for assembly and maintenance: tapes, paste, adhesives, ESD products.','Spares and consumables for assembly and maintenance','box','spares')]
for s in SOL:ph('s-'+s[4],s[0],800,500)

# products: name, brand, cats, desc
P=[
('Fuzion Pick & Place Series','Universal Instruments','em semi','SMT platform up to 66,500 cph with ±34 µm chip accuracy and boards up to 610 x 1300 mm.'),
('FuzionSC','Universal Instruments','semi','Semiconductor performance at SMT speed: 10 µm accuracy, any feeding option incl. direct die.'),
('FuzionOF Odd-Form','Universal Instruments','em','Odd-form assembly made standard: 16,500 cph, 120 feeder inputs, parts up to 25 mm tall.'),
('Smart Inserter Plus','Universal Instruments','em','Eight independent heads, 2,570 CPH, ±50 µm insertion accuracy and AI vision.'),
('UFlex','Universal Instruments','em','Flexible multi-process odd-form cell with up to 10 kg insertion force and many tool options.'),
('Radial 88HTi','Universal Instruments','em','Radial through-hole insertion up to 22,500 components/hour with jam-proof feeders.'),
('VCD 9','Universal Instruments','em','Axial and jumper-wire insertion up to 24,500 components/hour, up to 100 inputs.'),
('EKRA SERIO Gen S','ASYS Group','em semi','AI-supported stencil printer: ±8 µm capability, print format up to 510 x 510 mm.'),
('DIVISIO De-paneling','ASYS Group','em','Sawing, routing or laser cutting de-paneling with 10 µm precision.'),
('INSIGNUM Marking & Reading','ASYS Group','em','Laser marking, labeling and code reading systems with MES connection.'),
('ISO-Spector M2 / M2A','Marantz (MEK)','em semi','Inline full 3D AOI with AI programming, 4 angular cameras, 01005 capable.'),
('ISO-Spector S3 Series','Marantz (MEK)','em semi','Inline full 3D solder paste inspection with multi-resolution switching.'),
('PowerSpector BTL','Marantz (MEK)','em','Dual-sided AOI inspecting top and bottom after reflow, wave or selective soldering.'),
('PowerSpector Desktop 3D','Marantz (MEK)','em','Selective 3D laser-measurement AOI with 8 angular cameras for SMT and THT.'),
('ISO-SpectorBox X1','Marantz (MEK)','em','Bottom-up full 3D AOI for THT solder joints and pin inspection.'),
('VeriSpector','Marantz (MEK)','em','Assembly-station AOI for manual or automated THT lines, 24/42/60 Mp cameras.'),
('Conformal Coating Inspection','Marantz (MEK)','em','UV-fluorescence AOI checking coating coverage, splashes and bubbles.'),
('PCB Handling & Conveyors','Vanstron','em','Loaders, unloaders, buffers, shuttle, NG reject and wave-solder conveyors.'),
('Plasma & PCB Cleaning','Vanstron','em','Inline plasma treatment and ESD roller PCB cleaners for pre-coating and pre-print.'),
('Inline Laser Marking','Vanstron','em','High-speed PCB laser marking and cutting with camera code verification.'),
('Curing Ovens','Vanstron','em','Vertical, conformal-coating and UV curing ovens for inline production.'),
('X8011-III Offline X-Ray','Viscom','em semi','Microfocus X-ray up to 200 kV, 2650x geometric magnification, manual or automated.'),
('iX7059 3D AXI','Viscom','em semi','Inline 3D X-ray inspection for PCBs up to 1600 x 660 mm.'),
('Battery Cell Metrology','Viscom','bess','Inline inspection for coin, pouch, cylindrical and prismatic cells.'),
('Vacuum Reflow System','SMT Maschinen','em semi','Inline vacuum reflow soldering, proven since 2009, low N2 and energy use.'),
('Quattro Peak Convection Reflow','SMT Maschinen','em semi','Configurable full-convection reflow, from XXS to XL Plus, single to triple lane.'),
('Reflow Oven RES-1000D','JT Automation','em','Reflow oven for 50–490 mm boards, 8–10 heaters, 300–2000 mm/min conveyor.'),
('Selective Soldering SH-3D','JT Automation','em','Selective soldering up to 500 x 4000 mm with movable bottom IR heater.'),
('Wave Soldering WS-450II','JT Automation','em','Wave soldering with 1800/2480 mm preheat and optional nitrogen unit.'),
('Desktop Robotics','JT Automation','em','Table-top dispensing, screw driving, robotic soldering, PCB router and coating.'),
('Ultima Selective Soldering','Koki Tec','em semi','Benchtop N2 selective soldering: SPZ fluxer, PHS preheater, TRZ soldering module.'),
('LSR / LCB / LSB Laser Bonding','Lasersel','semi em','Laser selective reflow and compression bonding for 3D packaging and thin die.'),
('Premium SMT Feeders','Hover-Davis','em semi','Aftermarket tape feeders, odd-form feeders and label feeders for major platforms.'),
('Direct Die & Wafer Feeders','Hover-Davis','semi','Pick bare die directly from wafer with slim, vertical-orientation feeders.'),
('Screen & Stencil Printers','Hary Manufacturing','semi','Thick-film, hybrid and SMT printing with substrate handling and IR dryers.'),
('A600 Series AOI','ABW Technologies','semi','In-house built AOI and machine-vision systems for semiconductor lines.'),
('Die Sorters & Bonders','Dias Automation','semi','Die sorters, die bonders, wire bonders, dispensing and inspection for IC packaging.'),
('Nano Handling & Test Systems','Japan Nano Precision','semi','One-stop turnkey handling and test solutions for semiconductor devices.'),
('Solar & Battery Pack Lines','AW Solution','bess','Solar PV module and lithium battery pack manufacturing solutions.'),
('Battery Testing Systems','Neware','bess','Test systems for energy storage battery packs and EV systems.'),
('PCBA & Stencil Cleaning','kolb','em semi','Cleaning machines with MultiEx chemistry for PCBAs, stencils, frames and DCBs.'),
('Dry Cabinets & N2 Storage','Dr. Storage','em semi','Low-humidity dry cabinets, baking cabinets, smart nitrogen cabinets and controllers.'),
('SMT Consumables','ACD Renaissance','spares','Splicing tape, stencil rolls, solder paste, SMD glue, adhesives, carrier and cover tapes.'),
('ESD & Moisture Protection','ACD Renaissance','spares','ESD bins, trays, magazines, gloves, benches, chairs and dry-pack supplies.')]
for i,p in enumerate(P):ph(f'p{i}',p[0],800,500)
CATS=[('all','All'),('em','Electronics Manufacturing'),('semi','Semiconductor & Packaging'),('bess','Battery & Energy'),('spares','Spares & Consumables')]
def pcard(i,p,home=False):
    t=f"Hello, I'm interested in {p[0]} ({p[1]}). Please share details."
    return f'<article class="card pc rv" data-c="{p[2]}"><div class="im"><img src="{photo_url("p"+str(i))}" alt="Illustrative stock photo related to {E(p[0])}" loading="lazy" width="800" height="500"></div><div class="bd"><span class="badge">{E(p[1])}</span><h3>{E(p[0])}</h3><p>{E(p[3])}</p><div class="row"><a class="btn wa" href="{wal(t)}" target="_blank" rel="noopener">{wai()}Enquire</a><a class="btn dark" href="contact.html">Quote</a></div></div></article>'

PART=[('Universal Instruments','US','Automatic PCB assembly: SMT pick & place, through-hole, odd-form, semiconductor packaging.','EM SEMI'),('ASYS Group','Germany','Stencil and thick-film printing, marking, de-paneling, smart storage, AGV.','EM SEMI'),('Marantz Electronics (MEK)','Japan','THT AOI, SMT AOI and SPI systems for every manufacturing step.','EM SEMI'),('Vanstron Automation','China','Board handling, PCB cleaning, curing ovens and production lasers.','EM SEMI'),('SMT Maschinen','Germany','Reflow (air, N2, vacuum), temperature treatment and customised thermal solutions.','EM SEMI'),('JT Automation','China','Reflow ovens, wave soldering, selective soldering, vertical curing ovens.','EM SEMI'),('Koki Tec','Japan','Selective wave soldering systems, benchtop and all-in-one.','EM SEMI'),('Hover-Davis','US','Premium feeders for SMT automation plus direct die wafer feeding.','EM SEMI'),('Viscom','Germany','3D CT X-ray and AXI inspection for PCBAs, semiconductors and batteries.','EM SEMI'),('Japan Nano Precision','Japan','Nano handling and nano test systems for semiconductor devices.','SEMI'),('Lasersel','Korea','Laser selective soldering and bonding for semiconductor and automotive.','EM SEMI'),('Hary Manufacturing','US','Screen and stencil printing equipment for thick-film and hybrid.','SEMI'),('ABW Technologies','Malaysia','In-house AOI and machine-vision systems for semiconductor lines.','SEMI'),('Dias Automation','Hong Kong','Die sorters, die bonders, wire bonders and dispensing for IC packaging.','SEMI'),('AW Solution','India','Solar PV module and lithium battery pack manufacturing solutions.','BESS'),('Neware','China','Battery testing systems for energy storage packs and EV systems.','BESS'),('kolb Cleaning Technology','Germany','Cleaning systems and chemistry for PCBAs, stencils and carriers.','EM SEMI'),('Dr. Storage','Taiwan','Dry cabinets, baking cabinets, smart nitrogen cabinets and controllers.','EM SEMI')]
IND=[('Electronics PCB Assembly','chip'),('Advanced Semiconductor Packaging','layers'),('EV & Lithium Battery','bat'),('Cleanroom & Controlled Environments','room'),('Automobile & Solar','tr'),('Pharma, Healthcare & Medical Devices','sh')]
NAV=[('index.html','Home'),('solutions.html','Solutions'),('products.html','Products'),('industries.html','Industries'),('partners.html','Technology Partners'),('about.html','About')]
def page(fn,title,desc,body):
    nav=''.join(f'<a href="{h}"{" class=on" if h==fn else ""}>{t}</a>' for h,t in NAV)
    ftl=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    logo=f'assets/logo.svg?v={V}'
    brand=f'<a class="brand" href="index.html" aria-label="ACD Renaissance LLP home"><img src="{logo}" alt="Renaissance" width="130" height="44"><span><b>ACD Renaissance LLP</b><small>ADVANCED SOLUTIONS FOR ELECTRONICS MANUFACTURING &amp; AUTOMATION</small></span></a>'
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{E(title)} | ACD Renaissance LLP</title><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#0f2340"><link rel="icon" href="{logo}" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap"><link rel="stylesheet" href="css/style.css?v={V}"></head><body>
<div class="pbar"></div>
<div class="top"><div class="wrap"><span class="hide-m">{ic('pin')}Pune, Maharashtra, India</span><a href="tel:+918411935923">{ic('ph')}+91 84119 35923 / +91 98215 31920</a><a href="mailto:{MAIL}">{ic('mail')}{MAIL}</a></div></div>
<header class="hdr"><div class="wrap">{brand}<button class="burger" aria-label="Menu" aria-expanded="false">{ic('menu')}</button><nav class="nav" aria-label="Main">{nav}<a href="contact.html"{" class=on" if fn=="contact.html" else ""}>Contact</a><a class="btn gold" href="contact.html">Talk to an Expert{ic('arr')}</a></nav></div></header><div class="scrim"></div>
<main>{body}</main>
<footer class="ft"><div class="wrap"><div class="cols"><div>{brand}<p style="margin-top:1rem">Driven by Technology, Defined by Trust.</p></div><div><h4>Explore</h4><ul>{ftl}<li><a href="contact.html">Contact</a></li></ul></div><div><h4>Solutions</h4><ul>{''.join(f'<li><a href="solutions.html">{s[0]}</a></li>' for s in SOL[:5])}</ul></div><div><h4>Reach us</h4><ul><li>E-303, Spring Meadows, Ambegaon Bk, Pune-411 046, Maharashtra, India</li><li><a href="tel:+918411935923">+91 84119 35923</a></li><li><a href="tel:+919821531920">+91 98215 31920</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul></div></div><div class="bt"><span>&copy; 2026 ACD Renaissance LLP. All rights reserved.</span><span>www.acd-renaissance.com</span></div></div></footer>
<a class="waf" href="{wal('Hello ACD Renaissance, I would like to know more about your solutions.')}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><span>Chat on WhatsApp</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{WAP}"/></svg></a>
<script src="js/main.js?v={V}" defer></script></body></html>'''
def hero(h,p,cta=True,sm=False,crumb=''):
    c='<div class="cta"><a class="btn gold" href="solutions.html">Explore Our Solutions'+ic('arr')+'</a><a class="btn line" href="contact.html">Talk to Our Team</a></div>' if cta else ''
    return f'<section class="hero{" sm" if sm else ""}" style="padding:0"><img class="bg" src="{photo_url("hero")}" alt="" width="1920" height="900" fetchpriority="high"><div class="wrap"><div class="in">{crumb}<h1>{h}</h1><p>{p}</p>{c}</div></div></section>'
def crumb(t):return f'<div class="crumb"><a href="index.html">Home</a> / {t}</div>'
def sh(h,p='',two=True,eb=''):return f'<div class="sh{" two" if two else ""} rv"><div>{f"<div class=eb>{eb}</div>" if eb else ""}<h2>{h}</h2></div>{f"<p>{p}</p>" if p else ""}</div>'
def scard(s,j=0):return f'<a class="card rv" href="solutions.html#{s[4]}"><div class="im"><img src="{photo_url("s-"+s[4])}" alt="Illustrative stock photo related to {E(s[0])}" loading="lazy" width="800" height="500"></div><div class="bd"><h3>{s[0]}</h3><p class="tags">{s[2]}</p><span class="more">Learn more{ic("arr")}</span></div></a>'
def cta():return f'<section><div class="wrap"><div class="cta-b rv"><div><h2>Planning a new line or facility?</h2><p>Share your requirement and our engineers will respond with a techno-commercial proposal.</p></div><div class="cta"><a class="btn wa" href="{wal("Hello ACD Renaissance, I have a requirement.")}" target="_blank" rel="noopener">{wai()}WhatsApp Us</a><a class="btn gold" href="contact.html">Request a Quote{ic("arr")}</a></div></div></div></section>'
W=lambda x:f'<div class="wrap">{x}</div>'
pages={}
# HOME
strip=''.join(f'<div><span>{ic(i)}</span><span><b>{a}</b><small>{b}</small></span></div>' for i,a,b in [('chip','Electronics Manufacturing','SMT · THT · Odd-Form · Inspection'),('layers','Semiconductor Packaging','SiP · PoP · Flip-Chip · WLP · MEMS'),('bat','Battery & Energy Storage','EV · Lithium Battery · Module Assembly')])
why=[('sh','Trusted global partners','Authorised solutions from 18 leading technology partners across the US, Europe and Asia.'),('cog','End-to-end turnkey','From SOR and layout to equipment selection, installation and process validation.'),('wrench','Local service & spares','Application support, spares and consumables backed by a team based in Pune.'),('tr','Built for productivity','Solutions chosen to lift throughput, yield and operational excellence.')]
steps=[('Understand','We review your product, volumes and future expansion plans.'),('Design','Concept layout, process flow and equipment selection with throughput analysis.'),('Deliver','Equipment, cleanroom and MEP supplied, installed and commissioned.'),('Optimise','Process validation, training, yield and productivity improvement.')]
home=hero('Engineering the Future of Electronics Manufacturing','Advanced equipment, automation and turnkey solutions for electronics, semiconductor and battery manufacturing.')+f'<div class="strip"><div class="wrap">{strip}</div></div>'
home+='<section><div class="wrap">'+sh('Comprehensive Solutions for Electronics & Advanced Manufacturing','Trusted techno-commercial equipment solutions for manufacturing, testing and inspection, enabling higher productivity, quality and operational excellence.',eb='Our solutions')+'<div class="grid g3">'+''.join(scard(s) for s in SOL)+'</div></div></section>'
home+=f'<section class="dk"><div class="wrap"><div class="stats rv"><div><b data-n="18" data-s="+">0</b><span>Global technology partners</span></div><div><b data-n="6">0</b><span>Industry segments served</span></div><div><b data-n="40" data-s="+">0</b><span>Product lines</span></div><div><b data-n="100" data-s="%">0</b><span>Pan-India support focus</span></div></div></div></section>'
home+='<section class="alt"><div class="wrap">'+sh('Why manufacturers choose ACD Renaissance','Driven by technology, defined by trust. Every engagement is built around your throughput, quality and long-term uptime.',eb='Why us')+'<div class="grid g4">'+''.join(f'<div class="feat rv">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,t,d in why)+'</div></div></section>'
home+='<section><div class="wrap">'+sh('Featured products','A selection from our portfolio of equipment for assembly, inspection and packaging.',eb='Products')+'<div class="grid g3">'+''.join(pcard(i,P[i]) for i in (0,1,10,21,24,30))+f'</div><p style="margin-top:2rem" class="rv"><a class="btn dark" href="products.html">View all products{ic("arr")}</a></p></div></section>'
home+=f'<section class="alt"><div class="wrap split"><div class="rv"><div class="eb">Industries</div><h2 style="font-size:clamp(1.6rem,3.6vw,2.5rem)">Serving the industries that build tomorrow</h2><ul class="ul">'+''.join(f'<li>{ic("ok")}{n}</li>' for n,_ in IND)+f'</ul><p style="margin-top:1.6rem"><a class="btn dark" href="industries.html">Explore industries{ic("arr")}</a></p></div><img class="rv" src="{photo_url("about")}" alt="Manufacturing floor" loading="lazy" width="800" height="500"></div></section>'
home+='<section class="dk"><div class="wrap">'+sh('From first idea to running line','Our consultancy covers greenfield PCBA setups and yield improvement projects.',eb='How we work')+'<ol class="steps">'+''.join(f'<li class="rv"><b>{a}</b>{b}</li>' for a,b in steps)+'</ol></div></section>'
pill=''.join(f'<span class="pill">{p[0]}</span>' for p in PART)
home+=f'<section><div class="wrap">{sh("Leading global technologies, local expertise","",False,"Our technology partners")}</div><div class="mq rv"><div class="tr">{pill}{pill}</div></div></section>'+cta()
pages['index.html']=('Electronics, Semiconductor & Battery Manufacturing Solutions','ACD Renaissance LLP: equipment, automation and turnkey solutions for electronics, semiconductor and battery manufacturing across India.',home)
# SOLUTIONS
b=hero('Our Solutions','End-to-end automation, inspection, cleanroom and traceability solutions for modern manufacturing.',False,True,crumb('Solutions'))
for i,s in enumerate(SOL):
    items={'pcb':['SMT, THT and odd-form placement','Custom feeding systems','AOI, SPI, ICT, FCT and X-Ray inspection','Printing, reflow, wave and selective soldering'],'semi':['SiP, PoP, Flip-Chip, WLP, MEMS','Multi-die, FHE, IGBT, FPGA, PMIC','Bare-die and wafer feeding','Laser bonding and die handling'],'battery':['EV & lithium battery module assembly','Cell metrology and X-ray inspection','Battery test systems','Solar PV module lines'],'cleanroom':['Regular and modular cleanrooms','HVAC, electrical, fire fighting','Utility piping and process cooling','ESD / epoxy flooring, air showers, pass boxes'],'mes':['Warehouse management','Shopfloor management','Track & trace','Quality management'],'spares':['Splicing tapes, stencil rolls, solder paste','SMD glue and adhesives','Carrier and cover tapes, tape & reel','ESD and moisture protection products']}[s[4]]
    b+=f'<section id="{s[4]}" class="{"alt" if i%2 else ""}" style="scroll-margin-top:90px"><div class="wrap split{" rev" if i%2 else ""}"><img class="rv" src="{photo_url("s-"+s[4])}" alt="{E(s[0])}" loading="lazy" width="800" height="500"><div class="rv"><h2 style="font-size:clamp(1.5rem,3.4vw,2.2rem)">{s[0]}</h2><p style="color:var(--mut);margin-top:.8rem">{s[1]}</p><ul class="ul">'+''.join(f'<li>{ic("ok")}{x}</li>' for x in items)+f'</ul><p style="margin-top:1.5rem"><a class="btn wa" href="{wal("Hello, I need details on "+s[0])}" target="_blank" rel="noopener">{wai()}Ask about this</a></p></div></div></section>'
b+='<section class="dk"><div class="wrap">'+sh('Consultancy for new facilities','Greenfield PCBA projects handled from SOR to process validation.',eb='Consultancy')+'<ol class="steps">'+''.join(f'<li class="rv"><b>{a}</b>{c}</li>' for a,c in [('SOR & concept layout','Requirement finalisation and layout design.'),('Cleanroom & process flow','Cleanroom design with lean process flow.'),('Equipment selection','Simulation and throughput analysis, manual to fully automatic.'),('Validation & documentation','Process validation, optimisation and documentation.')])+'</ol></div></section>'+cta()
pages['solutions.html']=('Solutions','Electronics assembly, semiconductor packaging, battery, cleanroom, MES and spares solutions from ACD Renaissance.',b)
# PRODUCTS
b=hero('Products','Equipment from our global technology partners for assembly, inspection, soldering, packaging and cleaning.',False,True,crumb('Products'))
b+='<section><div class="wrap"><div class="rv"><label style="max-width:420px;margin-bottom:1.2rem">Search products<input id="q" type="search" placeholder="e.g. AOI, reflow, X-ray" autocomplete="off"></label></div><div class="chips rv">'+''.join(f'<button class="chip{" on" if k=="all" else ""}" data-f="{k}">{v}</button>' for k,v in CATS)+'</div><div class="grid g3">'+''.join(pcard(i,p) for i,p in enumerate(P))+'</div><p class="rv" style="margin-top:2rem;color:var(--mut)">Specifications are indicative. Contact us for the latest datasheets and configurations. Photos are illustrative stock photography and do not depict exact models or specific partner product units.</p></div></section>'+cta()
pages['products.html']=('Products','Browse pick & place, AOI, SPI, X-ray, reflow, wave soldering, cleaning, battery and semiconductor equipment.',b)
# INDUSTRIES
b=hero('Industries We Serve','Proven solutions across electronics, semiconductor, energy, automotive and life sciences.',False,True,crumb('Industries'))
b+='<section><div class="wrap"><div class="grid g3">'+''.join(f'<div class="feat rv">{ic(i)}<h3>{n}</h3><p>Equipment, inspection and facility solutions tailored to {n.lower()}.</p></div>' for n,i in IND)+'</div></div></section><section class="alt"><div class="wrap">'+sh('Cleanroom applications','Our turnkey cleanroom and MEP solutions support many controlled environments.',eb='Cleanrooms')+'<div class="grid g4">'+''.join(f'<div class="feat rv" style="padding:1rem 1.2rem"><b>{x}</b></div>' for x in ['Electronics','Automobile','Semiconductor','Food & beverages','Healthcare','Battery','Solar panels','Glass manufacturing','Pharma','Injection moulding','Oncology','OSD','API Biotechnology','R & D Lab','Medical devices'])+'</div></div></section>'+cta()
pages['industries.html']=('Industries','Industries served by ACD Renaissance: electronics, semiconductors, EV batteries, cleanrooms, automotive, solar and pharma.',b)
# PARTNERS
b=hero('Technology Partners','Leading global technologies, backed by local expertise.',False,True,crumb('Technology Partners'))
b+='<section><div class="wrap"><p class="rv" style="color:var(--mut);margin-bottom:1.6rem"><b>EM</b> Electronics Manufacturing &nbsp;|&nbsp; <b>SEMI</b> Semiconductor &amp; Advanced Packaging &nbsp;|&nbsp; <b>BESS</b> Battery &amp; Energy Storage</p><div class="grid g2">'+''.join(f'<div class="prow rv"><div class="lg">{p[0].split(" ")[0]}</div><div><h3>{p[0]}, {p[1]}</h3><p>{p[2]}</p><div class="tg">'+''.join(f'<i>{t}</i>' for t in p[3].split())+'</div></div></div>' for p in PART)+'</div></div></section>'+cta()
pages['partners.html']=('Technology Partners','Authorised partner of Universal Instruments, ASYS, Marantz, Vanstron, SMT, JT, Koki Tec, Hover-Davis, Viscom and more.',b)
# ABOUT
b=hero('About ACD Renaissance LLP','A trusted provider of advanced techno-commercial equipment solutions across India.',False,True,crumb('About'))
b+=f'<section><div class="wrap split"><div class="rv"><h2 style="font-size:clamp(1.6rem,3.6vw,2.4rem)">Driven by Technology, Defined by Trust</h2><p style="margin-top:1rem;color:var(--mut)">ACD Renaissance LLP provides advanced equipment solutions for manufacturing, testing and inspection. We serve Electronics PCB Assembly (SMT, THT and Odd-Form), Advanced Semiconductor Packaging, EV and battery module pack manufacturing and cleanroom infrastructure.</p><p style="margin-top:1rem;color:var(--mut)">With a focus on productivity, innovation and efficiency, our solutions empower manufacturers to enhance throughput, quality and operational excellence.</p></div><img class="rv" src="{photo_url("about")}" alt="Illustrative stock photo of electronics engineers" loading="lazy" width="800" height="500"></div></section>'
b+='<section class="alt"><div class="wrap">'+sh('What sets us apart','',False)+'<div class="grid g4">'+''.join(f'<div class="feat rv">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i,t,d in why)+'</div></div></section><section class="dk"><div class="wrap"><div class="stats rv"><div><b data-n="18" data-s="+">0</b><span>Technology partners</span></div><div><b data-n="6">0</b><span>Industries</span></div><div><b data-n="40" data-s="+">0</b><span>Product lines</span></div></div></div></section>'+cta()
pages['about.html']=('About Us','About ACD Renaissance LLP, Pune: equipment, automation and turnkey solutions for electronics manufacturing.',b)
# CONTACT
b=hero('Contact Us','Tell us what you are building. We will reply with the right solution.',False,True,crumb('Contact'))
b+=f'''<section><div class="wrap cgrid"><div class="rv"><h2 style="font-size:1.8rem;margin-bottom:1.4rem">Reach us at</h2><div class="ci"><div>{ic('pin')}<span><b>ACD Renaissance LLP</b><span>E-303, Spring Meadows, Ambegaon Bk, Pune-411 046, Maharashtra, India</span></span></div><a href="tel:+918411935923">{ic('ph')}<span><b>Phone</b><span>+91 84119 35923 / +91 98215 31920</span></span></a><a href="mailto:{MAIL}">{ic('mail')}<span><b>Email</b><span>{MAIL}</span></span></a><a href="{wal('Hello ACD Renaissance')}" target="_blank" rel="noopener"><span style="background:var(--wa);border-radius:10px;width:2.6rem;height:2.6rem;display:grid;place-items:center">{wai().replace('class="ico "','style="width:1.5rem;height:1.5rem;fill:#fff;stroke:none"')}</span><span><b>WhatsApp</b><span>Chat with our team</span></span></a></div><iframe class="map" title="Map of Ambegaon Bk, Pune" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=73.82%2C18.44%2C73.88%2C18.48&amp;layer=mapnik"></iframe></div>
<form id="wf" class="rv" data-wa="{WA}"><h2 style="font-size:1.5rem">Send an enquiry on WhatsApp</h2><div class="fr"><label>Name<input name="name" required autocomplete="name"></label><label>Company<input name="company" autocomplete="organization"></label></div><div class="fr"><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label><label>Interested in<select name="topic"><option>PCB Assembly & Inspection</option><option>Semiconductor Packaging</option><option>Battery Manufacturing</option><option>Cleanroom & MEP</option><option>MES & Traceability</option><option>Spares & Consumables</option></select></label></div><label>Message<textarea name="msg" rows="5" required></textarea></label><button class="btn wa" type="submit">{wai()}Send via WhatsApp</button></form></div></section>'''
pages['contact.html']=('Contact','Contact ACD Renaissance LLP in Pune by phone, email or WhatsApp.',b)
for fn,(t,d,bd) in pages.items():open(fn,'w').write(page(fn,t,d,bd))
open('.nojekyll','w').write('')
open('README.md','w').write(f'# ACD Renaissance LLP website\n\nStatic multi-page site (v{V}). Illustrative stock photography is linked from Pexels. Product photos are generic visual references, not exact models or specific partner product units. Update PHOTO_IDS and PRODUCT_PHOTOS in `build.py` to change image assignments. Bump `V` in `build.py` and re-run `python3 build.py` to refresh the `?v=` cache tag on CSS, JS and logo links.\n')
print(len(pages),'pages')
