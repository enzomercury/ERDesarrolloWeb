# Genera las páginas internas: páginas locales y blog.
# Uso: python3 scripts/paginas.py
# Para sumar un artículo, agregá un dict a ARTICULOS y volvé a ejecutar.
import json, os, re
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://erdevs.com'
WA = 'https://wa.me/59891619677?text='
FECHA = '2026-12-20'

def wa(t): return WA + quote(t, safe='')

ICON_WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91A9.85 9.85 0 0 0 12.04 2Zm5.82 14.13c-.24.69-1.42 1.32-1.96 1.37-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.93-4.66-4.11-.13-.18-1.1-1.47-1.1-2.8 0-1.33.7-1.99.95-2.26.25-.27.54-.34.72-.34l.52.01c.17.01.39-.06.61.47.23.54.77 1.87.84 2.01.07.13.11.29.02.47-.09.18-.13.29-.27.45-.13.16-.28.35-.4.47-.13.13-.27.28-.12.55.16.27.7 1.15 1.5 1.86 1.03.92 1.9 1.2 2.17 1.34.27.13.43.11.59-.07.16-.18.68-.79.86-1.06.18-.27.36-.23.61-.13.25.09 1.58.75 1.85.88.27.13.45.2.52.31.07.11.07.65-.17 1.33Z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.4" r=".9" fill="currentColor"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'

TXT = {
  'es': dict(html='es-UY', og='es_UY', home='/', skip='Saltar al contenido', menu='Abrir menú', logo='ER|devs, ir al inicio',
             nav=[('/#servicios','Servicios'),('/#planes','Planes'),('/#portfolio','Portfolio'),('/blog/','Blog')],
             talk='Hablemos', contact='/#contacto',
             foot='Desarrollo y diseño web en Uruguay. Sitios rápidos, con identidad y listos para Google.',
             footnav=[('/#servicios','Servicios'),('/#planes','Planes'),('/#portfolio','Portfolio'),('/blog/','Blog'),('/diseno-web-artigas/','Diseño web en Artigas'),('/#contacto','Contacto')],
             footlabel='Pie de página', made='Hecho a mano en Artigas, Uruguay 🇺🇾', mail='Correo electrónico',
             wafloat='Escribir por WhatsApp', wamsg='Hola Enzo, vengo desde erdevs.com.', crumbs='Ruta de navegación', start='Inicio'),
  'pt': dict(html='pt-BR', og='pt_BR', home='/pt/', skip='Pular para o conteúdo', menu='Abrir menu', logo='ER|devs, ir para o início',
             nav=[('/pt/#servicos','Serviços'),('/pt/#planos','Planos'),('/pt/#portfolio','Portfólio'),('/pt/#sobre-mim','Sobre mim')],
             talk='Vamos conversar', contact='/pt/#contato',
             foot='Criação de sites no Uruguai e na fronteira com o Brasil. Sites rápidos, com identidade e prontos para o Google.',
             footnav=[('/pt/#servicos','Serviços'),('/pt/#planos','Planos'),('/pt/#portfolio','Portfólio'),('/pt/criacao-de-sites-quarai/','Criação de sites em Quaraí'),('/pt/#contato','Contato')],
             footlabel='Rodapé', made='Feito à mão em Artigas, Uruguai 🇺🇾', mail='E-mail',
             wafloat='Falar pelo WhatsApp', wamsg='Olá Enzo, vim pelo erdevs.com.', crumbs='Navegação', start='Início'),
}

