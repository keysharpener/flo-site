const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

async function load() {
  const [w, s] = await Promise.all([fetch('data/works.json'), fetch('data/site.json')].map(p => p.then(r => r.json())));
  const works = w.works || [];

  $('#grid').innerHTML = works.map((x, i) => `
    <button class="work" data-i="${i}" aria-label="Voir ${esc(x.title)}">
      <div class="ph"><img loading="lazy" src="${esc(x.images[0])}" alt="${esc(x.title)}"></div>
      <h3>${esc(x.title)}</h3><small>${esc(x.dimensions)}${x.price ? ' · ' + esc(x.price) : ''}</small>
    </button>`).join('');

  $('#portrait').src = s.portrait;
  $('#bio').innerHTML = s.bio.split(/\n\s*\n/).map(p => `<p>${esc(p)}</p>`).join('');
  $('#expos').innerHTML = (s.expositions || []).map(e =>
    `<li><span class="d">${esc(e.date)}</span><span>${esc(e.title)}<span class="p">${esc(e.place)}</span></span></li>`).join('');

  $('#sculpt-text').innerHTML = (s.sculptures_text || '').split(/\n\s*\n/).map(p => `<p>${esc(p)}</p>`).join('');
  $('#sculpt-grid').innerHTML = (s.sculptures_images || []).map(u => `<img loading="lazy" src="${esc(u)}" alt="Sculpture en terre cuite">`).join('');

  const dlg = $('#dlg');
  $('#grid').addEventListener('click', e => {
    const b = e.target.closest('.work'); if (!b) return;
    const x = works[b.dataset.i];
    const show = n => {
      $('#dlg-main').src = x.images[n]; $('#dlg-main').alt = x.title;
      [...$('#dlg-thumbs').children].forEach((t, j) => j === n ? t.setAttribute('aria-current', '') : t.removeAttribute('aria-current'));
    };
    $('#dlg-thumbs').innerHTML = x.images.length > 1 ? x.images.map((u, j) => `<img src="${esc(u)}" alt="Vue ${j + 1}" data-n="${j}">`).join('') : '';
    $('#dlg-thumbs').onclick = ev => ev.target.dataset.n && show(+ev.target.dataset.n);
    const lines = [x.medium, [x.dimensions, x.frame && 'encadrement ' + x.frame].filter(Boolean).join(', ')].filter(Boolean).map(esc).join('<br>');
    $('#dlg-info').innerHTML = `<h3>${esc(x.title)}</h3><p>${lines}</p><p>${esc(x.description)}</p>${x.price ? `<p class="price">Prix : ${esc(x.price)}</p>` : ''}${x.poem ? `<p class="poem">${esc(x.poem)}</p>` : ''}`;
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
