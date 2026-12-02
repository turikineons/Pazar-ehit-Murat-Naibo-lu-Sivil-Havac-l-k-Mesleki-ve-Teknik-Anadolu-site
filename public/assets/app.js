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