def page(lang, path, title, desc, body, ld, og_type='website', crumbs=None):
    t = TXT[lang]; url = SITE + path
    nav = ''.join(f'\n        <li><a href="{h}">{n}</a></li>' for h, n in t['nav'])
    es_cur = ' aria-current="true"' if lang == 'es' else ''
    pt_cur = ' aria-current="true"' if lang == 'pt' else ''
    footnav = ''.join(f'<a href="{h}">{n}</a>' for h, n in t['footnav'])
    other = '<a href="/pt/" hreflang="pt" lang="pt">Português</a>' if lang == 'es' else '<a href="/" hreflang="es" lang="es">Español</a>'
    if crumbs:
        items = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + h} for i, (h, n) in enumerate(crumbs)]
        ld = ld + [{'@type': 'BreadcrumbList', 'itemListElement': items}]
    ld_json = json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False, indent=2)
    return f'''<!DOCTYPE html>
<html lang="{t['html']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="Enzo Román Celada">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#16171B">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="{t['og']}">
  <meta property="og:site_name" content="ER|devs">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{SITE}/img/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/img/og-image.jpg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
  <script type="application/ld+json">
{ld_json}
  </script>
  <link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
  <a class="skip" href="#contenido">{t['skip']}</a>
  <div class="bg" aria-hidden="true"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div></div>

  <header class="header" id="header">
    <div class="container nav">
      <a href="{t['home']}" class="logo" aria-label="{t['logo']}">
        <img class="logo-mark" src="/favicon.svg" width="36" height="36" alt="">
        <span><span class="bar">&lt;</span>ER<span class="bar">/&gt;</span> devs</span>
      </a>
      <button class="menu-btn" id="menuBtn" aria-label="{t['menu']}" aria-expanded="false" aria-controls="navLinks">
        <span></span><span></span><span></span>
      </button>
      <ul class="nav-links" id="navLinks">{nav}
        <li><span class="lang" aria-label="Idioma"><a href="/" hreflang="es" lang="es"{es_cur}>ES</a><a href="/pt/" hreflang="pt" lang="pt"{pt_cur}>PT</a></span></li>
        <li><a href="{t['contact']}" class="btn btn-primary">{t['talk']}</a></li>
      </ul>
    </div>
  </header>

  <main id="contenido">
{body}
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a href="{t['home']}" class="logo"><img class="logo-mark" src="/favicon.svg" width="36" height="36" alt=""><span><span class="bar">&lt;</span>ER<span class="bar">/&gt;</span> devs</span></a>
          <p>{t['foot']}</p>
        </div>
        <nav aria-label="{t['footlabel']}">
          {footnav}{other}
        </nav>
        <div class="socials">
          <a href="https://wa.me/59891619677" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a>
          <a href="https://www.instagram.com/enzomercury/" target="_blank" rel="noopener" aria-label="Instagram @enzomercury">{ICON_IG}</a>
          <a href="mailto:enzoromanal@gmail.com" aria-label="{t['mail']}">{ICON_MAIL}</a>
        </div>
      </div>
      <div class="copy">
        <span>© <span id="year">2026</span> ER|devs · Enzo Román Celada</span>
        <span>{t['made']}</span>
      </div>
    </div>
  </footer>

  <a class="wa-float" href="{wa(t['wamsg'])}" target="_blank" rel="noopener" aria-label="{t['wafloat']}">
    {ICON_WA}
  </a>
  <script src="/assets/main.js" defer></script>
</body>
</html>
'''

def crumbs_html(lang, items):
    lis = ''.join(f'<li><a href="{h}">{n}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{n}</li>'
                  for i, (h, n) in enumerate(items))
    return f'<nav aria-label="{TXT[lang]["crumbs"]}"><ol class="crumbs">{lis}</ol></nav>'

def faq_html(qs):
    return '\n'.join(f'          <details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs)

def faq_ld(qs):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in qs]}

def cta(title, label, msg):
    return f'''        <div class="cta-band reveal">
          <h2>{title}</h2>
          <a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{label}</a>
        </div>'''

def work_mini(img, alt, tags, title, text, delay=''):
    t = ''.join(f'<span class="tag{" teal" if c else ""}">{n}</span>' for n, c in tags)
    d = f' {delay}' if delay else ''
    return f'''          <article class="work tilt reveal{d}">
            <div class="cover"><img src="/img/portfolio/{img}.webp" width="800" height="500" alt="{alt}" loading="lazy" decoding="async"></div>
            <div class="work-body">
              <div class="tags">{t}</div>
              <h3>{title}</h3>
              <p>{text}</p>
            </div>
          </article>'''

def write(path, html):
    out = os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print('ok', path)

BIZ = {'@id': SITE + '/#negocio'}

