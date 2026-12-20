# Genera pt/index.html a partir de index.html.
# Uso: python3 scripts/generar-pt.py index.html pt/index.html
# Si cambiás un texto en español, actualizá también su traducción en la lista T.
import re, sys, urllib.parse as u
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

# 1) Replace JSON-LD with a Portuguese version
ld_pt = '''<script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebPage",
        "@id": "https://erdevs.com/pt/#pagina",
        "url": "https://erdevs.com/pt/",
        "name": "ER|devs · Criação de Sites e Desenvolvimento Web",
        "inLanguage": "pt-BR",
        "isPartOf": { "@id": "https://erdevs.com/#web" },
        "about": { "@id": "https://erdevs.com/#negocio" },
        "description": "Criação de sites, landing pages e lojas virtuais para o Uruguai e a fronteira com o Brasil. Atendimento em português e espanhol.",
        "dateModified": "2026-12-20"
      },
      {
        "@type": "ProfessionalService",
        "@id": "https://erdevs.com/#negocio",
        "name": "ER|devs",
        "url": "https://erdevs.com/",
        "telephone": "+59891619677",
        "email": "enzoromanal@gmail.com",
        "address": { "@type": "PostalAddress", "addressLocality": "Artigas", "addressCountry": "UY" },
        "description": "Estúdio de criação de sites de Enzo Román Celada, em Artigas (Uruguai), na fronteira com Quaraí. Sites, landing pages, lojas virtuais, SEO e manutenção, em português e espanhol.",
        "geo": { "@type": "GeoCoordinates", "latitude": -30.4, "longitude": -56.4667 },
        "areaServed": [ { "@type": "City", "name": "Quaraí" }, { "@type": "City", "name": "Artigas" }, { "@type": "Country", "name": "Uruguai" }, { "@type": "Country", "name": "Brasil" } ],
        "availableLanguage": ["pt", "es"],
        "sameAs": ["https://www.instagram.com/enzomercury/"]
      },
      {
        "@type": "FAQPage",
        "mainEntity": [
          { "@type": "Question", "name": "Quanto tempo leva para um site ficar pronto?",
            "acceptedAnswer": { "@type": "Answer", "text": "Uma landing page costuma ficar pronta em 1 a 2 semanas. Um site institucional completo ou uma loja virtual leva de 3 a 6 semanas, conforme o conteúdo e as funcionalidades." } },
          { "@type": "Question", "name": "Quanto custa um site?",
            "acceptedAnswer": { "@type": "Answer", "text": "Depende do tipo de site, da quantidade de seções e das funcionalidades de que você precisa. Cada orçamento é sob medida e gratuito: me conte seu projeto pelo WhatsApp e eu respondo com uma proposta." } },
          { "@type": "Question", "name": "O site vai aparecer no Google?",
            "acceptedAnswer": { "@type": "Answer", "text": "Sim. Todo site é entregue com SEO técnico: títulos e descrições, dados estruturados, sitemap, velocidade otimizada e cadastro no Google Search Console." } },
          { "@type": "Question", "name": "Você atende clientes do Brasil?",
            "acceptedAnswer": { "@type": "Answer", "text": "Sim. Atendo à distância clientes de todo o Uruguai e da fronteira com o Brasil, em português e espanhol." } },
          { "@type": "Question", "name": "Posso atualizar o conteúdo depois?",
            "acceptedAnswer": { "@type": "Answer", "text": "Sim. Você pode contratar um plano de manutenção ou receber uma capacitação para fazer alterações por conta própria." } }
        ]
      }
    ]
  }
  </script>'''
s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ld_pt, s, count=1, flags=re.S)

# 2) WhatsApp prefilled messages
wa = {
 'Hola Enzo, me interesa el plan Landing page.': 'Olá Enzo, tenho interesse no plano Landing page.',
 'Hola Enzo, me interesa el plan Sitio profesional.': 'Olá Enzo, tenho interesse no plano Site profissional.',
 'Hola Enzo, me interesa el plan Tienda online.': 'Olá Enzo, tenho interesse no plano Loja virtual.',
 'Hola Enzo, quiero agendar una charla sobre mi proyecto.': 'Olá Enzo, quero marcar uma conversa sobre meu projeto.',
 'Hola Enzo, quiero consultar por mantenimiento o mejoras de mi sitio actual.': 'Olá Enzo, quero saber sobre manutenção ou melhorias no meu site atual.',
 'Hola Enzo, quiero consultar por una página web.': 'Olá Enzo, quero um orçamento para um site.',
 'Hola Enzo, quiero coordinar un taller o propuesta educativa.': 'Olá Enzo, quero combinar uma oficina ou proposta educativa.',
 'Hola Enzo, vengo desde erdevs.com.': 'Olá Enzo, vim pelo erdevs.com.',
}
def fix_wa(m):
    txt = u.unquote(m.group(1))
    if txt not in wa: raise SystemExit('WA sin traducir: ' + txt)
    return 'wa.me/59891619677?text=' + u.quote(wa[txt], safe='')
