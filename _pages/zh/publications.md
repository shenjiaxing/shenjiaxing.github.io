---
permalink: /zh/publications
alt_url: /publications
lang: zh-Hant
title: "論文發表"
excerpt: "沈家星博士與智動實驗室（A2HD Lab）發表的期刊論文、會議論文及獲獎研究成果。"
author_profile: true
---

{% assign pubs = site.data.publications %}

<h1>論文發表</h1>

<div class="pub-toolbar" role="region" aria-label="論文篩選工具">
  <div class="pub-toolbar__row">
    <div class="pub-filters" role="group" aria-label="按類別篩選">
      <button type="button" class="pub-filter-btn is-active" data-filter="all" aria-pressed="true">全部 ({{ pubs.counts.total }})</button>
      <button type="button" class="pub-filter-btn" data-filter="journal" aria-pressed="false">期刊論文 ({{ pubs.counts.journal }})</button>
      <button type="button" class="pub-filter-btn" data-filter="conference" aria-pressed="false">會議論文 ({{ pubs.counts.conference }})</button>
      <button type="button" class="pub-filter-btn" data-filter="ccfa" aria-pressed="false">CCF-A ({{ pubs.counts.ccfa }})</button>
      <button type="button" class="pub-filter-btn" data-filter="award" aria-pressed="false">獲獎論文 ({{ pubs.counts.awards }})</button>
    </div>

    <input
      type="search"
      id="pub-search-input"
      class="pub-search"
      placeholder="搜尋標題、作者、期刊/會議或年份…"
      aria-label="搜尋論文"
    >
  </div>

  <nav class="pub-year-nav" id="pub-year-nav" aria-label="按年份跳轉">
    <span>年份跳轉：</span>
    {% for group in pubs.groups %}
      {% if group.label == '2019 and Before' %}
        {% assign zh_label = '2019 及以前' %}
      {% else %}
        {% assign zh_label = group.label %}
      {% endif %}
      <a href="#year-{{ group.slug }}" data-year-link="{{ group.slug }}">{{ zh_label }}</a>
    {% endfor %}
  </nav>
</div>

<div class="pub-legend">
  <span>粗體為 <strong>Jiaxing Shen</strong> · <code>*</code> 表示通訊作者或共同第一作者。</span>
  <span id="pub-result-summary" role="status" aria-live="polite" aria-atomic="true">顯示 {{ pubs.counts.total }} / {{ pubs.counts.total }} 篇論文</span>
</div>

<div id="pub-sections">
  {% for group in pubs.groups %}
    {% if group.label == '2019 and Before' %}
      {% assign zh_label = '2019 及以前' %}
    {% else %}
      {% assign zh_label = group.label %}
    {% endif %}
    <section class="pub-year-section" id="year-{{ group.slug }}" data-year-group="{{ group.slug }}">
      <h2 class="pub-year-heading">
        <span>{{ zh_label }}</span>
        <span class="pub-year-count" data-year-count>{{ group.items | size }} 篇</span>
      </h2>

      <ol class="pub-list" role="list">
        {% for p in group.items %}
          {% assign search_blob = p.title | append: ' ' | append: p.authors | append: ' ' | append: p.venue | append: ' ' | append: p.venue_short | append: ' ' | append: p.year | downcase %}
          <li
            id="{{ p.id }}"
            class="pub-item{% if p.award != '' %} pub-item--award{% endif %}"
            data-category="{{ p.category }}"
            data-ccf="{{ p.ccf }}"
            data-award="{% if p.award != '' %}1{% else %}0{% endif %}"
            data-search="{{ search_blob | escape }}"
          >
            <div class="pub-item__header">
              <span class="pill pill--venue">{{ p.venue_short }}</span>
              {% if p.ccf == 'CCF-A' %}
                <span class="pill pill--ccfa">CCF-A</span>
              {% elsif p.ccf == 'CCF-B' %}
                <span class="pill pill--ccfb">CCF-B</span>
              {% endif %}
              {% if p.jcr == 'JCR-Q1' %}
                <span class="pill pill--jcrq1">JCR-Q1</span>
              {% endif %}
              {% if p.award != '' %}
                <span class="pill pill--award">🏆 {{ p.award }}</span>
              {% endif %}
            </div>

            <div class="pub-item__title">
              {% if p.url != '' %}
                <a href="{{ p.url }}" target="_blank" rel="noopener noreferrer">{{ p.title }}</a>
              {% elsif p.pdf != '' %}
                <a href="{{ p.pdf | relative_url }}" target="_blank" rel="noopener noreferrer">{{ p.title }}</a>
              {% else %}
                <span>{{ p.title }}</span>
              {% endif %}
            </div>

            <p class="pub-item__authors">{{ p.authors_html }}</p>
            <p class="pub-item__venue"><em>{{ p.venue }}</em>, {{ p.year }}.</p>

            <div class="pub-item__actions">
              {% if p.pdf != '' %}
                <a class="action-link" href="{{ p.pdf | relative_url }}" target="_blank" rel="noopener noreferrer">PDF</a>
              {% endif %}
              {% if p.doi != '' %}
                <a class="action-link" href="https://doi.org/{{ p.doi }}" target="_blank" rel="noopener noreferrer">DOI</a>
              {% elsif p.url != '' %}
                <a class="action-link" href="{{ p.url }}" target="_blank" rel="noopener noreferrer">連結</a>
              {% endif %}
              <button type="button" class="action-link pub-bib-toggle" aria-expanded="false">BibTeX</button>
              <button type="button" class="action-link pub-bib-copy">複製 BibTeX</button>
            </div>

            <pre class="pub-bibtex-box" hidden>{{ p.bibtex | escape }}</pre>
          </li>
        {% endfor %}
      </ol>
    </section>
  {% endfor %}