# ======================================================================
# Página local: Diseño web en Artigas
# ======================================================================
def artigas():
    path = '/diseno-web-artigas/'
    qs = [
      ('¿Nos podemos reunir en persona?', 'Sí. Si estás en la ciudad de Artigas, coordinamos una reunión presencial. Para el resto del departamento y del país trabajamos por WhatsApp y videollamada.'),
      ('¿Podés hacer un sitio en español y portugués?', 'Sí. Para comercios que también le venden a clientes de Quaraí y del sur de Brasil, armo sitios bilingües, con cada idioma bien indexado en Google.'),
      ('¿Cuánto cuesta una página web?', 'Depende del tipo de sitio y de lo que necesites. El presupuesto es sin costo y cerrado: sabés desde el principio cuánto vas a pagar. En el blog explico <a href="/blog/cuanto-cuesta-una-pagina-web-en-uruguay/">qué factores definen el precio</a>.'),
      ('¿Cómo empezamos?', 'Escribime por WhatsApp contándome qué hacés y qué necesitás. Con eso te propongo un plan, plazos y presupuesto.'),
    ]
    body = f'''    <section class="page-hero">
      <div class="container">
        {crumbs_html('es', [('/', 'Inicio'), (path, 'Diseño web en Artigas')])}
        <p class="eyebrow">Artigas · Uruguay</p>
        <h1>Diseño web en <span class="grad-text">Artigas</span>, hecho por alguien de acá.</h1>
        <p class="lead">Páginas web, tiendas online y landing pages para comercios, emprendimientos e instituciones del departamento de Artigas. Con atención cercana, en español y en portugués.</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="{wa('Hola Enzo, soy de Artigas y quiero consultar por una página web.')}" target="_blank" rel="noopener">{ICON_WA} Escribime por WhatsApp</a>
          <a class="btn btn-ghost" href="/#planes">Ver planes</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:2rem">
      <div class="container split">
        <div class="reveal">
          <p class="eyebrow">Por qué trabajar con alguien local</p>
          <h2 style="font-size:clamp(1.8rem,3.6vw,2.6rem);margin-bottom:1.2rem">Tu sitio, con alguien que conoce <span class="grad-text">el lugar</span>.</h2>
          <p style="color:var(--muted)">Vivo y trabajo en Artigas. Conozco cómo se mueve el comercio de la ciudad, la relación con Quaraí y lo que busca la gente cuando necesita un servicio en la zona.</p>
          <ul class="places" aria-label="Zona de trabajo">
            <li>Artigas</li><li>Bella Unión</li><li>Tomás Gomensoro</li><li>Baltasar Brum</li><li>Quaraí (BR)</li><li>Todo Uruguay, en línea</li>
          </ul>
        </div>
        <ul class="checklist reveal d1">
          <li><span><strong>Trato directo.</strong> Hablás conmigo de principio a fin, sin intermediarios.</span></li>
          <li><span><strong>Reuniones en persona</strong> en la ciudad de Artigas, si lo preferís.</span></li>
          <li><span><strong>Sitios bilingües</strong> para venderle también a clientes de Brasil.</span></li>
          <li><span><strong>Preparado para Google:</strong> tu negocio aparece cuando alguien busca lo que hacés en Artigas.</span></li>
          <li><span><strong>Perfil de Empresa en Google</strong> configurado, para salir en el mapa.</span></li>
          <li><span><strong>Acompañamiento después del lanzamiento,</strong> para cambios y mejoras.</span></li>
        </ul>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Hecho en Artigas</p>
          <h2>Proyectos de la <span class="grad-text">ciudad</span>.</h2>
        </div>
        <div class="works">
{work_mini('artdukiria', 'Tienda online de Artdukiria Creaciones', [('Tienda online', 0), ('Emprendimiento', 1)], 'Artdukiria Creaciones', 'Tienda de piezas artesanales en trapillo hechas en Artigas, con catálogo, pedidos personalizados y carrito.')}
{work_mini('sitios-memoria', 'Sección de noticias de Sitios de Memoria de Artigas', [('Sitio web', 0), ('Memoria y DD. HH.', 1)], 'Sitios de Memoria de Artigas', 'Portal del Grupo Pro Sitios de Memoria: los sitios, el recorrido, noticias, artículos y multimedia.', 'd1')}
{work_mini('diario-comunicadores', 'Portada de Diario de comunicadores', [('Educación', 1), ('Portafolio colectivo', 0)], 'Diario de comunicadores', 'Portafolio colectivo de estudiantes del CTT en Comunicación Social del Centro Pedro Figari de Artigas.', 'd2')}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="container">
        <div class="section-head center reveal">
          <p class="eyebrow">Preguntas frecuentes</p>
          <h2>Antes de <span class="grad-text">empezar</span>.</h2>
        </div>
        <div class="faq">
{faq_html(qs)}
        </div>
        <div style="margin-top:4.5rem">
{cta('¿Tenés un comercio o un proyecto en Artigas? Contame y lo llevamos a la web.', 'Escribime', 'Hola Enzo, tengo un proyecto en Artigas y quiero una página web.')}
        </div>
      </div>
    </section>'''
    ld = [
      {'@type': 'WebPage', '@id': SITE + path + '#pagina', 'url': SITE + path, 'name': 'Diseño web en Artigas', 'inLanguage': 'es-UY',
       'isPartOf': {'@id': SITE + '/#web'}, 'about': BIZ},
      {'@type': 'Service', 'name': 'Diseño y desarrollo web en Artigas', 'serviceType': 'Diseño web', 'provider': BIZ,
       'areaServed': [{'@type': 'City', 'name': n} for n in ['Artigas', 'Bella Unión', 'Tomás Gomensoro', 'Baltasar Brum', 'Quaraí']]},
      faq_ld(qs),
    ]
    write(path, page('es', path, 'Diseño web en Artigas, Uruguay | ER|devs',
          'Diseño y desarrollo de páginas web en Artigas: sitios para comercios, tiendas online y landing pages, con atención en persona, en español y portugués.',
          body, ld, crumbs=[('/', 'Inicio'), (path, 'Diseño web en Artigas')]))

