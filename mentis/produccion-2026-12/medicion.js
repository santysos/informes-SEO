/* Medición de psicomentis.com (GA4). Solo se carga si la persona acepta las cookies.
   Nunca se envían nombre, teléfono, motivo de consulta ni el texto de los mensajes. */
(() => {
  const ID = 'G-B5H4BC183D', CLAVE = 'mentis-cookies';
  let activo = false;
  const permiso = () => { try { return localStorage.getItem(CLAVE) === 'all'; } catch (e) { return false; } };
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };

  const iniciar = () => {
    window['ga-disable-' + ID] = false;
    if (activo) return;
    activo = true;
    gtag('js', new Date());
    gtag('config', ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    const s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(s);
  };
  const detener = () => {
    window['ga-disable-' + ID] = true;
    document.cookie.split(';').map(c => c.split('=')[0].trim()).filter(n => n.startsWith('_ga')).forEach(n => {
      ['', '; domain=.psicomentis.com'].forEach(d => { document.cookie = n + '=; Max-Age=0; path=/' + d; });
    });
  };
  const evento = (nombre, datos) => {
    if (activo && permiso()) gtag('event', nombre, Object.assign({ pagina: location.pathname, transport_type: 'beacon' }, datos));
  };

  if (permiso()) iniciar();

  document.addEventListener('click', e => {
    const c = e.target.closest('[data-cookies]');
    if (c) { c.dataset.cookies === 'all' ? iniciar() : detener(); return; }
    const a = e.target.closest('a[href]');
    if (!a) return;
    if (/wa\.me|whatsapp/i.test(a.href)) {
      const sede = a.href.includes('593996808999') ? 'Ibarra' : a.href.includes('593961351744') ? 'Quito' : 'otra';
      const origen = a.closest('[data-wizard]') ? 'recomendador' : a.closest('.wa-box') ? 'boton flotante' : a.closest('footer') ? 'pie' : 'pagina';
      evento('whatsapp_click', { sede, origen });
    } else if (a.protocol === 'tel:') evento('phone_click', {});
    else if (a.protocol === 'mailto:') evento('email_click', {});
  }, true);

  // «submit» solo ocurre cuando el formulario está completo y válido
  document.getElementById('form-contacto')?.addEventListener('submit', e => {
    evento('form_contacto', { sede: new FormData(e.target).get('sede') });
  });
})();
