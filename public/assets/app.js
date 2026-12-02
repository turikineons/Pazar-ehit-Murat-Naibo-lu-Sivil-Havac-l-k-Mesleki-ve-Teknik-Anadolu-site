// Mobil menü, galeri filtreleri, fotoğraf değiştirme ve görünür olunca animasyon.
(function () {
  'use strict';

  /* ---- Mobil menü ---- */
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('primaryNav');

  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
    });

    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });

    document.addEventListener('click', function (e) {
      if (!nav.classList.contains('is-open')) return;
      if (nav.contains(e.target) || toggle.contains(e.target)) return;
      nav.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  /* ---- Üreticiye göre filtreleme ---- */
  var filters = document.querySelectorAll('.filter');
  var cards = document.querySelectorAll('.uav');

  filters.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var value = btn.dataset.filter;

      filters.forEach(function (b) {
        var active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });

      cards.forEach(function (card) {
        var show = value === 'all' || card.dataset.maker === value;
        card.classList.toggle('is-hidden', !show);
      });
    });
  });

  /* ---- Kart içindeki fotoğrafı değiştirme ---- */
  document.querySelectorAll('.uav__thumbs').forEach(function (group) {
    var card = group.closest('.uav');
    var mainImg = card.querySelector('.uav__img');
    var credit = card.querySelector('.uav__credit');

    group.querySelectorAll('.thumb').forEach(function (thumb) {
      thumb.addEventListener('click', function () {
        group.querySelectorAll('.thumb').forEach(function (t) {
          t.classList.remove('is-active');
        });
        thumb.classList.add('is-active');

        mainImg.src = thumb.dataset.src;
        mainImg.alt = thumb.dataset.alt || '';
        if (credit && thumb.dataset.credit) {
          credit.textContent = thumb.dataset.credit;
        }
      });
    });
  });

  /* ---- Galeri: büyük fotoğraf + küçük resimler + büyütme ---- */
  var lightbox = null;
  var lightboxState = null;

  function buildLightbox() {
    lightbox = document.createElement('div');
    lightbox.className = 'lightbox';
    lightbox.innerHTML =
      '<button class="lightbox__close" type="button" aria-label="Kapat">×</button>' +
      '<button class="lightbox__nav lightbox__nav--prev" type="button" aria-label="Önceki fotoğraf">‹</button>' +
      '<figure class="lightbox__inner"><img alt=""><figcaption></figcaption></figure>' +
      '<button class="lightbox__nav lightbox__nav--next" type="button" aria-label="Sonraki fotoğraf">›</button>';
    document.body.appendChild(lightbox);

    lightbox.querySelector('.lightbox__close').addEventListener('click', closeLightbox);
    lightbox.querySelector('.lightbox__nav--prev').addEventListener('click', function () { step(-1); });
    lightbox.querySelector('.lightbox__nav--next').addEventListener('click', function () { step(1); });
    lightbox.addEventListener('click', function (e) {
      if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener('keydown', function (e) {
      if (!lightbox.classList.contains('is-open')) return;
      if (e.key === 'Escape') closeLightbox();
      if (e.key === 'ArrowLeft') step(-1);
      if (e.key === 'ArrowRight') step(1);
    });
  }

  function renderLightbox() {
    if (!lightbox || !lightboxState) return;
    var item = lightboxState.list[lightboxState.i];
    lightbox.querySelector('img').src = item.src;
    lightbox.querySelector('img').alt = item.title;
    lightbox.querySelector('figcaption').textContent = item.title + ' · ' + item.cap;
  }

  function step(dir) {
    if (!lightboxState) return;
    var len = lightboxState.list.length;
    lightboxState.i = (lightboxState.i + dir + len) % len;
    renderLightbox();
    if (lightboxState.onChange) lightboxState.onChange(lightboxState.i);
  }

  function openLightbox(list, start, onChange) {
    if (!lightbox) buildLightbox();
    lightboxState = { list: list, i: start, onChange: onChange };
    renderLightbox();
    lightbox.classList.add('is-open');
    document.body.classList.add('is-locked');
    lightbox.querySelector('.lightbox__close').focus();
  }

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove('is-open');
    document.body.classList.remove('is-locked');
  }

  document.querySelectorAll('.gal').forEach(function (gal) {
    var stage = gal.querySelector('.gal__stage');
    var img = gal.querySelector('.gal__img');
    var capTitle = gal.querySelector('.gal__cap strong');
    var capText = gal.querySelector('.gal__cap span');
    var thumbs = Array.prototype.slice.call(gal.querySelectorAll('.gal__thumb'));
    var list = thumbs.map(function (t) {
      return { src: t.dataset.src, title: t.dataset.title, cap: t.dataset.cap };
    });
    var current = 0;

    function show(i, fromLightbox) {
      current = i;
      img.src = list[i].src;
      img.alt = list[i].title;
      capTitle.textContent = list[i].title;
      capText.textContent = list[i].cap;
      thumbs.forEach(function (t, ti) { t.classList.toggle('is-active', ti === i); });
      if (fromLightbox) return;
    }

    thumbs.forEach(function (t, i) {
      t.addEventListener('click', function () { show(i, false); });
    });

    function open() { openLightbox(list, current, function (i) { show(i, true); }); }

    stage.addEventListener('click', open);
    stage.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); }
    });
  });

  /* ---- Kaydırınca belirme animasyonu ---- */
  var revealItems = document.querySelectorAll('.uav, .cat');

  if ('IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -60px 0px', threshold: 0.08 });

    revealItems.forEach(function (item, i) {
      item.style.transitionDelay = (i % 3) * 70 + 'ms';
      observer.observe(item);
    });
  } else {
    revealItems.forEach(function (item) { item.classList.add('is-in'); });
  }
})();