# ======================================================================
# Página local en portugués: Criação de sites em Quaraí
# ======================================================================
def quarai():
    path = '/pt/criacao-de-sites-quarai/'
    qs = [
      ('Você atende em português?', 'Sim. Todo o atendimento pode ser em português: conversa, proposta, textos do site e suporte depois da entrega.'),
      ('Dá para fazer um site em português e espanhol?', 'Sim. Para quem vende dos dois lados da fronteira, faço sites bilíngues, com cada idioma bem indexado no Google.'),
      ('Podemos nos reunir pessoalmente?', 'Sim, em Artigas, do outro lado da ponte. Também trabalho pelo WhatsApp e por videochamada.'),
      ('Como começamos?', 'Me chame no WhatsApp contando o que você faz e o que precisa. Com isso eu envio uma proposta com prazos e orçamento.'),
    ]
    body = f'''    <section class="page-hero">
      <div class="container">
        {crumbs_html('pt', [('/pt/', 'Início'), (path, 'Criação de sites em Quaraí')])}
        <p class="eyebrow">Quaraí · Artigas · Fronteira</p>
        <h1>Criação de sites em <span class="grad-text">Quaraí</span> e na fronteira.</h1>
        <p class="lead">Do outro lado da ponte, em Artigas: sites, lojas virtuais e landing pages para comércios, profissionais e projetos da fronteira. Atendimento em português.</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="{wa('Olá Enzo, sou de Quaraí e quero um orçamento para um site.')}" target="_blank" rel="noopener">{ICON_WA} Fale comigo no WhatsApp</a>
          <a class="btn btn-ghost" href="/pt/#planos">Ver planos</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:2rem">
      <div class="container split">
        <div class="reveal">
          <p class="eyebrow">Por que trabalhar comigo</p>
          <h2 style="font-size:clamp(1.8rem,3.6vw,2.6rem);margin-bottom:1.2rem">Um site pensado para <span class="grad-text">os dois lados</span> da ponte.</h2>
          <p style="color:var(--muted)">Moro em Artigas e conheço a vida da fronteira: clientes que compram nos dois países, que falam português e espanhol e que procuram serviços na região.</p>
          <ul class="places" aria-label="Região de atendimento">
            <li>Quaraí</li><li>Artigas (UY)</li><li>Fronteira oeste do RS</li><li>Todo o Brasil, online</li>
          </ul>
        </div>
        <ul class="checklist reveal d1">
          <li><span><strong>Atendimento em português,</strong> do primeiro contato ao suporte.</span></li>
          <li><span><strong>Sites bilíngues</strong> para vender no Brasil e no Uruguai.</span></li>
          <li><span><strong>Botão de WhatsApp</strong> e formulários que chegam direto a você.</span></li>
          <li><span><strong>Pronto para o Google:</strong> seu negócio aparece quando procuram pelo que você faz.</span></li>
          <li><span><strong>Perfil da Empresa no Google</strong> configurado, para aparecer no mapa.</span></li>
          <li><span><strong>Acompanhamento depois do lançamento,</strong> para mudanças e melhorias.</span></li>
        </ul>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="container">
        <div class="section-head center reveal">
          <p class="eyebrow">Perguntas frequentes</p>
          <h2>Antes de <span class="grad-text">começar</span>.</h2>
        </div>
        <div class="faq">
{faq_html(qs)}
        </div>
        <div style="margin-top:4.5rem">
{cta('Tem um comércio ou projeto na fronteira? Me conte e levamos para a web.', 'Falar agora', 'Olá Enzo, tenho um projeto na fronteira e quero um site.')}
        </div>
      </div>
    </section>'''
    ld = [
      {'@type': 'WebPage', '@id': SITE + path + '#pagina', 'url': SITE + path, 'name': 'Criação de sites em Quaraí', 'inLanguage': 'pt-BR',
       'isPartOf': {'@id': SITE + '/#web'}, 'about': BIZ},
      {'@type': 'Service', 'name': 'Criação de sites em Quaraí e na fronteira', 'serviceType': 'Criação de sites', 'provider': BIZ,
       'areaServed': [{'@type': 'City', 'name': 'Quaraí'}, {'@type': 'City', 'name': 'Artigas'}, {'@type': 'State', 'name': 'Rio Grande do Sul'}]},
      faq_ld(qs),
    ]
    write(path, page('pt', path, 'Criação de sites em Quaraí e na fronteira | ER|devs',
          'Criação de sites, lojas virtuais e landing pages em Quaraí e na fronteira com Artigas. Atendimento em português e sites bilíngues.',
          body, ld, crumbs=[('/pt/', 'Início'), (path, 'Criação de sites em Quaraí')]))

