const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const paras = t => String(t ?? '').split(/\n\s*\n/).filter(p => p.trim()).map(p => `<p>${esc(p)}</p>`).join('');
const slug = t => String(t).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'section';
const strict = u => fetch(u, { cache: 'no-cache' } ).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
const optional = (u, fb) => fetch(u, { cache: 'no-cache' }).then(r => r.ok ? r.json() : fb).catch(() => fb);
const safeLink = u => /^(https?:|mailto:)/i.test(u || '') ? u : '';

// Works sorted by year, newest first; works without a year go last, in their original order.
function sortWorks(list) {
  const yr = x => parseInt(x.year, 10);
  return list.map((x, i) => ({ x, i })).sort((a, b) => {
    const ya = yr(a.x), yb = yr(b.x), na = isNaN(ya), nb = isNaN(yb);
    if (na || nb) return (na - nb) || (a.i - b.i);
    return (yb - ya) || (a.i - b.i);
  }).map(o => o.x);
}

// Fullscreen lightbox with previous/next (galleries and work photos)
const lb = { list: [], i: 0, alt: '' };
function lbShow(i) {
  lb.i = (i + lb.list.length) % lb.list.length;
  $('#lb-img').src = lb.list[lb.i];
  $('#lb-img').alt = lb.alt;
  $('#lb-count').textContent = lb.list.length > 1 ? `${lb.i + 1} / ${lb.list.length}` : '';
}
function openLightbox(list, i, alt) {
  lb.list = list; lb.alt = alt || '';
  $('#lb-prev').hidden = $('#lb-next').hidden = list.length < 2;
  lbShow(i);
  $('#lb').showModal();
}
$('#lb-prev').onclick = () => lbShow(lb.i - 1);
$('#lb-next').onclick = () => lbShow(lb.i + 1);
$('#lb-close').onclick = () => $('#lb').close();
$('#lb').addEventListener('click', e => { if (e.target === $('#lb')) $('#lb').close(); });
document.addEventListener('keydown', e => {
  if ($('#lb').open && lb.list.length > 1) {
    if (e.key === 'ArrowLeft') lbShow(lb.i - 1);
    if (e.key === 'ArrowRight') lbShow(lb.i + 1);
  }
  const g = e.target.closest && e.target.closest('.sculpt-grid img');
  if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); g.click(); }
});
let touchX = null;
$('#lb').addEventListener('touchstart', e => { touchX = e.touches[0].clientX; }, { passive: true });
$('#lb').addEventListener('touchend', e => {
  if (touchX === null || lb.list.length < 2) return;
  const dx = e.changedTouches[0].clientX - touchX; touchX = null;
  if (Math.abs(dx) > 50) lbShow(lb.i + (dx < 0 ? 1 : -1));
}, { passive: true });
// Click on any gallery image (sculptures, free sections) opens it with its gallery siblings
document.addEventListener('click', e => {
  const img = e.target.closest('.sculpt-grid img'); if (!img) return;
  const imgs = [...img.parentElement.querySelectorAll('img')];
  openLightbox(imgs.map(x => x.getAttribute('src')), imgs.indexOf(img), img.alt);
});

