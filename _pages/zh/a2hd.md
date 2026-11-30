---
permalink: /zh/a2hd
alt_url: /a2hd
lang: zh-Hant
title: "智動實驗室（A2HD Lab）"
excerpt: "香港嶺南大學智動實驗室（A2HD Lab）專注於以人為本的人工智能、模型適配、垂域任務驗證及隱私與可信系統研究。"
author_profile: true
---

<link rel="stylesheet" href="{{ '/assets/css/a2hd.css' | relative_url }}">

<div class="a2hd-overview">
  <header class="a2hd-intro">
    <div class="a2hd-intro-heading">
      <h1>智動實驗室 <span lang="en">Adaptive AI &amp; Human Dynamics Lab</span></h1>
      <img src="{{ '/images/a2hd%20logo.png' | relative_url }}" alt="智動實驗室標誌" width="720" height="263">
    </div>
    <p>我們在香港嶺南大學從事以人為本的人工智能研究，將機器學習與人類行為、互動及決策規律相結合。<a href="{{ '/zh/rpgadmission' | relative_url }}">加入實驗室</a>。</p>
  </header>

  {% include a2hd-research-map-zh.html %}

  <section class="a2hd-directions" aria-labelledby="research-directions">
    <h2 id="research-directions">研究方向</h2>

    <div class="a2hd-direction" id="human-dynamics" tabindex="-1">
      <h3>
        <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-users"></i></span>
        理解人類動態
      </h3>
      <p>人類的行為與需求如何隨情境變化？我們分析語音、移動軌跡與互動模式等多維信號，對個體與群體行為進行建模，辨別跨場景的共性規律與情境依賴特徵，讓智能服務能在合適時機提供適切支援。</p>
    </div>

    <div class="a2hd-direction" id="adaptive-intelligence" tabindex="-1">
      <h3>
        <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-sliders-h"></i></span>
        模型適配
      </h3>
      <p>我們設計能因應不同用戶、任務與計算資源條件動態調整的人工智能系統，探索如何定制模型回覆、檢索相關證據，並依任務難度靈活分配推理算力，在回覆質素、延遲與計算成本之間取得最優平衡。</p>
    </div>

    <div class="a2hd-direction" id="domain-specific-evaluation" tabindex="-1">
      <h3>
        <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-clipboard-check"></i></span>
        垂域任務驗證
      </h3>
      <p>我們與領域專家深度合作，將真實業務流程與安全約束轉化為系統化評測基準，檢驗人工智能在常規及長尾疑難案例中的表現與潛在失效風險，為合作夥伴提供部署前的可靠實證依據。</p>
    </div>

    <div class="a2hd-direction" id="privacy-and-trust" tabindex="-1">
      <h3>
        <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-shield-alt"></i></span>
        隱私與可信
      </h3>
      <p>我們研究人工智能系統可能記憶或洩露的個人資訊、模型版權溯源機制以及對不同群體的公平性影響，並設計與評估相應的防護方案，協助機構在私隱保護與系統效能之間作出合適取捨。</p>
    </div>

    <p class="a2hd-more">歡迎進一步瀏覽我們的<a href="{{ '/zh/projects' | relative_url }}">科研項目</a>與<a href="{{ '/zh/publications' | relative_url }}">完整論文列表</a>。</p>
  </section>
</div>

<h2>代表性系統與基準</h2>

<div class="a2hd-systems">
  <div class="a2hd-system-card">
    <div class="a2hd-system-card__head">
      <a class="a2hd-system-card__name" href="{{ '/pdf/2026/wangchatbot.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">IDShield</a>
      <span class="pill pill--award">日內瓦及香港金獎</span>
    </div>
    <p class="a2hd-system-card__desc">面向未登錄人機大模型對話的行為指紋識別與私隱風險審計系統（WWW 2026）。</p>
  </div>

  <div class="a2hd-system-card">
    <div class="a2hd-system-card__head">
      <a class="a2hd-system-card__name" href="{{ '/pdf/2026/zuo2026autorepairbench.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">AutoRepairBench</a>
      <span class="pill pill--venue">CIKM '26</span>
    </div>
    <p class="a2hd-system-card__desc">面向長尾、安全攸關真實工業案例的汽車故障維修推理評測基準。</p>
  </div>

  <div class="a2hd-system-card">
    <div class="a2hd-system-card__head">
      <a class="a2hd-system-card__name" href="https://doi.org/10.1007/978-981-92-7735-3_27" target="_blank" rel="noopener noreferrer">LLM4Rail</a>
      <span class="pill pill--award">最佳論文獎</span>
    </div>
    <p class="a2hd-system-card__desc">結合領域約束與個人化出行輔助的大模型增強智慧鐵路服務平台（ADMA 2026）。</p>
  </div>

  <div class="a2hd-system-card">
    <div class="a2hd-system-card__head">
      <a class="a2hd-system-card__name" href="https://aclanthology.org/2026.findings-emnlp.795/" target="_blank" rel="noopener noreferrer">PeLA</a>
      <span class="pill pill--venue">EMNLP '26</span>
    </div>
    <p class="a2hd-system-card__desc">基於提示增強 Logit 適配的大語言模型輕量級可遷移人格引導方法。</p>
  </div>

  <div class="a2hd-system-card">
    <div class="a2hd-system-card__head">
      <a class="a2hd-system-card__name" href="https://doi.org/10.1007/978-981-92-6913-6_21" target="_blank" rel="noopener noreferrer">PDB-Dialogue</a>
      <span class="pill pill--venue">BESC '26</span>
    </div>
    <p class="a2hd-system-card__desc">面向多輪對話人格識別任務的可擴展評測基準。</p>
  </div>

  <div class="a2hd-system-card">
    <div class="a2hd-system-card__head">
      <a class="a2hd-system-card__name" href="{{ '/pdf/2026/lipreconfig.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">PreConfig</a>
      <span class="pill pill--venue">IEEE TCCN '26</span>
    </div>
    <p class="a2hd-system-card__desc">用於自動化、可靠網絡配置生成的統一語言模型框架。</p>
  </div>