# ======================================================================
# Blog
# ======================================================================
ARTICULOS = [
  dict(
    slug='cuanto-cuesta-una-pagina-web-en-uruguay',
    titulo='¿Cuánto cuesta una página web en Uruguay? Lo que define el precio',
    desc='Por qué no hay un precio único para una página web, qué factores lo definen, qué se paga una vez y qué todos los años, y cómo pedir presupuestos comparables.',
    resumen='Por qué no hay un precio único, qué se paga una vez y qué todos los años, y cómo comparar presupuestos sin llevarte sorpresas.',
    minutos=6,
    cuerpo='''
<p>Es la primera pregunta que me hacen, y la respuesta honesta es: <strong>depende</strong>. No es una evasiva. Una página web puede ser una sola pantalla con tu WhatsApp o una tienda con cientos de productos y pagos en línea, y entre esos extremos hay mucha distancia. Lo útil es entender <strong>qué mueve el precio</strong>, para saber qué estás pagando y comparar propuestas con criterio.</p>

<h2>Los cinco factores que definen el precio</h2>

<h3>1. El tipo de sitio</h3>
<p>Es lo que más pesa. A grandes rasgos, de menor a mayor complejidad:</p>
<ul>
  <li><strong>Landing page:</strong> una sola página con un objetivo claro, como presentar un servicio, lanzar un producto o juntar inscripciones.</li>
  <li><strong>Sitio institucional:</strong> varias secciones (quiénes somos, servicios, galería, contacto) para un comercio, un profesional o una institución.</li>
  <li><strong>Tienda online:</strong> catálogo, carrito, pagos, envíos y un panel para gestionar productos y stock.</li>
</ul>

<h3>2. El contenido: cuánto hay y quién lo hace</h3>
<p>Textos, fotos, logo, videos. Si ya los tenés listos, el trabajo es menor. Si hay que escribirlos, sacar fotos o diseñar la identidad visual desde cero, eso también es trabajo, y tiene que estar en el presupuesto.</p>

<h3>3. Las funciones</h3>
<p>Un formulario de contacto no es lo mismo que un sistema de reservas, pagos en línea, un área privada para clientes o un sitio en dos idiomas. Cada función suma desarrollo, pruebas y mantenimiento.</p>

<h3>4. Diseño a medida o plantilla</h3>
<p>Una plantilla es más rápida y económica, pero tu sitio se va a parecer al de muchos otros. Un diseño a medida parte de tu marca y de tu público. Las dos opciones son válidas: depende de cuánto pese la imagen en tu negocio.</p>

<h3>5. Lo que viene después</h3>
<p>Un sitio no termina el día que se publica. Hay que actualizarlo, hacer copias de seguridad, renovar servicios y, a veces, sumar contenido. Preguntá siempre qué pasa después de la entrega.</p>

<h2>Lo que se paga una vez y lo que se paga todos los años</h2>
<p>Es la confusión más común. Conviene separar:</p>
<ul>
  <li><strong>Pago único:</strong> el diseño y desarrollo del sitio.</li>
  <li><strong>Pagos recurrentes:</strong> el <strong>dominio</strong> (tu dirección, por ejemplo <em>tunegocio.com.uy</em>), el <strong>hosting</strong> (el servidor donde vive el sitio) y, si lo contratás, el <strong>mantenimiento</strong>.</li>
</ul>
<p>Un presupuesto claro te dice cuánto es cada cosa y cada cuánto se paga.</p>

<h2>Cómo pedir presupuestos que se puedan comparar</h2>
<p>Si pedís varias cotizaciones, contá lo mismo en todos los pedidos:</p>
<ol>
  <li>A qué te dedicás y a quién le querés llegar.</li>
  <li>Qué querés que haga la persona que entra: que te escriba, que compre, que se inscriba.</li>
  <li>Qué secciones imaginás y qué funciones necesitás.</li>
  <li>Qué contenido tenés listo y qué falta.</li>
  <li>Para cuándo lo necesitás.</li>
  <li>Dos o tres sitios que te gusten, y por qué.</li>
</ol>

<h2>Tres señales de alerta</h2>
<ul>
  <li><strong>El dominio queda a nombre del desarrollador.</strong> Tiene que estar a tu nombre: es tu dirección en internet.</li>
  <li><strong>No te dan acceso a tu propio sitio.</strong> Tenés derecho a tus contenidos y a poder cambiar de proveedor.</li>
  <li><strong>Un precio cerrado sin preguntar nada.</strong> Si no te preguntaron qué necesitás, difícilmente el presupuesto lo contemple.</li>
</ul>

<blockquote>Un buen presupuesto no es el más barato ni el más caro: es el que explica qué incluye, qué no y cuánto cuesta mantenerlo.</blockquote>
'''),
  dict(
    slug='instagram-o-pagina-web',
    titulo='¿Instagram o página web? Qué necesita tu emprendimiento',
    desc='Instagram y una página web cumplen funciones distintas. Qué hace bien cada uno, cuáles son sus límites y cuándo conviene tener las dos cosas.',
    resumen='Qué hace bien cada uno, cuáles son sus límites y por qué casi siempre la respuesta es usarlos juntos, cada uno para lo suyo.',
    minutos=5,
    cuerpo='''
<p>Muchos emprendimientos arrancan en Instagram, y tiene sentido: es gratis, es inmediato y ahí está la gente. La pregunta aparece cuando el negocio crece: <strong>¿hace falta una página web o alcanza con Instagram?</strong> Spoiler: no compiten, cumplen funciones distintas.</p>

<h2>Lo que Instagram hace bien</h2>
<ul>
  <li><strong>Mostrar el día a día</strong> y generar cercanía con fotos, historias y videos.</li>
  <li><strong>Construir comunidad:</strong> comentarios, mensajes, interacción.</li>
  <li><strong>Que te descubran</strong> personas que todavía no te conocen.</li>
</ul>

<h2>Sus límites</h2>
<ul>
  <li><strong>No es tuyo.</strong> Las reglas, el alcance y hasta tu cuenta dependen de la plataforma.</li>
  <li><strong>Cuesta encontrar información.</strong> Precios, horarios o catálogo quedan perdidos entre publicaciones.</li>
  <li><strong>No aparece bien en Google.</strong> Quien busca "materas artesanales en Artigas" difícilmente llegue a una publicación de Instagram.</li>
  <li><strong>Hay que tener cuenta</strong> para ver bien el perfil, y no todos tus clientes la tienen.</li>
</ul>

<h2>Lo que aporta una página web</h2>
<ul>
  <li><strong>Es tu espacio:</strong> tu dominio, tu diseño, tus reglas.</li>
  <li><strong>Aparece en Google</strong> cuando alguien busca lo que hacés.</li>
  <li><strong>Ordena la información:</strong> catálogo, precios, preguntas frecuentes, formas de pago y de envío.</li>
  <li><strong>Da confianza.</strong> Para muchos clientes, un negocio con sitio propio es un negocio más serio.</li>
</ul>

<h2>Entonces, ¿qué conviene?</h2>
<p>Pensalo así: <strong>Instagram atrae y la web convierte</strong>. Las redes generan interés, y el sitio es donde ese interés se transforma en una consulta, un pedido o una compra. El link de tu biografía tendría que llevar a tu web, no al revés.</p>
<p>¿Hay casos en los que alcanza con Instagram? Sí: si recién empezás, vendés poco volumen y todo se resuelve por mensaje. Pero cuando empezás a repetir las mismas respuestas todos los días o a perder clientes que te buscan en Google, es momento de tener tu sitio.</p>

<blockquote>Una buena señal: si contestás diez veces por día "¿cuánto sale?" o "¿hacen envíos?", esa información necesita estar en una página web.</blockquote>
'''),
  dict(
    slug='como-aparecer-en-google-negocio-local',
    titulo='7 claves para que tu negocio aparezca en Google',
    desc='Pasos concretos para que un comercio o emprendimiento local aparezca en Google y en Google Maps: perfil de empresa, sitio, contenido y reseñas.',
    resumen='Pasos concretos para que tu comercio aparezca cuando alguien de tu ciudad busca lo que hacés, en Google y en el mapa.',
    minutos=6,
    cuerpo='''
<p>Cuando alguien necesita un servicio, lo primero que hace es buscarlo en el celular: "peluquería en Artigas", "venta de materas", "diseño web cerca". Aparecer en esas búsquedas no es magia ni depende solo de pagar publicidad. Hay pasos concretos, y muchos los podés hacer vos.</p>

<h2>1. Creá tu Perfil de Empresa en Google</h2>
<p>Es gratis y es lo que hace que aparezcas en el mapa y en el recuadro lateral de los resultados. Completá todo: rubro, horarios, teléfono, sitio web, zona de atención y fotos reales. Un perfil completo genera más confianza y más clics.</p>

<h2>2. Tené un sitio propio y rápido</h2>
<p>Google prioriza sitios que cargan rápido y se ven bien en el celular, porque la mayoría de las búsquedas son desde ahí. Un sitio lento o que no se adapta a la pantalla pierde visitas antes de que lean una línea.</p>

<h2>3. Decí claramente qué hacés y dónde</h2>
<p>El título y la descripción de tu página tienen que decir qué ofrecés y en qué lugar. "Inicio" no le dice nada a Google; "Venta de materas artesanales en Artigas" sí. Lo mismo para los títulos de cada sección.</p>

<h2>4. Respondé las preguntas de tus clientes</h2>
<p>Precios orientativos, formas de pago, envíos, horarios, cómo trabajás. Cada pregunta que respondés en tu sitio es una búsqueda en la que podés aparecer, y una consulta menos que contestar a mano.</p>

<h2>5. Que tus datos sean siempre los mismos</h2>
<p>Nombre, dirección y teléfono tienen que ser idénticos en tu sitio, en tu Perfil de Empresa y en tus redes. Para Google, la coherencia es una señal de que tu negocio es real y está activo.</p>

<h2>6. Pedí reseñas, y respondelas</h2>
<p>Las reseñas en Google influyen en tu posición y en la decisión de quien te encuentra. Pediles a tus clientes conformes que dejen su opinión, y respondé todas, también las negativas, con respeto.</p>

<h2>7. Registrá tu sitio en Google Search Console</h2>
<p>Es una herramienta gratuita de Google que te muestra con qué búsquedas aparecés, cuántas personas hacen clic y si hay algún problema técnico. Es la forma de dejar de adivinar y empezar a medir.</p>

<blockquote>El posicionamiento local se construye de a poco, pero se acumula: cada paso que das hoy sigue sumando dentro de un año.</blockquote>
'''),
]

