(() => {
  const WA = '59891619677';
  const MAIL = 'enzoromanal@gmail.com';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const PT = document.documentElement.lang.startsWith('pt');
  const T = PT ? {
    missing: 'Preencha seu nome e conte um pouco sobre o projeto.',
    msg: (n, t, m) => `Olá Enzo, sou ${n}.\nPreciso de: ${t}.\n\n${m}`,
    subject: 'Orçamento web: '
  } : {
    missing: 'Completá tu nombre y contame un poco sobre el proyecto.',
    msg: (n, t, m) => `Hola Enzo, soy ${n}.\nNecesito: ${t}.\n\n${m}`,
    subject: 'Consulta web: '
  };

  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  /* Header al hacer scroll */
  const header = document.getElementById('header');
  const onScroll = () => header.classList.toggle('scrolled', scrollY > 20);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* Menú móvil */
  const menuBtn = document.getElementById('menuBtn');
  const navLinks = document.getElementById('navLinks');
  const setMenu = open => {
    navLinks.classList.toggle('open', open);
    header.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', open);
    menuBtn.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
  };
  menuBtn.addEventListener('click', () => setMenu(!navLinks.classList.contains('open')));
  navLinks.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* Aparición al hacer scroll */
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
  }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  /* Inclinación 3D con sombra dinámica */
  if (!reduce && finePointer) {
    const MAX = 9;
    document.querySelectorAll('.tilt').forEach(el => {
      let raf;
      el.addEventListener('pointermove', e => {
        cancelAnimationFrame(raf);
        raf = requestAnimationFrame(() => {
          const r = el.getBoundingClientRect();
          const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
          el.classList.add('is-active');
          el.style.setProperty('--ry', ((px - .5) * MAX * 2).toFixed(2) + 'deg');
          el.style.setProperty('--rx', ((.5 - py) * MAX * 2).toFixed(2) + 'deg');
          el.style.setProperty('--mx', (px * 100).toFixed(1) + '%');
          el.style.setProperty('--my', (py * 100).toFixed(1) + '%');
          // la sombra se desplaza al lado opuesto de la luz
          el.style.setProperty('--sx', ((.5 - px) * 40).toFixed(1) + 'px');
          el.style.setProperty('--sy', (18 + (.5 - py) * 30).toFixed(1) + 'px');
        });
      });
      el.addEventListener('pointerleave', () => {
        cancelAnimationFrame(raf);
        el.classList.remove('is-active');
        ['--rx','--ry','--sx','--sy','--mx','--my'].forEach(p => el.style.removeProperty(p));
      });
    });
  }

  /* Escena 3D del hero: sigue al cursor; en táctiles, vaivén suave */
  const stage = document.getElementById('stage');
  if (stage && !reduce) {
    const apply = (x, y) => { // x,y entre -1 y 1
      stage.style.setProperty('--ry', (-14 + x * 16).toFixed(2) + 'deg');
      stage.style.setProperty('--rx', (8 - y * 12).toFixed(2) + 'deg');
      stage.style.setProperty('--sx', (-x * 40).toFixed(1) + 'px');
      stage.style.setProperty('--sy', (30 - y * 20).toFixed(1) + 'px');
    };
    if (finePointer) {
      let raf;
      addEventListener('pointermove', e => {
        cancelAnimationFrame(raf);
        raf = requestAnimationFrame(() => apply(e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1));
      }, { passive: true });
    } else {
      let t = 0;
      const loop = () => { t += .012; apply(Math.sin(t) * .7, Math.cos(t * .8) * .5); requestAnimationFrame(loop); };
      requestAnimationFrame(loop);
    }
  }

  /* Sobre mí: las fotos se alternan con un fundido, a intervalos al azar */
  const fotos = document.querySelectorAll('.portrait .ph');
  if (fotos.length > 1) {
    let actual = Math.floor(Math.random() * fotos.length);
    const mostrar = i => fotos.forEach((f, j) => f.classList.toggle('is-on', j === i));
    mostrar(actual);
    const siguiente = () => {
      setTimeout(() => {
        if (!document.hidden) {
          let n;
          do { n = Math.floor(Math.random() * fotos.length); } while (n === actual);
          actual = n;
          mostrar(actual);
        }
        siguiente();
      }, 4500 + Math.random() * 5000);
    };
    siguiente();
  }

  /* Celular: servicios y planes contraídos, se abren al tocar.
     En pantallas grandes los botones están ocultos y todo se ve abierto. */
  const L = PT
    ? { more: 'Ver mais', less: 'Ver menos', plan: 'Ver o que inclui', planLess: 'Ocultar detalhes' }
    : { more: 'Ver más', less: 'Ver menos', plan: 'Ver qué incluye', planLess: 'Ocultar detalles' };
  let accId = 0;
  const makeAcc = (card, content, labels, cls) => {
    if (!content) return;
    const body = document.createElement('div');
    body.className = 'acc-body';
    body.id = 'acc-' + (++accId);
    const inner = document.createElement('div');
    inner.className = 'acc-inner';
    content.parentNode.insertBefore(body, content);
    inner.appendChild(content);
    body.appendChild(inner);
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'acc-toggle ' + cls;
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-controls', body.id);
    btn.innerHTML = `<span>${labels[0]}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>`;
    btn.addEventListener('click', () => {
      const open = !card.classList.contains('acc-open');
      card.classList.toggle('acc-open', open);
      btn.setAttribute('aria-expanded', open);
      btn.querySelector('span').textContent = open ? labels[1] : labels[0];
    });
    body.parentNode.insertBefore(btn, body);
    card.classList.add('acc');
  };
  document.querySelectorAll('.services .card').forEach(c => makeAcc(c, c.querySelector('p'), [L.more, L.less], 'acc-service'));
  document.querySelectorAll('.plan').forEach(c => makeAcc(c, c.querySelector('ul'), [L.plan, L.planLess], 'acc-plan'));

  /* Filtros del portfolio */
  const filters = document.querySelectorAll('.filter');
  filters.forEach(btn => btn.addEventListener('click', () => {
    filters.forEach(b => { b.classList.toggle('active', b === btn); b.setAttribute('aria-pressed', b === btn); });
    const f = btn.dataset.filter;
    document.querySelectorAll('.work').forEach(w => w.classList.toggle('hide', f !== 'all' && w.dataset.cat !== f));
    document.dispatchEvent(new CustomEvent('works:filtered'));
  }));

  /* Portfolio deslizable: flechas, barra de progreso y avance automático
     que se pausa cuando la persona interactúa o la sección no está a la vista */
  const track = document.querySelector('.works');
  if (track) {
    const S = PT ? { prev: 'Trabalho anterior', next: 'Próximo trabalho' } : { prev: 'Trabajo anterior', next: 'Trabajo siguiente' };
    const slider = document.createElement('div');
    slider.className = 'works-slider';
    track.parentNode.insertBefore(slider, track);
    slider.appendChild(track);
    track.setAttribute('tabindex', '0');
    track.querySelectorAll('.work').forEach(w => w.classList.add('in'));
    const arrow = (cls, label, d) => `<button type="button" class="slide-btn ${cls}" aria-label="${label}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg></button>`;
    const ui = document.createElement('div');
    ui.className = 'slider-ui';
    ui.innerHTML = arrow('prev', S.prev, 'm15 6-6 6 6 6') + '<div class="slider-bar" aria-hidden="true"><span></span></div>' + arrow('next', S.next, 'm9 6 6 6-6 6');
    slider.appendChild(ui);
    const bar = ui.querySelector('.slider-bar span');
    const behavior = reduce ? 'auto' : 'smooth';
    const step = () => {
      const card = [...track.children].find(c => !c.classList.contains('hide'));
      return card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 0) : track.clientWidth;
    };
    const max = () => track.scrollWidth - track.clientWidth;
    const atEnd = () => track.scrollLeft >= max() - 4;
    const go = dir => {
      if (dir > 0 && atEnd()) track.scrollTo({ left: 0, behavior });
      else if (dir < 0 && track.scrollLeft <= 4) track.scrollTo({ left: max(), behavior });
      else track.scrollBy({ left: dir * step(), behavior });
    };
    const update = () => {
      const m = max();
      const vis = m > 0 ? track.clientWidth / track.scrollWidth : 1;
      bar.style.width = (vis * 100) + '%';
      bar.style.transform = `translateX(${m > 0 ? (track.scrollLeft / m) * (1 / vis - 1) * 100 : 0}%)`;
      ui.classList.toggle('is-static', m <= 4);
    };
    track.addEventListener('scroll', update, { passive: true });
    addEventListener('resize', update);
    document.addEventListener('works:filtered', () => { track.scrollTo({ left: 0 }); update(); });
    update();

    let paused = false, visible = false, resumeAt = 0;
    const hold = () => { resumeAt = Date.now() + 9000; };
    ui.querySelector('.prev').addEventListener('click', () => { hold(); go(-1); });
    ui.querySelector('.next').addEventListener('click', () => { hold(); go(1); });
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); hold(); go(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); hold(); go(-1); }
    });
    ['pointerenter', 'focusin'].forEach(ev => slider.addEventListener(ev, () => { paused = true; }));
    ['pointerleave', 'focusout'].forEach(ev => slider.addEventListener(ev, () => { paused = false; }));
    ['touchstart', 'wheel'].forEach(ev => track.addEventListener(ev, hold, { passive: true }));
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: .35 }).observe(slider);
    if (!reduce) setInterval(() => {
      if (visible && !paused && !document.hidden && Date.now() > resumeAt && max() > 4) go(1);
    }, 4500);
  }

  /* Formulario: arma el mensaje y abre WhatsApp o el correo */
  const form = document.getElementById('contactForm');
  const note = document.getElementById('formNote');
  if (form) form.addEventListener('submit', e => {
    e.preventDefault();
    const via = e.submitter?.dataset.via || 'wa';
    const name = form.nombre.value.trim(), type = form.tipo.value, msg = form.mensaje.value.trim();
    if (!name || !msg) {
      note.textContent = T.missing;
      (name ? form.mensaje : form.nombre).focus();
      return;
    }
    const text = T.msg(name, type, msg);
    note.textContent = '';
    if (via === 'wa') {
      window.open(`https://wa.me/${WA}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
    } else {
      location.href = `mailto:${MAIL}?subject=${encodeURIComponent(T.subject + type)}&body=${encodeURIComponent(text)}`;
    }
  });
})();
