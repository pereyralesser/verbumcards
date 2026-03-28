/* ═══════════════════════════════════════════════════════════
   VERBUM — app.js
   Grilla de 24 cartas + filtros + modal
   ═══════════════════════════════════════════════════════════ */

(function () {
  'use strict';

  /* ── Elementos del DOM ─────────────────────────────────── */
  const grid      = document.getElementById('cardsGrid');
  const overlay   = document.getElementById('modalOverlay');
  const closeBtn  = document.getElementById('modalClose');
  const filterTabs = document.querySelectorAll('.tab');

  /* ── Modal fields ──────────────────────────────────────── */
  const mImg       = document.getElementById('modalImg');
  const mNum       = document.getElementById('modalNum');
  const mEyebrow   = document.getElementById('modalEyebrow');
  const mTitle     = document.getElementById('modalTitle');
  const mVerse     = document.getElementById('modalVerse');
  const mRef       = document.getElementById('modalRef');
  const mSymbols   = document.getElementById('modalSymbols');
  const mQuestions = document.getElementById('modalQuestions');
  const mSupport   = document.getElementById('modalSupport');

  /* ── Render grid ────────────────────────────────────────── */
  function renderGrid() {
    grid.innerHTML = '';
    CARDS.forEach(function (card) {
      var el = document.createElement('div');
      el.className = 'card';
      el.dataset.id = card.id;
      el.innerHTML =
        '<img class="card-img" src="' + card.img + '" alt="Carta ' + card.roman + ' — ' + card.name + '" loading="lazy"/>' +
        '<p class="card-label">' + card.roman + ' · ' + card.name + '</p>';
      el.addEventListener('click', function () { openModal(card); });
      grid.appendChild(el);
    });
  }

  /* ── Filter tabs ────────────────────────────────────────── */
  filterTabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      filterTabs.forEach(function (t) { t.classList.remove('active'); });
      tab.classList.add('active');

      var filter = tab.dataset.filter;
      var cards = grid.querySelectorAll('.card');

      cards.forEach(function (card) {
        var id = parseInt(card.dataset.id, 10);
        var show = true;

        if (filter === '1-10')  show = id >= 1  && id <= 10;
        if (filter === '11-24') show = id >= 11 && id <= 24;

        card.classList.toggle('hidden', !show);
      });
    });
  });

  /* ── Open modal ─────────────────────────────────────────── */
  function openModal(card) {
    mImg.src = card.img;
    mImg.alt = card.name;
    mNum.textContent = '✦ ' + card.roman + ' ✦';
    mEyebrow.textContent = 'Carta ' + card.roman;
    mTitle.textContent = card.name;
    mVerse.textContent = '\u201C' + card.verse + '\u201D';
    mRef.textContent = '— ' + card.ref;

    /* Symbolism */
    mSymbols.innerHTML = '';
    card.symbolism.forEach(function (s) {
      var li = document.createElement('li');
      li.innerHTML = '<strong>' + s.element + '</strong> — ' + s.meaning;
      mSymbols.appendChild(li);
    });

    /* Questions */
    mQuestions.innerHTML = '';
    card.questions.forEach(function (q) {
      var li = document.createElement('li');
      li.textContent = q;
      mQuestions.appendChild(li);
    });

    /* Support verses */
    mSupport.innerHTML = '';
    card.support.forEach(function (v) {
      var d = document.createElement('div');
      d.className = 'support-item';
      d.innerHTML =
        '<span class="support-ref">' + v.ref + '</span>' +
        '<span class="support-text">' + v.text + '</span>';
      mSupport.appendChild(d);
    });

    /* Show */
    overlay.classList.add('open');
    document.body.style.overflow = 'hidden';

    /* Scroll modal to top */
    var modal = document.getElementById('modal');
    if (modal) modal.scrollTop = 0;
  }

  /* ── Close modal ────────────────────────────────────────── */
  function closeModal() {
    overlay.classList.remove('open');
    document.body.style.overflow = '';
  }

  closeBtn.addEventListener('click', closeModal);
  overlay.addEventListener('click', function (e) {
    if (e.target === overlay) closeModal();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeModal();
  });

  /* ── Smooth scroll for hero CTA ─────────────────────────── */
  var heroCta = document.querySelector('.hero-cta');
  if (heroCta) {
    heroCta.addEventListener('click', function (e) {
      e.preventDefault();
      var target = document.getElementById('cartas');
      if (target) {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  }

  /* ── Init ────────────────────────────────────────────────── */
  renderGrid();

}());