def blog():
    base = '/blog/'
    cards = []
    for i, a in enumerate(ARTICULOS):
        d = ['', ' d1', ' d2'][i % 3]
        cards.append(f'''          <article class="card post-card tilt reveal{d}">
            <p class="meta">{a['minutos']} min de lectura</p>
            <h2><a href="{base}{a['slug']}/">{a['titulo']}</a></h2>
            <p>{a['resumen']}</p>
            <a class="work-link" href="{base}{a['slug']}/">Leer artículo {ARROW}</a>
          </article>''')
    body = f'''    <section class="page-hero">
      <div class="container">
        {crumbs_html('es', [('/', 'Inicio'), (base, 'Blog')])}
        <p class="eyebrow">Blog</p>
        <h1>Ideas claras para tu <span class="grad-text">presencia digital</span>.</h1>
        <p class="lead">Guías prácticas sobre páginas web, Google y herramientas digitales para comercios, emprendimientos e instituciones.</p>
      </div>
    </section>
    <section class="section" style="padding-top:1rem">
      <div class="container">
        <div class="posts">
{chr(10).join(cards)}
        </div>
      </div>
    </section>'''
    ld = [{'@type': 'Blog', '@id': SITE + base + '#blog', 'url': SITE + base, 'name': 'Blog de ER|devs', 'inLanguage': 'es-UY',
           'publisher': BIZ,
           'blogPost': [{'@type': 'BlogPosting', 'headline': a['titulo'], 'url': f"{SITE}{base}{a['slug']}/"} for a in ARTICULOS]}]
    write(base, page('es', base, 'Blog | ER|devs · Desarrollo web en Uruguay',
          'Guías prácticas sobre páginas web, Google y herramientas digitales para comercios y emprendimientos de Uruguay.',
          body, ld, crumbs=[('/', 'Inicio'), (base, 'Blog')]))

    for a in ARTICULOS:
        path = f"{base}{a['slug']}/"
        otros = [o for o in ARTICULOS if o is not a]
        rel = ''.join(f'<li><a href="{base}{o["slug"]}/">{o["titulo"]}</a></li>' for o in otros)
        body = f'''    <article>
      <section class="page-hero" style="padding-bottom:1.5rem">
        <div class="container prose" style="font-size:1rem">
          {crumbs_html('es', [('/', 'Inicio'), (base, 'Blog'), (path, a['titulo'])])}
          <h1 style="font-size:clamp(2rem,4.6vw,3.1rem)">{a['titulo']}</h1>
          <p class="post-meta"><span>Por Enzo Román Celada</span><span>{a['minutos']} min de lectura</span></p>
        </div>
      </section>
      <div class="container">
        <div class="prose">
{a['cuerpo'].strip()}
          <h2>Seguí leyendo</h2>
          <ul>{rel}</ul>
        </div>
        <div class="post-cta">
{cta('¿Querés que veamos tu caso? Te respondo personalmente.', 'Escribime', 'Hola Enzo, leí tu artículo "' + a['titulo'] + '" y quiero consultarte.')}
        </div>
      </div>
    </article>'''
        ld = [{'@type': 'BlogPosting', '@id': SITE + path + '#articulo', 'headline': a['titulo'], 'description': a['desc'],
               'url': SITE + path, 'mainEntityOfPage': SITE + path, 'inLanguage': 'es-UY',
               'datePublished': FECHA, 'dateModified': FECHA, 'image': SITE + '/img/og-image.jpg',
               'author': {'@id': SITE + '/#enzo', '@type': 'Person', 'name': 'Enzo Román Celada', 'url': SITE + '/'},
               'publisher': BIZ, 'isPartOf': {'@id': SITE + base + '#blog'}}]
        write(path, page('es', path, a['titulo'] + ' | ER|devs', a['desc'], body, ld, og_type='article',
              crumbs=[('/', 'Inicio'), (base, 'Blog'), (path, a['titulo'])]))

def sitemap():
    urls = [('/', ['es', 'pt']), ('/pt/', ['es', 'pt']), ('/diseno-web-artigas/', None), ('/pt/criacao-de-sites-quarai/', None), ('/blog/', None)]
    urls += [(f"/blog/{a['slug']}/", None) for a in ARTICULOS]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, alt in urls:
        out.append('  <url>')
        out.append(f'    <loc>{SITE}{u}</loc>')
        out.append(f'    <lastmod>{FECHA}</lastmod>')
        if alt:
            out.append(f'    <xhtml:link rel="alternate" hreflang="es" href="{SITE}/"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="pt" href="{SITE}/pt/"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>')
        out.append('  </url>')
    out.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(out) + '\n')
    print('ok sitemap')

if __name__ == '__main__':
    artigas(); quarai(); blog(); sitemap()
