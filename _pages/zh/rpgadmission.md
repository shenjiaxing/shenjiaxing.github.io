---
permalink: /zh/rpgadmission
alt_url: /rpgadmission
lang: zh-Hant
title: "加入智動實驗室（A2HD Lab）"
excerpt: "香港嶺南大學智動實驗室誠招以人為本人工智能、大語言模型與可信系統方向的博士研究生及博士後研究員。"
author_profile: true
---

{% assign lab_url = '/zh/a2hd' | relative_url %}
{% assign recruitment = site.data.a2hd_recruitment %}
{% assign phd_subject = 'RPG Application – Your Name – Research Area' %}
{% assign phd_subject_encoded = phd_subject | url_encode | replace: '+', '%20' %}

<link rel="stylesheet" href="{{ '/assets/css/a2hd.css' | relative_url }}?v={{ site.time | date: '%s' }}">
<link rel="stylesheet" href="{{ '/assets/css/rpgadmission.css' | relative_url }}?v={{ site.time | date: '%s' }}">

<div class="a2hd-overview recruitment">
  <header class="a2hd-intro">
    <div class="a2hd-intro-heading">
      <h1>{{ page.title }}</h1>
      <img src="{{ '/images/a2hd%20logo.png' | relative_url }}" alt="智動實驗室標誌" width="720" height="263">
    </div>
    <p>在香港嶺南大學<a href="{{ lab_url }}">智動實驗室（A2HD Lab）</a>，我們研究人類行為規律，並構建能在真實環境中回應人類需求的自適應人工智能系統。</p>
  </header>

  <nav class="recruitment-grid recruitment-opportunities" aria-label="招生與職位">
    <a class="recruitment-card recruitment-opportunity" href="#phd-opportunities">
      <span class="recruitment-role">
        <span>博士研究生招生</span>
        <span aria-hidden="true">↓</span>
      </span>
      <span>{{ recruitment.phd_opening_zh }}</span>
    </a>
    <a class="recruitment-card recruitment-opportunity" href="#postdoc-opportunities">
      <span class="recruitment-role">
        <span>博士後研究員</span>
        <span aria-hidden="true">↓</span>
      </span>
      <span>歡迎來信諮詢最新名額</span>
    </a>
  </nav>

  <section class="recruitment-section" aria-labelledby="research-directions">
    <h2 id="research-directions">研究方向</h2>
    <ul class="recruitment-grid" role="list">
      <li class="recruitment-card recruitment-direction">
        <h3>
          <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-users"></i></span>
          <a href="{{ lab_url }}#human-dynamics">理解人類動態</a>
        </h3>
        <p>透過語音、行為軌跡與互動信號，建模人類行為與需求在不同情境下的動態變化。</p>
      </li>
      <li class="recruitment-card recruitment-direction">
        <h3>
          <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-sliders-h"></i></span>
          <a href="{{ lab_url }}#adaptive-intelligence">模型適配</a>
        </h3>
        <p>構建能適應用戶、任務與算力約束的人工智能系統，探索大語言模型如何動態檢索知識並自適應分配推理算力。</p>
      </li>
      <li class="recruitment-card recruitment-direction">
        <h3>
          <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-clipboard-check"></i></span>
          <a href="{{ lab_url }}#domain-specific-evaluation">垂域任務驗證</a>
        </h3>
        <p>與領域專家合作，在教育、智慧出行與智能服務等真實場景中評測人工智能對常規與長尾疑難任務的處理能力。</p>
      </li>
      <li class="recruitment-card recruitment-direction">
        <h3>
          <span class="a2hd-panel-marker" aria-hidden="true"><i class="fas fa-shield-alt"></i></span>
          <a href="{{ lab_url }}#privacy-and-trust">隱私與可信</a>
        </h3>
        <p>設計並驗證個人私隱保護機制、模型溯源水印與公平性評估方法，提升智能系統的可信度。</p>
      </li>
    </ul>
  </section>

  <section class="recruitment-section" aria-labelledby="why-a2hd">
    <h2 id="why-a2hd">為何選擇智動實驗室？</h2>
    <p id="what-you-can-expect">你將在香港嶺南大學數據科學學院獲得緊密的一對一學術指導，並享有充足的高效能算力資源——包括至少八張 94 GB 顯存的 NVIDIA H100 NVL GPU——以及來自政府資助與產業合作項目的真實數據集。你可以自主探索感興趣的研究問題，將想法推向國際頂尖期刊與會議發表。</p>
    <p id="selected-strengths">團隊成果持續發表於 AAAI、ICML、KDD、The Web Conference（WWW）、Findings of EMNLP、ACM TOIS、IEEE TMC、IEEE TKDE、IEEE TON 及 IEEE INFOCOM 等頂尖學術平台，並獲 IEEE INFOCOM、IEEE ICNP 與 ADMA 最佳論文獎，以及日內瓦與香港國際發明展金獎。實驗室過往成員已前往電子科技大學（教授）、香港科技大學（博士）及香港大學（博士）等知名高校發展。歡迎瀏覽我們的<a href="{{ '/zh/projects' | relative_url }}">科研項目</a>與<a href="{{ '/zh/publications' | relative_url }}">論文發表</a>。</p>
  </section>

  <section class="recruitment-section" aria-labelledby="phd-opportunities">
    <h2 id="phd-opportunities" tabindex="-1">博士研究生招生</h2>
    <p id="a-good-fit-for-this-position">我們歡迎熱愛構建真實系統、善於將機器學習與人類真實需求結合，並能從想法設計一路貫徹至實驗評測與論文撰寫的申請者。</p>

    <h3 id="what-we-look-for">申請條件</h3>
    <ul>
      <li>具備計算機科學、數據科學、人工智能、統計學或相關領域的紮實本科或碩士背景。</li>
      <li>擁有扎實的程式設計能力與技術方案實現經驗。</li>
      <li>透過畢業論文、學術發表、研究實習、競賽或大型項目展現科研潛力。</li>
      <li>具備持續鑽研的內驅力及良好的英文讀寫與溝通能力。</li>
    </ul>

    <div class="recruitment-card recruitment-application">
      <h3 id="how-to-apply">申請方式</h3>
      <p>請將以下申請材料電郵至沈家星博士：<a href="mailto:{{ site.author.email }}?subject={{ phd_subject_encoded }}">{{ site.author.email }}</a>。</p>
      <ol>
        <li>個人簡歷（CV），重點列出相關課程、研究經歷及技術技能。</li>
        <li>各學位階段的完整成績單（如有年級排名請一併註明）。</li>
        <li>一頁研究陳述，說明你希望探索的研究問題及其與實驗室方向的契合點。</li>
        <li>代表性論文、學位論文章節或寫作樣本（如有）。</li>
      </ol>
      <p>建議郵件標題使用 <strong>{{ phd_subject }}</strong>，並在正文中簡述希望加入 A2HD 實驗室的原因。</p>
      <p>合適的申請者將獲邀面談交流研究方向。正式入學申請請參閱香港嶺南大學<a href="https://www.ln.edu.hk/rpg/admission/requirement/admission-criteria-and-requirements" target="_blank" rel="noopener noreferrer">入學資格與英語要求</a>及<a href="https://www.ln.edu.hk/rpg/admission/application-for-admission" target="_blank" rel="noopener noreferrer">申請途徑與截止日期</a>。</p>
    </div>
  </section>

  <section class="recruitment-section" aria-labelledby="postdoc-opportunities">
    <h2 id="postdoc-opportunities" tabindex="-1">博士後研究員</h2>
    <p>博士後研究員可專注於獨立及合作科研與高水平論文發表，行政事務負擔極低。</p>
    <ul>
      <li><strong>算力支援：</strong>配備高效能計算集群，包括至少八張 94 GB 顯存的 NVIDIA H100 NVL GPU。</li>
      <li><strong>數據資源：</strong>涵蓋智慧交通出行數據集、汽車維修預測性維護數據及跨學科合作數據集。</li>
      <li><strong>薪酬待遇：</strong>按資歷與研究經驗提供具國際競爭力的薪酬。</li>
    </ul>
    <p>歡迎<a href="mailto:{{ site.author.email }}?subject=Postdoctoral%20Enquiry">電郵聯絡沈家星博士</a>洽談當前名額與合作方向。</p>
  </section>

  <section class="recruitment-section" aria-labelledby="recruitment-faq">
    <h2 id="recruitment-faq">常見問題</h2>
    <dl class="recruitment-faq">
      <div class="recruitment-faq__item">
        <dt>沈家星博士目前是否招收博士生與博士後？</dt>
        <dd>是的。香港嶺南大學智動實驗室（A2HD Lab）目前{{ recruitment.phd_opening_zh }}，並全年歡迎博士後研究員來信諮詢合作。</dd>
      </div>
      <div class="recruitment-faq__item">
        <dt>智動實驗室主要研究哪些方向？</dt>
        <dd>實驗室圍繞以人為本的人工智能展開四大方向：理解人類動態（行為、語音與人格建模）、模型適配（個性化與自適應推理大語言模型）、垂域任務驗證（教育、智慧出行與工業診斷評測）及隱私與可信（對話溯源、機器遺忘、模型水印與公平性）。</dd>
      </div>
      <div class="recruitment-faq__item">
        <dt>實驗室提供哪些算力與數據資源？</dt>
        <dd>團隊成員可使用高效能計算集群，包括至少八張 94 GB 顯存的 NVIDIA H100 NVL GPU，以及來自 RGC、UGC 與產業合作項目的真實交通出行、汽車維修診斷及跨學科數據集。</dd>
      </div>
      <div class="recruitment-faq__item">
        <dt>申請博士或博士後需要提交哪些材料？</dt>
        <dd>請電郵至 {{ site.author.email }}（博士申請建議標題「{{ phd_subject }}」，博士後請註明「Postdoctoral Enquiry」），附上個人簡歷（CV）、完整學位成績單、一頁研究陳述（說明與實驗室方向的契合點）及代表性論文或寫作樣本（如有）。</dd>
      </div>
    </dl>
  </section>