</div>

<div class="section-header-row">
  <h2>團隊成員</h2>
  <a class="section-header-row__link" href="{{ '/zh/rpgadmission' | relative_url }}">招生與職位 →</a>
</div>

{% assign roster = site.data.a2hd_members %}

<h3 class="member-group-title">教師與負責人</h3>
<ul class="member-grid" role="list">
  {% for person in roster.director %}
    <li class="member-card member-card--lead">
      <span class="member-avatar" aria-hidden="true">{{ person.initials }}</span>
      <div class="member-info">
        <div class="member-name"><a href="{{ person.url_zh | default: person.url | relative_url }}">{{ person.name_zh | default: person.name }}</a></div>
        <div class="member-meta">{{ person.role_zh | default: person.role }}</div>
      </div>
    </li>
  {% endfor %}
  {% for person in roster.faculty %}
    <li class="member-card member-card--lead">
      <span class="member-avatar" aria-hidden="true">{{ person.initials }}</span>
      <div class="member-info">
        <div class="member-name">
          {% if person.url %}<a href="{{ person.url }}" target="_blank" rel="noopener noreferrer">{{ person.name_zh | default: person.name }}</a>{% else %}{{ person.name_zh | default: person.name }}{% endif %}
        </div>
        <div class="member-meta">{{ person.role_zh | default: person.role }}</div>
      </div>
    </li>
  {% endfor %}
</ul>

<h3 class="member-group-title">博士研究生</h3>
<ul class="member-grid" role="list">
  {% for person in roster.phd %}
    <li class="member-card">
      <span class="member-avatar" aria-hidden="true">{{ person.initials }}</span>
      <div class="member-info">
        <div class="member-name">{{ person.name_zh | default: person.name }}</div>
        <div class="member-meta">{{ person.role_zh | default: person.role }}</div>
      </div>
    </li>
  {% endfor %}
</ul>

<h3 class="member-group-title">本科研究員</h3>
<ul class="member-grid" role="list">
  {% for person in roster.ug %}
    <li class="member-card">
      <span class="member-avatar" aria-hidden="true">{{ person.initials }}</span>
      <div class="member-info">
        <div class="member-name">{{ person.name_zh | default: person.name }}</div>
        <div class="member-meta">{{ person.role_zh | default: person.role }}</div>
      </div>
    </li>
  {% endfor %}
</ul>

<h3 class="member-group-title">校友與訪問合作者</h3>
<ul class="member-grid" role="list">
  {% for person in roster.alumni %}
    <li class="member-card">
      <span class="member-avatar" aria-hidden="true">{{ person.initials }}</span>
      <div class="member-info">
        <div class="member-name">
          {% if person.url %}<a href="{{ person.url }}" target="_blank" rel="noopener noreferrer">{{ person.name_zh | default: person.name }}</a>{% else %}{{ person.name_zh | default: person.name }}{% endif %}
        </div>
        <div class="member-meta">{{ person.role_zh | default: person.role }}</div>
      </div>
    </li>
  {% endfor %}
</ul>

<div class="recruit-banner">
  <p class="recruit-banner__text">
    <strong>誠聘英才：</strong>博士研究生（{{ site.data.a2hd_recruitment.phd_opening_zh }}），同時歡迎博士後研究員諮詢申請。
  </p>
  <a class="recruit-banner__cta" href="{{ '/zh/rpgadmission' | relative_url }}">申請方式 →</a>
</div>

<section class="support-section">
  <h2>鳴謝</h2>
  <p>謹此鳴謝香港研究資助局（RGC）、大學教育資助委員會（UGC）、蘇港澳高校合作聯盟（JHMUA）、香港嶺南大學、香港理工大學及雲伽對本實驗室研究的大力支持。</p>

  <div class="support-logos" aria-label="資助與合作機構">
    <img src="{{ '/images/ugc.png' | relative_url }}" alt="UGC" loading="lazy">
    <img src="{{ '/images/rgc.png' | relative_url }}" alt="RGC" loading="lazy">
    <img src="{{ '/images/jhmua.png' | relative_url }}" alt="JHMUA" loading="lazy">
    <img src="{{ '/images/ln.png' | relative_url }}" alt="香港嶺南大學" loading="lazy">
    <img src="{{ '/images/polyu.png' | relative_url }}" alt="香港理工大學" loading="lazy">
    <img class="support-logo-tall" src="{{ '/images/yjzn.png' | relative_url }}" alt="雲伽" loading="lazy">
  </div>
</section>