async function load() {
  const bioPromise = optional('data/bio.json', {});
  const readyBio = bioPromise.then(bio => {
    const portrait = $('#portrait');
    if (bio.portrait) portrait.src = bio.portrait;
    else portrait.hidden = true;
    return bio;
  });
  const [w, bio, sc, ex, se] = await Promise.all([
    strict('data/works.json'), readyBio, optional('data/sculptures.json', {}),
    optional('data/expositions.json', {}), optional('data/sections.json', {})
  ]);
  const works = sortWorks((w.works || []).filter(x => x && x.title));

  // Biography
  $('#bio').innerHTML = paras(bio.bio);

  // Works
  $('#grid').innerHTML = works.map((x, i) => {
    const img = (x.images || [])[0];
    const meta = [x.dimensions, x.price].filter(Boolean).map(esc).join(' · ');
    return `<button class="work" data-i="${i}" aria-label="Voir ${esc(x.title)}">
      <div class="ph">${img ? `<img loading="lazy" src="${esc(img)}" alt="${esc(x.title)}">` : ''}</div>
      <h3>${esc(x.title)}</h3>${meta ? `<small>${meta}</small>` : ''}</button>`;
  }).join('');

  // Sculptures
  const scImgs = sc.images || [];
  if (sc.text || scImgs.length) {
    $('#sculptures').hidden = false;
    $('#sculpt-text').innerHTML = paras(sc.text);
    $('#sculpt-grid').innerHTML = scImgs.map(u => `<img loading="lazy" tabindex="0" role="button" src="${esc(u)}" alt="Sculpture en terre cuite">`).join('');
  }

  // Free sections
  const used = new Set(['biographie', 'oeuvres', 'sculptures', 'expositions', 'contact', 'extra']);
  const extra = (se.sections || []).filter(s => s && s.title).map(s => {
    let id = slug(s.title), n = 2; const base = id;
    while (used.has(id)) id = `${base}-${n++}`;
    used.add(id);
    const link = safeLink(s.link);
    return { id, title: s.title, html: `<section id="${id}"><h2>${esc(s.title)}</h2>
      ${s.text ? `<div class="sculpt-text">${paras(s.text)}</div>` : ''}
      ${(s.images || []).length ? `<div class="sculpt-grid">${s.images.map(u => `<img loading="lazy" tabindex="0" role="button" src="${esc(u)}" alt="${esc(s.title)}">`).join('')}</div>` : ''}
      ${link ? `<p><a class="more" href="${esc(link)}" target="_blank" rel="noopener">${esc(s.link_label || link)}</a></p>` : ''}</section>` };
  });
  $('#extra').innerHTML = extra.map(e => e.html).join('');

  // Exhibitions
  const expos = (ex.expositions || []).filter(e => e && e.title);
  if (expos.length) {
    $('#expositions').hidden = false;
    $('#expos').innerHTML = expos.map(e =>
      `<li><span class="d">${esc(e.date)}</span><span>${esc(e.title)}${e.place ? `<span class="p">${esc(e.place)}</span>` : ''}</span></li>`).join('');
  }

  // Navigation menu
  const nav = [['biographie', 'Biographie'], ['oeuvres', 'Œuvres']];
  if (!$('#sculptures').hidden) nav.push(['sculptures', 'Sculptures']);
  extra.forEach(e => nav.push([e.id, e.title]));
  if (expos.length) nav.push(['expositions', 'Expositions']);
  nav.push(['contact', 'Contact']);
  $('#nav').innerHTML = nav.map(([id, t]) => `<a href="#${id}">${esc(t)}</a>`).join('');

  // Work detail dialog
  const dlg = $('#dlg');
  let imageVersion = 0;
  $('#grid').addEventListener('click', e => {
    const b = e.target.closest('.work'); if (!b) return;
    const x = works[b.dataset.i], imgs = x.images || [];
    const main = $('#dlg-main');
    let cur = 0;
    const show = n => {
      cur = n;
      const version = ++imageVersion;
      main.hidden = true;
      if (imgs.length) {
        const src = imgs[n];
        main.src = src;
        main.alt = x.title;
        main.decode().then(() => {
          if (version === imageVersion) main.hidden = false;
        }).catch(error => {
          if (version !== imageVersion) return;
          main.hidden = false;
          console.error(`Unable to decode artwork image: ${src}`, error);
        });
      } else {
        main.removeAttribute('src');
        main.alt = '';
      }
      [...$('#dlg-thumbs').children].forEach((t, j) => j === n ? t.setAttribute('aria-current', '') : t.removeAttribute('aria-current'));
    };
    $('#dlg-thumbs').innerHTML = imgs.length > 1 ? imgs.map((u, j) => `<img src="${esc(u)}" alt="Vue ${j + 1}" data-n="${j}">`).join('') : '';
    $('#dlg-thumbs').onclick = ev => ev.target.dataset.n && show(+ev.target.dataset.n);
    const lines = [x.medium, [x.dimensions, x.frame && 'encadrement ' + x.frame].filter(Boolean).join(', ')].filter(Boolean).map(esc).join('<br>');
    $('#dlg-info').innerHTML = `<h3>${esc(x.title)}</h3>${lines ? `<p>${lines}</p>` : ''}${x.description ? `<p>${esc(x.description)}</p>` : ''}${x.price ? `<p class="price">Prix : ${esc(x.price)}</p>` : ''}${x.poem ? `<p class="poem">${esc(x.poem)}</p>` : ''}`;
    main.onclick = () => imgs.length && openLightbox(imgs, cur, x.title);
    show(0); dlg.showModal();
  });
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  $('#dlg-close').onclick = () => dlg.close();
}
load().catch(() => {
  const local = location.protocol === 'file:';
  $('#grid').innerHTML = local
    ? '<p>Aperçu local impossible en double-cliquant sur index.html. Dans ce dossier, lancez <code>python3 -m http.server 8000</code> puis ouvrez http://localhost:8000</p>'
    : '<p>Les œuvres n’ont pas pu être chargées.</p>';
});