</div>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "inLanguage": "zh-Hant",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "沈家星博士目前是否招收博士生與博士後？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": {{ "是的。香港嶺南大學智動實驗室（A2HD Lab）目前" | append: recruitment.phd_opening_zh | append: "，並全年歡迎博士後研究員來信諮詢合作。" | jsonify }}
      }
    },
    {
      "@type": "Question",
      "name": "智動實驗室主要研究哪些方向？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "實驗室圍繞以人為本的人工智能展開四大方向：理解人類動態（行為、語音與人格建模）、模型適配（個性化與自適應推理大語言模型）、垂域任務驗證（教育、智慧出行與工業診斷評測）及隱私與可信（對話溯源、機器遺忘、模型水印與公平性）。"
      }
    },
    {
      "@type": "Question",
      "name": "實驗室提供哪些算力與數據資源？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "團隊成員可使用高效能計算集群，包括至少八張 94 GB 顯存的 NVIDIA H100 NVL GPU，以及來自 RGC、UGC 與產業合作項目的真實交通出行、汽車維修診斷及跨學科數據集。"
      }
    },
    {
      "@type": "Question",
      "name": "申請博士或博士後需要提交哪些材料？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": {{ "請電郵至 " | append: site.author.email | append: "（博士申請建議標題「" | append: phd_subject | append: "」，博士後請註明「Postdoctoral Enquiry」），附上個人簡歷（CV）、完整學位成績單、一頁研究陳述（說明與實驗室方向的契合點）及代表性論文或寫作樣本（如有）。" | jsonify }}
      }
    }
  ]
}
</script>
