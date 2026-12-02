---
permalink: /publications
redirect_from:
  - /research
  - /research/
  - /research.html
alt_url: /zh/publications
title: "Publications"
excerpt: "Peer-reviewed journal articles, conference papers, and award-winning research by Dr. Jiaxing Shen and the A2HD Lab."
author_profile: true
---

{% assign pubs = site.data.publications %}

<h1>Publications</h1>

<div class="pub-toolbar" role="region" aria-label="Publication filters">
  <div class="pub-toolbar__row">
    <div class="pub-filters" role="group" aria-label="Filter by category">
      <button type="button" class="pub-filter-btn is-active" data-filter="all" aria-pressed="true">All ({{ pubs.counts.total }})</button>
      <button type="button" class="pub-filter-btn" data-filter="journal" aria-pressed="false">Journals ({{ pubs.counts.journal }})</button>
      <button type="button" class="pub-filter-btn" data-filter="conference" aria-pressed="false">Conferences ({{ pubs.counts.conference }})</button>
      <button type="button" class="pub-filter-btn" data-filter="ccfa" aria-pressed="false">CCF-A ({{ pubs.counts.ccfa }})</button>
      <button type="button" class="pub-filter-btn" data-filter="award" aria-pressed="false">Awards ({{ pubs.counts.awards }})</button>
    </div>

    <input
      type="search"
      id="pub-search-input"
      class="pub-search"
      placeholder="Search title, author, venue, year…"
      aria-label="Search publications"
    >
  </div>

  <nav class="pub-year-nav" id="pub-year-nav" aria-label="Jump to year">
    <span>Jump to:</span>
    {% for group in pubs.groups %}
      <a href="#year-{{ group.slug }}" data-year-link="{{ group.slug }}">{{ group.label }}</a>
    {% endfor %}
  </nav>
</div>

<div class="pub-legend">
  <span><strong>Jiaxing Shen</strong> in bold · <code>*</code> indicates corresponding author or co-first author.</span>
  <span id="pub-result-summary" role="status" aria-live="polite" aria-atomic="true">Showing {{ pubs.counts.total }} of {{ pubs.counts.total }} publications</span>
</div>

<div id="pub-sections">
  {% for group in pubs.groups %}
    <section class="pub-year-section" id="year-{{ group.slug }}" data-year-group="{{ group.slug }}">
      <h2 class="pub-year-heading">
        <span>{{ group.label }}</span>
        <span class="pub-year-count" data-year-count>{{ group.items | size }} {% if group.items.size == 1 %}paper{% else %}papers{% endif %}</span>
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
                <span class="pill pill--award">{{ p.award }}</span>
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
                <a class="action-link" href="{{ p.url }}" target="_blank" rel="noopener noreferrer">Link</a>
              {% endif %}
              <button type="button" class="action-link pub-bib-toggle" aria-expanded="false">BibTeX</button>
              <button type="button" class="action-link pub-bib-copy" data-copied-label="Copied">Copy BibTeX</button>
            </div>

            <pre class="pub-bibtex-box" hidden>{{ p.bibtex | escape }}</pre>
          </li>
        {% endfor %}
      </ol>
    </section>
  {% endfor %}
</div>

<div id="pub-empty-state" class="pub-empty-state" hidden>
  No publications match the current filter and search query.
</div>

{% include publications-jsonld.html %}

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
          countNode.textContent = visibleInSection + (visibleInSection === 1 ? ' paper' : ' papers');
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
        summary.textContent = 'Showing ' + visibleTotal + ' of ' + totalCount + ' publications';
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
            copyBtn.textContent = 'Copied!';
            setTimeout(function () { copyBtn.textContent = orig; }, 1400);
          });
        }
      }
    });
  })();
</script>
