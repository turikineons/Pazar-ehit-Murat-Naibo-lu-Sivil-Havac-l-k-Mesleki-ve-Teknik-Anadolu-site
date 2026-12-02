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

  /* ---- Türkçe karakterleri sadeleştirerek arama ---- */
  function fold(text) {
    return (text || '')
      .toLowerCase()
      .replace(/ı/g, 'i')
      .replace(/ş/g, 's')
      .replace(/ğ/g, 'g')
      .replace(/ü/g, 'u')
      .replace(/ö/g, 'o')
      .replace(/ç/g, 'c')
      .replace(/[^a-z0-9 ]/g, ' ');
  }

  /* ---- Site içi arama ---- */
  var searchPanel = document.getElementById('searchPanel');

  if (searchPanel) {
    var searchBtn = document.getElementById('searchOpen');
    var searchClose = document.getElementById('searchClose');
    var searchInput = document.getElementById('searchInput');
    var searchList = document.getElementById('searchResults');
    var searchEmpty = document.getElementById('searchEmpty');
    var searchHint = document.getElementById('searchHint');
    var searchIndex = null;
    var results = [];
    var sel = -1;

    fetch('assets/arama.json')
      .then(function (res) { return res.ok ? res.json() : []; })
      .then(function (data) {
        searchIndex = data.map(function (d) {
          return {
            title: d.title, cat: d.cat, url: d.url, text: d.text,
            hedef: fold(d.title + ' ' + d.cat + ' ' + d.text),
            baslik: fold(d.title)
          };
        });
      })
      .catch(function () { searchIndex = []; });

    function renderSearch() {
      var words = fold(searchInput.value).trim().split(/\s+/).filter(Boolean);
      results = [];

      if (searchIndex && words.length) {
        results = searchIndex.map(function (item) {
          var score = 0;
          for (var wi = 0; wi < words.length; wi++) {
            var w = words[wi];
            if (item.hedef.indexOf(w) === -1) { score = -1; break; }
            if (item.baslik.indexOf(w) === 0) score += 6;
            else if (item.baslik.indexOf(w) > -1) score += 3;
            else score += 1;
          }
          return { item: item, score: score };
        }).filter(function (r) { return r.score > 0; })
          .sort(function (a, b) { return b.score - a.score; })
          .slice(0, 12)
          .map(function (r) { return r.item; });
      }

      while (searchList.firstChild) searchList.removeChild(searchList.firstChild);
      results.forEach(function (item) {
        var li = document.createElement('li');
        li.className = 'search__item';
        var a = document.createElement('a');
        a.href = item.url;
        var cat = document.createElement('span');
        cat.className = 'search__cat';
        cat.textContent = item.cat;
        var title = document.createElement('span');
        title.className = 'search__title';
        title.textContent = item.title;
        var text = document.createElement('span');
        text.className = 'search__text';
        text.textContent = item.text;
        a.appendChild(cat); a.appendChild(title); a.appendChild(text);
        li.appendChild(a);
        searchList.appendChild(li);
      });

      sel = -1;
      searchHint.hidden = words.length > 0;
      if (words.length && searchIndex === null) {
        searchHint.hidden = false;
        searchHint.textContent = 'Arama dizini yükleniyor…';
      } else if (words.length) {
        searchHint.textContent = '';
      }
      searchEmpty.hidden = !(words.length && searchIndex !== null && results.length === 0);
    }

    function openSearch() {
      searchPanel.hidden = false;
      document.body.classList.add('is-locked');
      searchInput.value = '';
      searchHint.textContent = 'Yazmaya başlayın — örnek: “TB2”, “kübik uydu”, “taşıma kuvveti”.';
      renderSearch();
      setTimeout(function () { searchInput.focus(); }, 30);
    }

    function closeSearch() {
      searchPanel.hidden = true;
      document.body.classList.remove('is-locked');
      if (searchBtn) searchBtn.focus();
    }

    function moveSel(step) {
      if (!results.length) return;
      sel = (sel + step + results.length) % results.length;
      var items = searchList.children;
      for (var i = 0; i < items.length; i++) items[i].classList.toggle('is-sel', i === sel);
      if (items[sel]) items[sel].scrollIntoView({ block: 'nearest' });
    }

    if (searchBtn) searchBtn.addEventListener('click', openSearch);
    if (searchClose) searchClose.addEventListener('click', closeSearch);
    searchInput.addEventListener('input', renderSearch);

    searchPanel.addEventListener('click', function (e) {
      if (e.target === searchPanel) closeSearch();
    });

    searchInput.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); moveSel(1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); moveSel(-1); }
      else if (e.key === 'Enter') {
        var target = results[sel] || results[0];
        if (target) window.location.href = target.url;
      } else if (e.key === 'Escape') { closeSearch(); }
    });

    document.addEventListener('keydown', function (e) {
      var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        if (searchPanel.hidden) openSearch(); else closeSearch();
      } else if (e.key === '/' && !typing && searchPanel.hidden) {
        e.preventDefault(); openSearch();
      } else if (e.key === 'Escape' && !searchPanel.hidden) {
        closeSearch();
      }
    });
  }

  /* ---- Havacılık sözlüğü filtresi ---- */
  var termList = document.getElementById('termList');

  if (termList) {
    var termItems = termList.querySelectorAll('.term');
    var glossInput = document.getElementById('glossSearch');
    var glossCount = document.getElementById('glossCount');
    var glossEmpty = document.getElementById('glossEmpty');
    var letterBtns = document.querySelectorAll('.letter');
    var activeLetter = 'all';

    function filterTerms() {
      var q = fold(glossInput ? glossInput.value : '').trim();
      var shown = 0;

      termItems.forEach(function (el) {
        var letterOk = activeLetter === 'all' || el.dataset.letter === activeLetter;
        var textOk = !q || fold(el.textContent).indexOf(q) > -1;
        var ok = letterOk && textOk;
        el.hidden = !ok;
        if (ok) shown++;
      });

      if (glossCount) glossCount.textContent = shown + ' terim gösteriliyor';
      if (glossEmpty) glossEmpty.hidden = shown !== 0;
    }

    if (glossInput) glossInput.addEventListener('input', filterTerms);

    letterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeLetter = btn.dataset.letter;
        letterBtns.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle('is-active', on);
          b.setAttribute('aria-pressed', String(on));
        });
        filterTerms();
      });
    });
  }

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