s = re.sub(r'wa\.me/59891619677\?text=([^"]+)', fix_wa, s)
s = s.replace('mailto:enzoromanal@gmail.com?subject=Consulta%20desde%20erdevs.com', 'mailto:enzoromanal@gmail.com?subject=' + u.quote('Contato pelo erdevs.com', safe=''))

# 3) Text replacements: (spanish, portuguese). Each must exist.
T = [
 ('<html lang="es-UY">', '<html lang="pt-BR">'),
 ('<title>ER|devs · Diseño y desarrollo web en Artigas y todo Uruguay | Enzo Román</title>', '<title>ER|devs · Criação de sites em Artigas, no Uruguai e na fronteira | Enzo Román</title>'),
 ('content="Diseño y desarrollo web desde Artigas para todo Uruguay y la frontera con Brasil: sitios web, landing pages, tiendas online, SEO y mantenimiento. Sitios rápidos, visibles en Google y adaptados a celulares. Atención en español y portugués."',
  'content="Criação de sites a partir de Artigas para todo o Uruguai e a fronteira com o Brasil: sites, landing pages, lojas virtuais, SEO e manutenção. Sites rápidos, visíveis no Google e adaptados ao celular. Atendimento em português e espanhol."'),
 ('<link rel="canonical" href="https://erdevs.com/">', '<link rel="canonical" href="https://erdevs.com/pt/">'),
 ('content="Artigas, Uruguay"', 'content="Artigas, Uruguai"'),
 ('<!-- Iconos -->', '<!-- Ícones -->'),
 ('content="es_UY"', 'content="pt_BR"'),
 ('<meta property="og:url" content="https://erdevs.com/">', '<meta property="og:url" content="https://erdevs.com/pt/">'),
 ('<meta property="og:title" content="ER|devs · Desarrollo y Diseño Web en Uruguay">', '<meta property="og:title" content="ER|devs · Criação de Sites e Desenvolvimento Web">'),
 ('content="Sitios web modernos, rápidos y visibles en Google. Hablemos de tu proyecto por WhatsApp."', 'content="Sites modernos, rápidos e visíveis no Google. Fale comigo pelo WhatsApp."'),
 ('content="ER|devs — Desarrollo y diseño web en Uruguay"', 'content="ER|devs — Criação de sites e desenvolvimento web"'),
 ('<meta name="twitter:title" content="ER|devs · Desarrollo y Diseño Web en Uruguay">', '<meta name="twitter:title" content="ER|devs · Criação de Sites e Desenvolvimento Web">'),
 ('<meta name="twitter:description" content="Sitios web modernos, rápidos y visibles en Google.">', '<meta name="twitter:description" content="Sites modernos, rápidos e visíveis no Google.">'),
 ('<!-- Tipografías -->', '<!-- Tipografia -->'),
 ('<!-- Precarga de la foto -->', '<!-- Pré-carregamento da foto -->'),
 ('<!-- ============ Datos estructurados (Google) ============ -->', '<!-- ============ Dados estruturados (Google) ============ -->'),
 ('Saltar al contenido', 'Pular para o conteúdo'),
 ('aria-label="ER|devs, ir al inicio"', 'aria-label="ER|devs, ir para o início"'),
 ('aria-label="Abrir menú"', 'aria-label="Abrir menu"'),
 ('<li><a href="#servicios">Servicios</a></li>', '<li><a href="#servicos">Serviços</a></li>'),
 ('<li><a href="#planes">Planes</a></li>', '<li><a href="#planos">Planos</a></li>'),
 ('<li><a href="#portfolio">Portfolio</a></li>', '<li><a href="#portfolio">Portfólio</a></li>'),
 ('<li><a href="#sobre-mi">Sobre mí</a></li>', '<li><a href="#sobre-mim">Sobre mim</a></li>'),
 ('<span class="lang" aria-label="Idioma"><a href="/" hreflang="es" lang="es" aria-current="true">ES</a><a href="/pt/" hreflang="pt" lang="pt">PT</a></span>',
  '<span class="lang" aria-label="Idioma"><a href="/" hreflang="es" lang="es">ES</a><a href="/pt/" hreflang="pt" lang="pt" aria-current="true">PT</a></span>'),
 ('class="btn btn-primary">Hablemos</a>', 'class="btn btn-primary">Vamos conversar</a>'),
 # hero
 ('Agenda abierta para nuevos proyectos', 'Agenda aberta para novos projetos'),
 ('<span class="line">Desarrollo web</span>\n            <span class="line">que se <span class="grad-text">ve</span>, se <span class="grad-text">encuentra</span></span>\n            <span class="line">y <span class="grad-text">vende</span>.</span>',
  '<span class="line">Sites que</span>\n            <span class="line"><span class="grad-text">aparecem</span>, são <span class="grad-text">encontrados</span></span>\n            <span class="line">e <span class="grad-text">vendem</span>.</span>'),
 ('Diseño y desarrollo sitios web, landing pages y tiendas online en Uruguay. Rápidos, adaptados al celular y preparados para aparecer en Google.',
  'Crio sites, landing pages e lojas virtuais para o Uruguai e a fronteira com o Brasil. Rápidos, adaptados ao celular e prontos para aparecer no Google.'),
 ('Escribime por WhatsApp', 'Fale comigo no WhatsApp'),
 ('>Ver portfolio</a>', '>Ver portfólio</a>'),
 ('<span>Adaptado a celulares</span>', '<span>Adaptado ao celular</span>'),
 ('<span>Listo para Google</span>', '<span>Pronto para o Google</span>'),
 ('<span>Atención bilingüe</span>', '<span>Atendimento bilíngue</span>'),
 ('<!-- Escena 3D: se inclina con el mouse y la sombra se desplaza -->', '<!-- Cena 3D: inclina com o mouse e a sombra se desloca -->'),
 ("diseño: <span class=\"s\">'único'</span>", "design: <span class=\"s\">'único'</span>"),
 ("velocidad: <span class=\"s\">'rápida'</span>", "velocidade: <span class=\"s\">'alta'</span>"),
 ('}; <span class="c">// listo 🚀</span>', '}; <span class="c">// pronto 🚀</span>'),
 ('<span class="k">const</span> sitio = {', '<span class="k">const</span> site = {'),
 ('Carga ultrarrápida', 'Carregamento ultrarrápido'),
 ('Visible en Google', 'Visível no Google'),
 ('<!-- ================= CINTA ================= -->', '<!-- ================= FAIXA ================= -->'),
 ('<span>Sitios web</span><span>Landing pages</span><span>Tiendas online</span><span>SEO</span><span>Diseño UI</span><span>Plataformas educativas</span><span>Inteligencia artificial</span><span>Mantenimiento</span>',
  '<span>Sites</span><span>Landing pages</span><span>Lojas virtuais</span><span>SEO</span><span>Design UI</span><span>Plataformas educativas</span><span>Inteligência artificial</span><span>Manutenção</span>'),
 # services
 ('<!-- ================= SERVICIOS ================= -->', '<!-- ================= SERVIÇOS ================= -->'),
 ('<section class="section" id="servicios">', '<section class="section" id="servicos">'),
 ('<p class="eyebrow">Servicios</p>', '<p class="eyebrow">Serviços</p>'),
 ('<h2>Todo lo que tu proyecto necesita para estar <span class="grad-text">en línea</span>.</h2>', '<h2>Tudo o que o seu projeto precisa para estar <span class="grad-text">online</span>.</h2>'),
 ('<p>Desde la primera idea hasta el sitio publicado, con dominio, hosting y posicionamiento en buscadores.</p>', '<p>Da primeira ideia até o site publicado, com domínio, hospedagem e posicionamento nos buscadores.</p>'),
 ('<h3>Diseño web profesional</h3>', '<h3>Design de sites profissional</h3>'),
 ('<p>Sitios institucionales con identidad propia, pensados para transmitir confianza y reflejar tu marca.</p>', '<p>Sites institucionais com identidade própria, pensados para transmitir confiança e refletir a sua marca.</p>'),
 ('<p>Páginas de alto impacto enfocadas en un objetivo: que la visita te escriba, compre o se inscriba.</p>', '<p>Páginas de alto impacto focadas em um objetivo: que o visitante entre em contato, compre ou se inscreva.</p>'),
 ('<h3>Tiendas online</h3>', '<h3>Lojas virtuais</h3>'),
 ('<p>E-commerce con catálogo, carrito y pagos para vender las 24 horas, también en todo Uruguay.</p>', '<p>E-commerce com catálogo, carrinho e pagamentos para vender 24 horas por dia.</p>'),
 ('<h3>SEO y velocidad</h3>', '<h3>SEO e velocidade</h3>'),
 ('<p>Optimización técnica, datos estructurados y Search Console para que te encuentren cuando te buscan.</p>', '<p>Otimização técnica, dados estruturados e Search Console para que encontrem você quando procurarem.</p>'),
 ('<h3>Mantenimiento</h3>', '<h3>Manutenção</h3>'),
 ('<p>Actualizaciones, copias de seguridad, certificados SSL y mejoras continuas para que nada se detenga.</p>', '<p>Atualizações, backups, certificados SSL e melhorias contínuas para que nada pare.</p>'),
 ('<h3>Proyectos educativos</h3>', '<h3>Projetos educativos</h3>'),
 ('<p>Plataformas, recursos interactivos y experiencias digitales para instituciones y docentes.</p>', '<p>Plataformas, recursos interativos e experiências digitais para instituições e professores.</p>'),
 # plans
 ('<!-- ================= PLANES =================\n         Para mostrar un precio: cambiá "A medida" por, por ejemplo,\n         "Desde US$ 250" y el texto del <span> de al lado.            -->',
  '<!-- ================= PLANOS =================\n         Para mostrar um preço: troque "Sob medida" por, por exemplo,\n         "A partir de US$ 250" e o texto do <span> ao lado.             -->'),
 ('<section class="section" id="planes">', '<section class="section" id="planos">'),
 ('<p class="eyebrow">Planes</p>', '<p class="eyebrow">Planos</p>'),
 ('<h2>Elegí el punto de <span class="grad-text">partida</span>.</h2>', '<h2>Escolha o ponto de <span class="grad-text">partida</span>.</h2>'),
 ('<p>Tres formatos pensados para las necesidades más comunes. Todos se ajustan a tu proyecto y el presupuesto es sin costo.</p>', '<p>Três formatos pensados para as necessidades mais comuns. Todos se ajustam ao seu projeto e o orçamento é gratuito.</p>'),
 ('Para lanzar', 'Para lançar'),
 ('<p class="plan-desc">Una página enfocada en un objetivo: un producto, un servicio o un evento.</p>', '<p class="plan-desc">Uma página focada em um objetivo: um produto, um serviço ou um evento.</p>'),
 ('<li>Diseño a medida en una sola página</li>', '<li>Design sob medida em uma única página</li>'),
 ('<li>Botón de WhatsApp y formulario de contacto</li>', '<li>Botão de WhatsApp e formulário de contato</li>'),
 ('<li>Adaptada a celulares</li>', '<li>Adaptada ao celular</li>'),
 ('<li>SEO básico y alta en Google</li>', '<li>SEO básico e cadastro no Google</li>'),
 ('<li>Entrega estimada: 1 a 2 semanas</li>', '<li>Prazo estimado: 1 a 2 semanas</li>'),
 ('Recomendado</span>', 'Recomendado</span>'),
 ('Para crecer', 'Para crescer'),
 ('<h3>Sitio profesional</h3>', '<h3>Site profissional</h3>'),
 ('<p class="plan-desc">Para comercios, profesionales e instituciones que necesitan una presencia completa.</p>', '<p class="plan-desc">Para comércios, profissionais e instituições que precisam de uma presença completa.</p>'),
 ('<li>Hasta 5 secciones o páginas</li>', '<li>Até 5 seções ou páginas</li>'),
 ('<li>Identidad visual y textos orientados a convertir</li>', '<li>Identidade visual e textos pensados para converter</li>'),
 ('<li>Galería, mapa, redes sociales y WhatsApp</li>', '<li>Galeria, mapa, redes sociais e WhatsApp</li>'),
 ('<li>SEO técnico, Search Console y Perfil de Empresa en Google</li>', '<li>SEO técnico, Search Console e Perfil da Empresa no Google</li>'),
 ('<li>Capacitación para actualizar contenidos</li>', '<li>Capacitação para atualizar o conteúdo</li>'),
 ('<li>Entrega estimada: 3 a 4 semanas</li>', '<li>Prazo estimado: 3 a 4 semanas</li>'),
 ('Para vender</p>', 'Para vender</p>'),
 ('<h3>Tienda online</h3>', '<h3>Loja virtual</h3>'),
 ('<p class="plan-desc">Tu catálogo abierto las 24 horas, con pedidos y pagos en línea.</p>', '<p class="plan-desc">Seu catálogo aberto 24 horas, com pedidos e pagamentos online.</p>'),
 ('<li>Catálogo con categorías y buscador</li>', '<li>Catálogo com categorias e busca</li>'),
 ('<li>Carrito y pagos en línea</li>', '<li>Carrinho e pagamentos online</li>'),
 ('<li>Pedidos también por WhatsApp</li>', '<li>Pedidos também pelo WhatsApp</li>'),
 ('<li>Panel para gestionar productos y stock</li>', '<li>Painel para gerenciar produtos e estoque</li>'),
 ('<li>Entrega estimada: 4 a 6 semanas</li>', '<li>Prazo estimado: 4 a 6 semanas</li>'),
 ('<strong>¿Ya tenés sitio?</strong> También hago mantenimiento mensual, rediseños y mejoras de velocidad y SEO.', '<strong>Já tem site?</strong> Também faço manutenção mensal, redesign e melhorias de velocidade e SEO.'),
 ('rel="noopener">Consultar →</a>', 'rel="noopener">Consultar →</a>'),
 # portfolio
 ('<p class="eyebrow">Portfolio</p>', '<p class="eyebrow">Portfólio</p>'),
 ('<h2>Trabajos con <span class="grad-text">identidad</span>.</h2>', '<h2>Trabalhos com <span class="grad-text">identidade</span>.</h2>'),
 ('aria-label="Filtrar trabajos"', 'aria-label="Filtrar trabalhos"'),
 ('aria-pressed="true">Todos</button>', 'aria-pressed="true">Todos</button>'),
 ('data-filter="web" aria-pressed="false">Sitios web</button>', 'data-filter="web" aria-pressed="false">Sites</button>'),
 ('data-filter="tienda" aria-pressed="false">Tiendas</button>', 'data-filter="tienda" aria-pressed="false">Lojas</button>'),
 ('data-filter="educacion" aria-pressed="false">Educación</button>', 'data-filter="educacion" aria-pressed="false">Educação</button>'),
 ('<span class="tag teal">Educación</span>', '<span class="tag teal">Educação</span>'),
 # proceso
 ('<!-- ================= PROCESO ================= -->', '<!-- ================= PROCESSO ================= -->'),
 ('<p class="eyebrow">Cómo trabajo</p>', '<p class="eyebrow">Como eu trabalho</p>'),
 ('<h2>Un proceso claro, <span class="grad-text">sin vueltas</span>.</h2>', '<h2>Um processo claro, <span class="grad-text">sem enrolação</span>.</h2>'),
 ('<p>Sabés en todo momento en qué etapa está tu proyecto y qué viene después.</p>', '<p>Você sabe o tempo todo em que etapa está o seu projeto e o que vem depois.</p>'),
 ('<h3>Charla inicial</h3><p>Conversamos por WhatsApp o videollamada sobre tu idea, tu público y tus objetivos.</p>', '<h3>Conversa inicial</h3><p>Conversamos pelo WhatsApp ou por videochamada sobre a sua ideia, o seu público e os seus objetivos.</p>'),
 ('<h3>Propuesta</h3><p>Te envío alcance, plazos y presupuesto cerrado. Sin letra chica.</p>', '<h3>Proposta</h3><p>Envio escopo, prazos e orçamento fechado. Sem letras miúdas.</p>'),
 ('<h3>Diseño y desarrollo</h3><p>Construyo el sitio y lo revisamos juntos hasta que quede como lo imaginaste.</p>', '<h3>Design e desenvolvimento</h3><p>Construo o site e revisamos juntos até ficar como você imaginou.</p>'),
 ('<h3>Lanzamiento</h3><p>Publicación, alta en Google y acompañamiento posterior para que crezca.</p>', '<h3>Lançamento</h3><p>Publicação, cadastro no Google e acompanhamento depois para o site crescer.</p>'),
 # sobre mí
 ('<!-- ================= SOBRE MÍ ================= -->', '<!-- ================= SOBRE MIM ================= -->'),
 ('<section class="section" id="sobre-mi">', '<section class="section" id="sobre-mim">'),
 ('alt="Enzo Román Celada, desarrollador web de ER|devs"', 'alt="Enzo Román Celada, desenvolvedor web da ER|devs"'),
 ('<span aria-hidden="true">📍</span> Artigas, Uruguay</div>', '<span aria-hidden="true">📍</span> Artigas, Uruguai</div>'),
 ('<p class="eyebrow">Sobre mí</p>', '<p class="eyebrow">Sobre mim</p>'),
 ('<h2>Hola, soy <span class="grad-text">Enzo Román</span>.</h2>', '<h2>Olá, eu sou o <span class="grad-text">Enzo Román</span>.</h2>'),
 ('<p>Soy desarrollador web y docente de <strong>Historia y Ciencias de la Computación</strong>. Desde Artigas, en plena frontera con Brasil, trabajo con clientes de todo Uruguay.</p>',
  '<p>Sou desenvolvedor web e professor de <strong>História e Ciência da Computação</strong>. De Artigas, bem na fronteira com Quaraí, atendo clientes de todo o Uruguai e do sul do Brasil.</p>'),
 ('<p>Con <strong>ER|devs</strong> combino lo que aprendí en el aula —explicar con claridad, escuchar y construir con otros— con el desarrollo de soluciones web modernas para emprendedores, comercios, organizaciones e instituciones.</p>',
  '<p>Na <strong>ER|devs</strong> eu uno o que aprendi em sala de aula (explicar com clareza, ouvir e construir junto) com o desenvolvimento de soluções web modernas para empreendedores, comércios, organizações e instituições.</p>'),
 ('<p>Creo que la tecnología tiene que estar al servicio de las personas: por eso cada sitio que hago busca ser simple de usar, accesible y útil de verdad.</p>',
  '<p>Acredito que a tecnologia tem que estar a serviço das pessoas: por isso cada site que faço busca ser simples de usar, acessível e útil de verdade.</p>'),
 ('aria-label="Herramientas y áreas"', 'aria-label="Ferramentas e áreas"'),
 ('<li>Diseño UI</li>', '<li>Design UI</li>'),
 ('<li>Inteligencia artificial</li><li>Tecnología educativa</li>', '<li>Inteligência artificial</li><li>Tecnologia educacional</li>'),
 # faq
 ('<p class="eyebrow">Preguntas frecuentes</p>', '<p class="eyebrow">Perguntas frequentes</p>'),
 ('<h2>Lo que más me <span class="grad-text">preguntan</span>.</h2>', '<h2>O que mais me <span class="grad-text">perguntam</span>.</h2>'),
 ('<summary>¿Cuánto tarda en estar lista una página web?</summary><p>Una landing page suele estar lista en 1 a 2 semanas. Un sitio institucional completo o una tienda online lleva entre 3 y 6 semanas, según el contenido y las funciones.</p>',
  '<summary>Quanto tempo leva para um site ficar pronto?</summary><p>Uma landing page costuma ficar pronta em 1 a 2 semanas. Um site institucional completo ou uma loja virtual leva de 3 a 6 semanas, conforme o conteúdo e as funcionalidades.</p>'),
 ('<summary>¿Cuánto cuesta una página web?</summary><p>Depende del tipo de sitio, la cantidad de secciones y las funciones que necesites. Cada presupuesto es a medida y sin costo: contame tu proyecto por WhatsApp y te respondo con una propuesta. En el blog explico <a href="/blog/cuanto-cuesta-una-pagina-web-en-uruguay/">qué influye en el precio de una página web en Uruguay</a>.</p>',
  '<summary>Quanto custa um site?</summary><p>Depende do tipo de site, da quantidade de seções e das funcionalidades de que você precisa. Cada orçamento é sob medida e gratuito: me conte seu projeto pelo WhatsApp e eu respondo com uma proposta. No blog explico <a href="/blog/cuanto-cuesta-una-pagina-web-en-uruguay/">o que influencia o preço de um site no Uruguai</a> (em espanhol).</p>'),
 ('<summary>¿El sitio va a aparecer en Google?</summary><p>Sí. Cada sitio se entrega con SEO técnico: títulos y descripciones, datos estructurados, sitemap, velocidad optimizada y alta en Google Search Console.</p>',
  '<summary>O site vai aparecer no Google?</summary><p>Sim. Todo site é entregue com SEO técnico: títulos e descrições, dados estruturados, sitemap, velocidade otimizada e cadastro no Google Search Console.</p>'),
 ('<summary>¿Trabajás con clientes de todo Uruguay?</summary><p>Sí. Trabajo a distancia con clientes de todo Uruguay y también de la frontera con Brasil, en español y portugués.</p>',
  '<summary>Você atende clientes do Brasil?</summary><p>Sim. Atendo à distância clientes de todo o Uruguai e da fronteira com o Brasil, em português e espanhol.</p>'),
 ('<summary>¿Puedo actualizar el contenido después?</summary><p>Sí. Podés contratar un plan de mantenimiento o recibir una capacitación para hacer cambios por tu cuenta.</p>',
  '<summary>Posso atualizar o conteúdo depois?</summary><p>Sim. Você pode contratar um plano de manutenção ou receber uma capacitação para fazer alterações por conta própria.</p>'),
 # contacto
 ('<!-- ================= CONTACTO ================= -->', '<!-- ================= CONTATO ================= -->'),
 ('<section class="section" id="contacto">', '<section class="section" id="contato">'),
 ('<span><small>Respuesta rápida</small><strong>Hablemos por WhatsApp</strong></span>', '<span><small>Resposta rápida</small><strong>Fale comigo no WhatsApp</strong></span>'),
 ('<p class="eyebrow">Contacto</p>', '<p class="eyebrow">Contato</p>'),
 ('<h2>Contame tu idea y la <span class="grad-text">hacemos realidad</span>.</h2>', '<h2>Me conte sua ideia e vamos <span class="grad-text">tirá-la do papel</span>.</h2>'),
 ('<p>Respondo personalmente. El camino más rápido es WhatsApp.</p>', '<p>Eu mesmo respondo. O caminho mais rápido é o WhatsApp.</p>'),
 ('<span><small>Correo</small><strong>Escribime un correo</strong></span>', '<span><small>E-mail</small><strong>Me envie um e-mail</strong></span>'),
 ('<strong>Seguime en Instagram</strong>', '<strong>Me siga no Instagram</strong>'),
 ('<h3>Pedí tu presupuesto</h3>', '<h3>Peça seu orçamento</h3>'),
 ('<p>Completá los datos y elegí cómo enviarlos: se abre WhatsApp o tu correo con el mensaje listo.</p>', '<p>Preencha os dados e escolha como enviar: o WhatsApp ou o seu e-mail abre com a mensagem pronta.</p>'),
 ('<label for="f-name">Nombre</label>', '<label for="f-name">Nome</label>'),
 ('placeholder="Tu nombre"', 'placeholder="Seu nome"'),
 ('<label for="f-type">¿Qué necesitás?</label>', '<label for="f-type">Do que você precisa?</label>'),
 ('<option>Sitio web institucional</option>', '<option>Site institucional</option>'),
 ('<option>Tienda online</option>', '<option>Loja virtual</option>'),
 ('<option>SEO / mejorar mi sitio actual</option>', '<option>SEO / melhorar meu site atual</option>'),
 ('<option>Proyecto educativo</option>', '<option>Projeto educativo</option>'),
 ('<option>Otro</option>', '<option>Outro</option>'),
 ('<label for="f-msg">Contame un poco más</label>', '<label for="f-msg">Conte um pouco mais</label>'),
 ('placeholder="Rubro, plazos, ideas, sitios que te gusten…"', 'placeholder="Ramo, prazos, ideias, sites de que você gosta…"'),
 ('Enviar por WhatsApp\n', 'Enviar pelo WhatsApp\n'),
 ('data-via="mail">Enviar por correo</button>', 'data-via="mail">Enviar por e-mail</button>'),
 ('<h2>¿Tenés una idea? En una charla de 15 minutos te digo cómo llevarla a la web.</h2>', '<h2>Tem uma ideia? Em uma conversa de 15 minutos eu te digo como levá-la para a web.</h2>'),
 ('rel="noopener">Agendar charla</a>', 'rel="noopener">Marcar conversa</a>'),
 # footer
 ('<p>Desarrollo y diseño web en Uruguay. Sitios rápidos, con identidad y listos para Google.</p>', '<p>Criação de sites no Uruguai e na fronteira com o Brasil. Sites rápidos, com identidade e prontos para o Google.</p>'),
 ('aria-label="Pie de página"', 'aria-label="Rodapé"'),
 ('<a href="#servicios">Servicios</a><a href="#planes">Planes</a><a href="#portfolio">Portfolio</a><a href="#proceso">Proceso</a><a href="#faq">Preguntas</a><a href="#contacto">Contacto</a><a href="/blog/">Blog</a><a href="/diseno-web-artigas/">Diseño web en Artigas</a><a href="/pt/" hreflang="pt" lang="pt">Português</a>',
  '<a href="#servicos">Serviços</a><a href="#planos">Planos</a><a href="#portfolio">Portfólio</a><a href="#proceso">Processo</a><a href="#faq">Perguntas</a><a href="#contato">Contato</a><a href="/pt/criacao-de-sites-quarai/">Criação de sites em Quaraí</a><a href="/" hreflang="es" lang="es">Español</a>'),
 ('aria-label="Correo electrónico"', 'aria-label="E-mail"'),
 ('<span>Hecho a mano en Artigas, Uruguay 🇺🇾</span>', '<span>Feito à mão em Artigas, Uruguai 🇺🇾</span>'),
 ('aria-label="Escribir por WhatsApp"', 'aria-label="Falar pelo WhatsApp"'),
 # franja de proyectos y blog
 ('<!-- ================= PROYECTOS ================= -->', '<!-- ================= PROJETOS ================= -->'),
 ('aria-label="Proyectos en los que trabajé"', 'aria-label="Projetos em que trabalhei"'),
 ('<p>Proyectos en los que trabajé</p>', '<p>Projetos em que trabalhei</p>'),
 ('        <li><a href="/blog/">Blog</a></li>\n', ''),
 # portfolio (trabajos reales)
 ('<!-- ================= PORTFOLIO =================\n         Para sumar un trabajo: copiá un <article class="work ..."> y cambiá\n         data-cat (web | medios | tienda | educacion), la imagen de\n         portada (800×500, en img/portfolio/), las etiquetas, el título, el texto y el enlace.          -->',
  '<!-- ================= PORTFÓLIO ================= -->'),
 ('<p>Cada proyecto parte de una pregunta: ¿qué tiene que sentir y hacer quien lo visita? Estos son algunos de los sitios que diseñé y desarrollé.</p>',
  '<p>Cada projeto parte de uma pergunta: o que quem visita precisa sentir e fazer? Estes são alguns dos sites que eu criei e desenvolvi.</p>'),
 ('data-filter="medios" aria-pressed="false">Medios</button>', 'data-filter="medios" aria-pressed="false">Mídia</button>'),
 ('alt="Página de inicio de Ousia, portfolio de Alexander Silveira"', 'alt="Página inicial da Ousia, portfólio de Alexander Silveira"'),
 ('<span class="tag teal">Diseño gráfico</span>', '<span class="tag teal">Design gráfico</span>'),
 ('<p>Portfolio del diseñador gráfico Alexander Silveira: identidad violeta y verde, piezas en 3D, proyectos y un caso de estudio de la marca.</p>',
  '<p>Portfólio do designer gráfico Alexander Silveira: identidade roxa e verde, peças em 3D, projetos e um estudo de caso da marca.</p>'),
 ('alt="Página de inicio de EduConecta"', 'alt="Página inicial da EduConecta"'),
 ('<span class="tag teal">Marketing educativo</span>', '<span class="tag teal">Marketing educacional</span>'),
 ('<p>Sitio institucional para una agencia de comunicación y marketing especializada en educación, con identidad verde y llamados a la acción claros.</p>',
  '<p>Site institucional para uma agência de comunicação e marketing especializada em educação, com identidade verde e chamadas para ação claras.</p>'),
 ('alt="Crónica en El Cronista Digital con ficha histórica del jugador"', 'alt="Crônica no El Cronista Digital com ficha histórica do jogador"'),
 ('<span class="tag">Medio digital</span><span class="tag teal">Periodismo</span>', '<span class="tag">Veículo digital</span><span class="tag teal">Jornalismo</span>'),
 ('<p>Edición especial de crónica deportiva con narración por voz, ficha histórica interactiva y botones para compartir.</p>',
  '<p>Edição especial de crônica esportiva com narração por voz, ficha histórica interativa e botões de compartilhamento.</p>'),
 ('alt="Portada de Diario de comunicadores"', 'alt="Capa do Diario de comunicadores"'),
 ('<span class="tag">Portafolio colectivo</span>', '<span class="tag">Portfólio coletivo</span>'),
 ('<p>Portafolio colectivo de estudiantes del CTT en Comunicación Social del Centro Pedro Figari de Artigas: radio, audiovisual, crónicas y fotografía.</p>',
  '<p>Portfólio coletivo de estudantes do curso técnico em Comunicação Social do Centro Pedro Figari, em Artigas: rádio, audiovisual, crônicas e fotografia.</p>'),
 ('alt="Sitio de Ciencias de la Computación del Liceo Tacuabé"', 'alt="Site de Ciência da Computação do Liceo Tacuabé"'),
 ('<span class="tag">Proyectos de aula</span>', '<span class="tag">Projetos de aula</span>'),
 ('<h3>Ciencias de la Computación · Liceo Tacuabé</h3>', '<h3>Ciência da Computação · Liceo Tacuabé</h3>'),
 ('<p>Sitio de proyectos 2025 de 7.º, 8.º y 9.º: podcast sobre inteligencia artificial, galería de proceso y resultados.</p>',
  '<p>Site dos projetos de 2025 do 7.º, 8.º e 9.º ano: podcast sobre inteligência artificial, galeria do processo e resultados.</p>'),
 ('alt="Tienda online de Artdukiria Creaciones"', 'alt="Loja virtual da Artdukiria Creaciones"'),
 ('<span class="tag">Tienda online</span><span class="tag teal">Emprendimiento</span>', '<span class="tag">Loja virtual</span><span class="tag teal">Empreendimento</span>'),
 ('<p>Tienda de piezas artesanales en trapillo hechas en Artigas, con catálogo, pedidos personalizados y carrito.</p>',
  '<p>Loja de peças artesanais em fio de malha feitas em Artigas, com catálogo, pedidos personalizados e carrinho.</p>'),
 ('alt="Sección de noticias de Sitios de Memoria de Artigas"', 'alt="Seção de notícias dos Sitios de Memoria de Artigas"'),
 ('alt="Mapa interactivo del Circuito de Memoria de la ciudad de Artigas"', 'alt="Mapa interativo do Circuito de Memória da cidade de Artigas"'),
 ('<h3>Mapa interactivo</h3>', '<h3>Mapa interativo</h3>'),
 ('<p>Mapa interactivo con diez señales: dónde se detuvo y se torturó, y dónde se resistió y se recuerda. Con filtros, recorrido en orden y ubicación del visitante.</p>',
  '<p>Mapa interativo com dez marcos: onde se prendeu e se torturou, e onde se resistiu e se lembra. Com filtros, percurso em ordem e localização do visitante.</p>'),
 ('<span class="tag">Sitio web</span><span class="tag teal">Memoria y DD. HH.</span>', '<span class="tag">Site</span><span class="tag teal">Memória e direitos humanos</span>'),
 ('<span class="tag">Sitio web</span><span class="tag teal">Marketing', '<span class="tag">Site</span><span class="tag teal">Marketing'),
 ('<p>Portal del Grupo Pro Sitios de Memoria: los sitios, el recorrido, noticias, artículos y multimedia.</p>',
  '<p>Portal do Grupo Pro Sitios de Memoria: os locais, o percurso, notícias, artigos e multimídia.</p>'),
]
missing = []
for a, b in T:
    n = s.count(a)
    if n == 0: missing.append(a[:90]); continue
    s = s.replace(a, b)

# Remaining anchors / repeated strings
s = s.replace('href="#contacto"', 'href="#contato"').replace('href="#servicios"', 'href="#servicos"')
s = s.replace('<strong>A medida</strong><span>presupuesto sin costo</span>', '<strong>Sob medida</strong><span>orçamento gratuito</span>')
s = s.replace('>Consultar este plan</a>', '>Consultar este plano</a>')
s = s.replace('<span class="tag soon">Próximamente</span>', '<span class="tag soon">Em breve</span>')
if missing: raise SystemExit('NO ENCONTRADOS:\n' + '\n'.join(missing))
open(dst, 'w', encoding='utf-8').write(s)
print('ok')
