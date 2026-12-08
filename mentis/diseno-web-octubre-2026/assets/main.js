// Mentis Psicología — interacciones del borrador
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const root = document.documentElement;

  // Cabecera: se oculta al bajar, reaparece al subir
  const header = document.querySelector('.site-header');
  let lastY = scrollY;
  addEventListener('scroll', () => {
    const y = scrollY;
    header.classList.toggle('solid', y > 30);
    header.classList.toggle('hide', y > 300 && y > lastY && !root.classList.contains('menu-open'));
    lastY = y;
  }, { passive: true });

  // Menú móvil
  const burger = document.querySelector('.burger');
  burger?.addEventListener('click', () => {
    const open = root.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });

  // Títulos palabra por palabra (respeta <em> y el trazo a mano)
  document.querySelectorAll('.split').forEach(el => {
    let i = 0;
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.append(' '); return; }
            const w = document.createElement('span'); w.className = 'w';
            const s = document.createElement('span'); s.textContent = part; s.style.setProperty('--i', i++);
            w.append(s); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== 'svg') {
          if (n.classList.contains('ring') || n.classList.contains('underline-hand')) {
            // la palabra con trazo se anima entera
            const w = document.createElement('span'); w.className = 'w'; w.style.overflow = 'visible';
            const s = document.createElement('span'); s.style.setProperty('--i', i++);
            n.replaceWith(w); s.append(n); w.append(s);
          } else walk(n);
        }
      });
    };
    walk(el);
  });

  // Aparición al hacer scroll
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in');
    e.target.querySelectorAll('.ring,.underline-hand').forEach(r => r.classList.add('drawn'));
    if (e.target.matches('.ring,.underline-hand')) e.target.classList.add('drawn');
    io.unobserve(e.target);
  }), { threshold: .15, rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.split,.fade,.reveal-img,.ring,.underline-hand').forEach(el => io.observe(el));
  // las líneas decorativas se dibujan al entrar en pantalla
  const dio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('drawn'); dio.unobserve(e.target); } }), { threshold: .2 });
  document.querySelectorAll('.deco').forEach(el => dio.observe(el));

  // Escalonado automático dentro de grupos
  document.querySelectorAll('[data-stagger]').forEach(g => {
    [...g.children].forEach((c, k) => { c.classList.add('fade'); c.style.setProperty('--d', (k * 0.14) + 's'); io.observe(c); });
  });

  // Contadores
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target, to = +el.dataset.count, t0 = performance.now(), dur = 2600;
    const tick = t => { const p = Math.min(1, (t - t0) / dur); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); };
    reduce ? el.textContent = to : requestAnimationFrame(tick);
    cio.unobserve(el);
  }), { threshold: .6 });
  document.querySelectorAll('[data-count]').forEach(el => cio.observe(el));

  // Parallax suave
  const px = [...document.querySelectorAll('[data-parallax]')];
  if (px.length && !reduce) {
    const run = () => {
      px.forEach(el => {
        const r = el.parentElement.getBoundingClientRect();
        const k = (parseFloat(el.dataset.parallax) || .08) * .5;
        el.style.transform = `translate3d(0,${(r.top + r.height / 2 - innerHeight / 2) * -k}px,0)`;
      });
      requestAnimationFrame(run);
    };
    requestAnimationFrame(run);
  }

  // Testimonios
  document.querySelectorAll('[data-quotes]').forEach(box => {
    const slides = [...box.querySelectorAll('.q-slide')], count = box.querySelector('.count');
    let cur = 0, timer;
    const show = i => {
      slides[cur].classList.remove('on'); cur = (i + slides.length) % slides.length; slides[cur].classList.add('on');
      if (count) count.textContent = `${cur + 1} / ${slides.length}`;
    };
    const restart = () => { clearInterval(timer); timer = setInterval(() => show(cur + 1), 11000); };
    box.querySelector('.prev')?.addEventListener('click', () => { show(cur - 1); restart(); });
    box.querySelector('.next')?.addEventListener('click', () => { show(cur + 1); restart(); });
    show(0); restart();
  });


  // Almacenamiento local seguro (modo privado puede fallar)
  const store = {
    get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} },
    sget: k => { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    sset: (k, v) => { try { sessionStorage.setItem(k, v); } catch (e) {} },
  };

  // Aviso de cookies (LOPDP)
  const ck = document.querySelector('.cookies');
  const showCookies = () => { ck.hidden = false; };
  if (ck && !store.get('mentis-cookies')) showCookies();
  ck?.querySelectorAll('[data-cookies]').forEach(b => b.addEventListener('click', () => { store.set('mentis-cookies', b.dataset.cookies); ck.hidden = true; }));
  document.querySelectorAll('[data-cookies-open]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); showCookies(); }));

  // Aviso "Empieza hoy" al bajar el 45 % de la página (una vez por visita)
  const nudge = document.querySelector('.nudge');
  if (nudge && !document.querySelector('[data-wizard]') && !store.sget('mentis-nudge')) {
    const onScroll = () => {
      const p = scrollY / (document.documentElement.scrollHeight - innerHeight);
      if (p > .45 && ck.hidden) {
        nudge.hidden = false; requestAnimationFrame(() => nudge.classList.add('show'));
        removeEventListener('scroll', onScroll);
      }
    };
    addEventListener('scroll', onScroll, { passive: true });
    nudge.querySelector('.nudge-x').addEventListener('click', () => { nudge.classList.remove('show'); store.sset('mentis-nudge', '1'); setTimeout(() => nudge.hidden = true, 500); });
    nudge.querySelector('.btn').addEventListener('click', () => store.sset('mentis-nudge', '1'));
  }

  // Formulario guiado "Empieza aquí"
  const wz = document.querySelector('[data-wizard]');
  if (wz) {
    const steps = [...wz.querySelectorAll('.wz-step')], bar = wz.querySelector('.wz-bar i');
    const back = wz.querySelector('.wz-back'), next = wz.querySelector('.wz-next');
    const PROS = window.MENTIS_PROS || {};
    let cur = 0;
    const val = n => [...wz.querySelectorAll(`[name="${n}"]:checked`)].map(i => i.value);
    const valid = () => cur === 0 ? val('quien').length : cur === 1 ? val('motivo').length : cur === 2 ? val('sede').length : true;
    // Recomienda a todos los profesionales que atienden a ese público, según su ficha.
    // Los que coinciden con el motivo van primero. La sede filtra solo si está cargada en la ficha.
    // "Para mí" incluye adolescentes (así lo dice la opción).
    // Si alguien atiende el motivo elegido, se muestran solo esas personas, las que cubren más motivos primero.
    const PUBLICO = { yo: ['Adolescentes', 'Adultos', 'Adultos mayores', 'Jóvenes adultos', 'Jóvenes'], hijo: ['Niños', 'Adolescentes'], pareja: ['Parejas'], familia: ['Familias', 'Familias y docentes'] };
    const MOTIVO_SVC = {
      'Ansiedad o estrés': ['terapia-individual'], 'Tristeza o desánimo': ['terapia-individual'], 'Duelo o pérdida': ['terapia-individual'], 'Autoestima': ['terapia-individual'],
      'Relación de pareja': ['terapia-de-pareja'], 'Conducta o emociones de un niño': ['psicologia-infantil'],
      'Aprendizaje o colegio': ['psicopedagogia'], 'Orientación vocacional': ['evaluacion-y-orientacion-vocacional']
    };
    const recommend = () => {
      const q = val('quien')[0], m = val('motivo'), sede = val('sede')[0];
      const lista = Array.isArray(PROS) ? PROS : [];
      let r = lista.filter(p => p.who.some(w => PUBLICO[q].includes(w)));
      const enSede = r.filter(p => sede === 'En línea' || !p.sede || p.sede.includes(sede));
      if (enSede.length) r = enSede;
      // Para un hijo o hija, los motivos emocionales también los atiende psicología infantil
      const svcDe = x => (MOTIVO_SVC[x] || []).concat(q === 'hijo' && (MOTIVO_SVC[x] || []).includes('terapia-individual') ? ['psicologia-infantil'] : []);
      const score = p => m.reduce((s, x) => s + (svcDe(x).some(v => p.svc.includes(v)) ? 1 : 0), 0);
      let ranked = r.map((p, i) => [p, score(p), i]).sort((a, b) => b[1] - a[1] || a[2] - b[2]);
      if (ranked.some(x => x[1] > 0)) ranked = ranked.filter(x => x[1] > 0);
      return ranked.slice(0, 6).map(x => x[0]);
    };
    const NUM = { Quito: '593961351744', Ibarra: '593996808999' };
    const LBL = { yo: 'para mí', hijo: 'para mi hijo o hija', pareja: 'para mi pareja y yo', familia: 'para mi familia' };
    const finish = () => {
      const recs = recommend();
      const nombre = wz.querySelector('[name="nombre"]').value.trim();
      const sede = val('sede')[0], motivos = val('motivo').join(', ').toLowerCase();
      const base = `Hola, Mentis${nombre ? `, soy ${nombre}` : ''}. Me gustaría agendar una primera cita ${LBL[val('quien')[0]]} (${sede}). Motivo: ${motivos}.`;
      const link = (num, txt) => `https://wa.me/${num}?text=` + encodeURIComponent(txt);
      const ARR = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
      // Cada tarjeta: resumen, enlace al perfil y botón para agendar con esa persona en el WhatsApp de su sede
      wz.querySelector('.wz-pros').innerHTML = recs.map(p => {
        const ps = sede === 'En línea' ? (p.sede || ['Quito'])[0] : (p.sede && p.sede.includes(sede) ? sede : (p.sede || ['Quito'])[0]);
        return `<div class="wz-pro"><span class="av">${p.photo ? `<img src="img/${p.photo}.webp" alt="">` : p.ini}</span><span class="wz-pro-tx"><b>${p.name}</b><small>${p.role} · ${(p.sede || []).join(', ')}${p.sede ? ' y en línea' : ''}</small><span class="wz-pro-short">${p.short || ''}</span><span class="wz-pro-act"><a href="equipo-${p.slug}.html" target="_blank" rel="noopener">Ver perfil</a><a href="${link(NUM[ps], `${base} Quisiera agendar con ${p.name}.`)}" target="_blank" rel="noopener" class="wz-pro-wa">Agendar con ${p.name.split(' ')[0]} ${ARR}</a></span></span></div>`;
      }).join('');
      wz.querySelector('.wz-sum').textContent = `Terapia ${LBL[val('quien')[0]]} · ${val('motivo').join(', ')} · ${sede}`;
      const msg = `${base} Me recomendaron agendar con ${recs.length > 3 ? 'alguien de su equipo' : recs.map(p => p.name).join(' o ')}.`;
      // Quito o Ibarra: su WhatsApp. En línea: la persona elige a qué sede escribir.
      const sedes = sede === 'En línea' ? ['Quito', 'Ibarra'] : [sede];
      wz.querySelector('.wz-sends').innerHTML = sedes.map((x, i) => `<a class="btn${i ? ' btn-line' : ''}" href="${link(NUM[x], msg)}" target="_blank" rel="noopener">Enviar a WhatsApp ${x} ${ARR}</a>`).join('');
    };
    const go = i => {
      steps[cur].classList.remove('on'); cur = i; steps[cur].classList.add('on');
      bar.style.width = Math.min(100, (cur + 1) * 33.4) + '%';
      back.disabled = cur === 0;
      next.hidden = cur === 3;
      if (cur === 3) finish();
      next.disabled = !valid();
      wz.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    };
    wz.addEventListener('change', e => {
      next.disabled = !valid();
      // en preguntas de una sola respuesta avanza solo
      if (e.target.type === 'radio' && cur < 2) setTimeout(() => go(cur + 1), 280);
    });
    next.addEventListener('click', () => valid() && go(cur + 1));
    back.addEventListener('click', () => cur > 0 && go(cur - 1));
    back.disabled = true; next.disabled = true;
  }

  // Botón flotante "¿Hablamos?": elegir WhatsApp de Quito o de Ibarra
  const waBtn = document.querySelector('.wa-box .wa'), waMenu = document.getElementById('wa-menu');
  if (waBtn && waMenu) {
    const setOpen = o => { waMenu.hidden = !o; waBtn.setAttribute('aria-expanded', o); };
    waBtn.addEventListener('click', e => { e.stopPropagation(); setOpen(waMenu.hidden); });
    document.addEventListener('click', e => { if (!waMenu.hidden && !waMenu.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') setOpen(false); });
  }

  // Año del pie
  document.querySelectorAll('[data-year]').forEach(e => e.textContent = new Date().getFullYear());
})();