</div>

<div id="pub-empty-state" class="pub-empty-state" hidden>
  沒有符合目前篩選或搜尋條件的論文。
</div>

<script>
  (function () {
    var filterButtons = Array.prototype.slice.call(document.querySelectorAll('.pub-filter-btn'));
    var searchInput = document.getElementById('pub-search-input');
    var sections = Array.prototype.slice.call(document.querySelectorAll('.pub-year-section'));
    var yearNav = document.getElementById('pub-year-nav');
    var yearLinks = Array.prototype.slice.call(document.querySelectorAll('[data-year-link]'));
    var summary = document.getElementById('pub-result-summary');
    var emptyState = document.getElementById('pub-empty-state');
    var totalCount = document.querySelectorAll('.pub-item').length;
    var activeFilter = 'all';

    function matchesFilter(item) {
      if (activeFilter === 'all') return true;
      if (activeFilter === 'journal') return item.dataset.category === 'journal';
      if (activeFilter === 'conference') return item.dataset.category === 'conference';
      if (activeFilter === 'ccfa') return item.dataset.ccf === 'CCF-A';
      if (activeFilter === 'award') return item.dataset.award === '1';
      return true;
    }

    function applyFilters() {
      var query = (searchInput ? searchInput.value : '').trim().toLowerCase();
      var visibleTotal = 0;
      var visibleYears = {};

      sections.forEach(function (section) {
        var items = Array.prototype.slice.call(section.querySelectorAll('.pub-item'));
        var visibleInSection = 0;

        items.forEach(function (item) {
          var ok = matchesFilter(item) && (!query || (item.dataset.search || '').indexOf(query) !== -1);
          item.hidden = !ok;
          if (ok) visibleInSection += 1;
        });

        section.hidden = visibleInSection === 0;
        visibleYears[section.dataset.yearGroup] = visibleInSection > 0;
        var countNode = section.querySelector('[data-year-count]');
        if (countNode) {
          countNode.textContent = visibleInSection + ' 篇';
        }
        visibleTotal += visibleInSection;
      });

      yearLinks.forEach(function (link) {
        link.hidden = !visibleYears[link.dataset.yearLink];
      });
      if (yearNav) {
        yearNav.hidden = visibleTotal === 0;
      }

      if (summary) {
        summary.textContent = '顯示 ' + visibleTotal + ' / ' + totalCount + ' 篇論文';
      }
      if (emptyState) {
        emptyState.hidden = visibleTotal > 0;
      }
    }

    filterButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeFilter = btn.dataset.filter || 'all';
        filterButtons.forEach(function (b) {
          var isSelected = b === btn;
          b.classList.toggle('is-active', isSelected);
          b.setAttribute('aria-pressed', isSelected ? 'true' : 'false');
        });
        applyFilters();
      });
    });

    if (searchInput) {
      searchInput.addEventListener('input', applyFilters);
    }

    document.addEventListener('click', function (event) {
      var toggleBtn = event.target.closest('.pub-bib-toggle');
      if (toggleBtn) {
        var item = toggleBtn.closest('.pub-item');
        var box = item ? item.querySelector('.pub-bibtex-box') : null;
        if (box) {
          var willShow = box.hidden;
          box.hidden = !willShow;
          toggleBtn.setAttribute('aria-expanded', willShow ? 'true' : 'false');
        }
        return;
      }

      var copyBtn = event.target.closest('.pub-bib-copy');
      if (copyBtn) {
        var pubItem = copyBtn.closest('.pub-item');
        var bibBox = pubItem ? pubItem.querySelector('.pub-bibtex-box') : null;
        if (!bibBox) return;
        var text = bibBox.textContent || '';
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function () {
            var orig = copyBtn.textContent;
            copyBtn.textContent = '已複製！';
            setTimeout(function () { copyBtn.textContent = orig; }, 1400);
          });
        }
      }
    });
  })();
</script>
