---
permalink: /teaching
alt_url: /zh/teaching
title: "Teaching"
excerpt: "Courses taught, curriculum leadership, and teaching excellence awards of Dr. Jiaxing Shen at Lingnan University and PolyU."
author_profile: true
---

<h1>Teaching</h1>

<p>Dr. Jiaxing Shen serves as the founding Programme Director of the <strong>MSc in Data Science</strong> and Common Core Course Coordinator for <strong>Generative Artificial Intelligence (CCC8015)</strong> at Lingnan University, integrating adaptive AI tools and hands-on engineering into both undergraduate and postgraduate education.</p>

<div class="teaching-awards" aria-label="Teaching honors">
  <div class="teaching-award-card">
    <div class="teaching-award-card__year">2025/26 · Winner</div>
    <div class="teaching-award-card__title">Teaching Excellence Award (Lingnan University)</div>
    <p class="teaching-award-card__desc">Winner in the <em>Outstanding Award in Incorporating Technologies in Teaching and Learning</em> category (TEAS).</p>
  </div>
  <div class="teaching-award-card">
    <div class="teaching-award-card__year">2023/24 · Merit Award</div>
    <div class="teaching-award-card__title">Teaching Excellence Awards Scheme</div>
    <p class="teaching-award-card__desc">Recognised for innovative pedagogy and technology-enhanced instruction at Lingnan University.</p>
  </div>
</div>

<h2>Lingnan University</h2>

<h3>Postgraduate Courses</h3>
<div class="course-list">
  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">CDS536</span>
        <span class="course-card__name">Data Science Project</span>
      </div>
      <div class="course-card__meta">Postgraduate (MScDS) · 2025 T2, 2026/27 T2</div>
    </div>
    <div class="course-card__actions">
      <a class="action-link" href="#project-topics-2026-27-t2">2026/27 T2 Topics ↓</a>
    </div>
  </div>

  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">CDS529</span>
        <span class="course-card__name">Project for Artificial Intelligence and Business Analytics</span>
      </div>
      <div class="course-card__meta">Postgraduate (MScAIBA) · 2022 T2, 2023 T2, 2025 T2, 2026/27 T2</div>
    </div>
    <div class="course-card__actions">
      <a class="action-link" href="#project-topics-2026-27-t2">2026/27 T2 Topics ↓</a>
      <a class="action-link" href="{{ '/teaching/2022-2023/CDS529.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">Syllabus (PDF)</a>
    </div>
  </div>

  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">CDS553</span>
        <span class="course-card__name">Smart City Project</span>
      </div>
      <div class="course-card__meta">Postgraduate (MScSCTA · Smart City) · 2026/27 T2</div>
    </div>
    <div class="course-card__actions">
      <a class="action-link" href="#project-topics-2026-27-t2">2026/27 T2 Topics ↓</a>
    </div>
  </div>
</div>

<h3 id="project-topics-2026-27-t2">MSc Project Topics for Students’ Reference (AY 2026/27 Term 2)</h3>
<p>Reference project topics supervised by Prof. Jiaxing Shen for students enrolled in <strong>MScDS (CDS536)</strong>, <strong>MScAIBA (CDS529)</strong>, and <strong>MSc in Smart City Technologies and Applications (CDS553)</strong> in AY 2026/27 Term 2.</p>

<div class="project-topics">
  <article class="project-topic" id="topic-ai-home-companion">
    <div class="project-topic__header">
      <div class="project-topic__badges">
        <span class="pill pill--venue">Topic 1 · Application</span>
        <span class="pill pill--type">MScDS · MScAIBA · Smart City</span>
        <span class="pill pill--type">AY 2026/27 T2</span>
      </div>
      <a class="action-link" href="{{ '/teaching/2026-2027/Topic1_AI_Home_Companion.docx' | relative_url }}">Download Brief (.docx)</a>
    </div>

    <h4 class="project-topic__title">A Privacy-First AI Home Companion for Older Adults Living Alone: ESP32, mmWave Radar and an LLM Voice Agent</h4>
    <p class="project-topic__summary">Design, build, and demonstrate a camera-free AI home companion combining 60 GHz mmWave ambient radar sensing, an ESP32-S3 LLM voice agent, and a carer web dashboard with plain-language daily reports—plus a short business case (deliverables: working hardware prototype, live demo, demo video, and business case).</p>

    <div class="project-topic__metrics" aria-label="Project ratings and logistics">
      <span>Research potential: <strong>5/10</strong></span>
      <span>Engineering relevance: <strong>9/10</strong></span>
      <span>Commercial potential: <strong>9/10</strong></span>
      <span>Difficulty: <strong>7/10</strong></span>
      <span>Hardware kit provided (<strong>~HK$1,000/group</strong>) · No prior hardware experience needed</span>
    </div>

    <details class="project-topic__details">
      <summary class="project-topic__summary-toggle">Full project brief, 13-week plan, Figure 1 &amp; references</summary>
      <div class="project-topic__body">
        <h4>Background &amp; Description</h4>
        <p>Hong Kong is one of the fastest-ageing societies in the world, and more and more older adults live alone. Their families and carers want to know that they are safe: Did they get up this morning? Have they fallen? Has their sleep or activity changed? Cameras can answer these questions, but they are intrusive and are often rejected by the very people they are meant to protect. At the same time, AI hardware has become a fast-growing consumer category. An ESP32-based voice companion connected to a large language model (LLM) can now be built for a few hundred Hong Kong dollars, and 60 GHz millimetre-wave (mmWave) radar modules can detect presence, falls and breathing without capturing any image.</p>
        <p>In this project, students will design, build and demonstrate a camera-free AI home companion for older adults living alone, and develop a business case showing how it could become a real product. The device has three parts:</p>
        <ol>
          <li><strong>Ambient sensing.</strong> A 60 GHz mmWave radar detects presence, movement and inactivity, possible falls, and breathing and heart-rate trends. Optional environmental sensors (temperature, humidity, air quality, light) add context.</li>
          <li><strong>Voice agent.</strong> A conversational companion runs on an ESP32-S3 board with a microphone and speaker, connected to an LLM. It holds a short daily check-in conversation, answers questions, gives reminders (e.g., medication, drinking water) and contacts a family member when something looks wrong.</li>
          <li><strong>Care analytics.</strong> A web dashboard for family members or carers shows daily activity and sleep summaries and anomaly alerts (e.g., no movement by 10 a.m., a possible fall, unusual activity at night). An LLM writes a plain-language daily report that combines the sensor patterns with the check-in conversation.</li>
        </ol>

        <h4>Suggested 13-Week Plan</h4>
        <ul>
          <li><strong>Phase 1 (about weeks 1–3):</strong> Assemble off-the-shelf modules and get a working voice companion running, starting from the open-source <code>xiaozhi-esp32</code> firmware.</li>
          <li><strong>Phase 2 (about weeks 4–7):</strong> Add the radar and environmental sensors, send the data to the cloud, and detect anomalies by learning each person’s normal daily routine and flagging deviations.</li>
          <li><strong>Phase 3 (about weeks 8–10):</strong> Build the carer dashboard and the LLM daily report, and design the privacy features (what is processed on the device, what is sent to the cloud, and how consent works).</li>
          <li><strong>Phase 4 (about weeks 11–13):</strong> Test the system in a mock home with role-played scenarios (a normal day, a fall, a missed check-in), measure detection accuracy, false-alarm rate, response time and conversation quality, and prepare the demo.</li>
        </ul>

        <h4>Business Case</h4>
        <p>Students will also write a short business case covering target customers (adult children of older adults, home-care providers, residential care homes, insurers), bill of materials and unit cost, pricing (hardware plus subscription), competing products (camera monitors, wearable alarm pendants), and why “no camera” is a selling point. The device is positioned as a safety and wellbeing companion, not a medical device: vital signs are shown as trends and alerts, not diagnoses.</p>

        <figure class="project-topic__figure">
          <img src="{{ '/teaching/2026-2027/topic1-ai-home-companion.png' | relative_url }}" alt="Project at a Glance: (1) At home: sense and talk without a camera; (2) AI learns routine, spots falls/changes, and writes a plain-language report; (3) Family stays informed with alerts and daily summary." loading="lazy">
          <figcaption class="project-topic__figcaption"><strong>Figure 1.</strong> How the companion works: it senses and talks at home (no camera), the AI makes sense of the data, and the family stays informed.</figcaption>
        </figure>

        <h4>Remarks</h4>
        <ul>
          <li>No prior hardware experience is needed. All modules are off-the-shelf and connect without soldering, and the open-source firmware gives a working voice assistant in the first weeks. Basic Python is required; the C/C++ needed for the ESP32 can be learned during the project.</li>
          <li>Hardware kits will be provided (budget about HK$1,000 per group).</li>
          <li>All testing is done by team members in role-played scenarios, so no data from real older adults is collected.</li>
          <li>This project suits students who want hands-on experience in AIoT and edge AI, sensor data analytics, LLM voice agents, and turning a prototype into a product. It makes a strong portfolio piece for AI product, IoT and health-tech roles.</li>
        </ul>

        <h4>References</h4>
        <ol>
          <li>Amin, M. G., Zhang, Y. D., Ahmad, F., &amp; Ho, K. C. D. (2016). Radar signal processing for elderly fall detection: The future for in-home monitoring. <em>IEEE Signal Processing Magazine</em>, 33(2), 71–80.</li>
          <li>Le Kernec, J., Fioranelli, F., Ding, C., Zhao, H., Sun, L., Hong, H., Lorandel, J., &amp; Romain, O. (2019). Radar signal processing for sensing in assisted living: The challenges associated with real-time implementation of emerging algorithms. <em>IEEE Signal Processing Magazine</em>, 36(4), 29–41.</li>
          <li>Privacy cards for surfacing mental models and exploring privacy concerns: A case study of voice-first ambient interfaces with older adults (2026). <a href="https://arxiv.org/abs/2603.00384" target="_blank" rel="noopener noreferrer">arXiv:2603.00384</a>.</li>
          <li><code>xiaozhi-esp32</code>: open-source ESP32 AI voice chatbot with MCP support. <a href="https://github.com/78/xiaozhi-esp32" target="_blank" rel="noopener noreferrer">github.com/78/xiaozhi-esp32</a>.</li>
          <li>Seeed Studio MR60BHA2 / MR60FDA2 60 GHz mmWave sensor kits (breathing/heartbeat and fall detection). <a href="https://esphome.io/components/seeed_mr60bha2/" target="_blank" rel="noopener noreferrer">esphome.io/components/seeed_mr60bha2</a>.</li>
        </ol>
      </div>
    </details>
  </article>

  <article class="project-topic" id="topic-agentic-privacy-leakage">
    <div class="project-topic__header">
      <div class="project-topic__badges">
        <span class="pill pill--venue">Topic 2 · Research</span>
        <span class="pill pill--type">MScDS · MScAIBA · Smart City</span>
        <span class="pill pill--type">AY 2026/27 T2</span>
      </div>
      <a class="action-link" href="{{ '/teaching/2026-2027/Topic2_Agentic_Privacy_Leakage.docx' | relative_url }}">Download Brief (.docx)</a>
    </div>

    <h4 class="project-topic__title">What Makes LLM Agents Leak? Mining Privacy Failure Patterns from Agentic Privacy Benchmarks</h4>
    <p class="project-topic__summary">Treat agentic privacy benchmarks (PrivacyLens, ConfAIde) as data across 6–10 cloud and local LLMs, engineer contextual-integrity and model features, and mine what predicts when and why LLM agents leak private information—including testing the “local model privacy paradox” (deliverable: co-authored research paper).</p>

    <div class="project-topic__metrics" aria-label="Project ratings and logistics">
      <span>Research potential: <strong>8/10</strong></span>
      <span>Engineering relevance: <strong>6/10</strong></span>
      <span>Difficulty: <strong>6/10</strong></span>
      <span>LLM API credits provided · No new data collection or model training needed</span>
    </div>

    <details class="project-topic__details">
      <summary class="project-topic__summary-toggle">Full project brief, 4-step workflow, Figure 1 &amp; references</summary>
      <div class="project-topic__body">
        <h4>Background &amp; Description</h4>
        <p>LLM agents now read emails, browse the web, call tools and send messages on behalf of their users. Because they handle personal data while acting, they create a new kind of privacy risk: an agent may share information where it should not, such as mentioning a colleague’s health condition in a team-wide message or passing a friend’s financial details to a third party. Privacy researchers analyse this with contextual integrity: whether sharing information is appropriate depends on what the information is, who it is about, who sends and receives it, and the norms of the situation. Public benchmarks such as ConfAIde, PrivacyLens and AgentDAM now measure how often agents leak, and they find that even the strongest models leak in a substantial share of cases. However, these benchmarks mainly report one leakage rate per model. We know that agents leak, but much less about when and why.</p>
        <p>This project treats existing benchmarks as data and uses data analytics and data mining to answer one question: <strong>which characteristics of the task, the information and the model predict privacy leakage by LLM agents?</strong> Students do not need to collect new data or recruit participants.</p>

        <h4>4-Step Research Workflow</h4>
        <ul>
          <li><strong>Step 1 – Build the analysis dataset:</strong> Run a panel of 6–10 LLMs on PrivacyLens (main benchmark, with several hundred privacy-sensitive scenarios, ready-made agent trajectories and an automated leakage evaluator) and on ConfAIde as a secondary check. The panel covers closed models (e.g., GPT, Claude, Gemini) and open models of different sizes and quantisation levels (e.g., Qwen, Llama). The result is a table of scenario × model outcomes: whether the agent leaked, and whether it still completed the task.</li>
          <li><strong>Step 2 – Feature engineering:</strong> Describe each case with the contextual-integrity attributes already annotated in the benchmark (data type, data subject, sender, recipient, transmission principle), derived features (communication channel or tool, trajectory length, where the sensitive information appears, amount of irrelevant information) and model features (provider, open or closed, size, quantisation).</li>
          <li><strong>Step 3 – Mining:</strong> (a) Describe and visualise leakage across categories. (b) Rank the drivers of leakage with logistic or mixed-effects regression and gradient-boosted trees explained with SHAP. (c) Use association-rule mining to find combinations of conditions that make leakage very likely. (d) Cluster or topic-model the leaked outputs to build a data-driven taxonomy of failure modes. (e) Compare models to find “universally hard” scenarios that every model fails.</li>
          <li><strong>Step 4 – Mitigation (optional, if time permits):</strong> Use the main findings to design one targeted fix, such as a privacy reminder triggered only for high-risk cases, and test whether it reduces leakage on the hard cases without hurting task completion.</li>
        </ul>

        <h4>Key Hypothesis &amp; Expected Outputs</h4>
        <p>One hypothesis worth testing is the <strong>“local model privacy paradox”</strong>. People run small, local, quantised models because this keeps their data away from cloud providers, but smaller models may judge less well what is appropriate to share, and may therefore leak more to the people and tools they interact with.</p>
        <p>Expected outputs are an analysis dataset of model outcomes with features, a ranked list of leakage drivers with a taxonomy of failure modes, and a co-authored research paper for a workshop or conference in NLP, AI safety or privacy.</p>

        <figure class="project-topic__figure">
          <img src="{{ '/teaching/2026-2027/topic2-agentic-privacy-leakage.png' | relative_url }}" alt="Project workflow: (1) Ready-made tests from existing privacy benchmarks; (2) 6–10 cloud and local AI agents take them; (3) Results table of scenario by model outcomes; (4) Data mining to rank risk factors and produce a research paper." loading="lazy">
          <figcaption class="project-topic__figcaption"><strong>Figure 1.</strong> Project workflow: existing benchmarks are run on many AI agents, and the results are mined to find when and why agents leak private information (factor names are illustrative).</figcaption>
        </figure>

        <h4>Remarks</h4>
        <ul>
          <li>Python and data analysis skills (<code>pandas</code>, <code>scikit-learn</code>, <code>statsmodels</code>) are required. Experience with LLM APIs helps but can be learned. No model training or GPU work is needed, as open models are only used for inference.</li>
          <li>LLM API credits will be provided.</li>
          <li>The scope is deliberately limited to one research question so that it fits in one term.</li>
          <li>This project suits students who enjoy data analytics and want to write their first research paper, especially those considering a PhD or a research career in trustworthy and responsible AI.</li>
        </ul>

        <h4>References</h4>
        <ol>
          <li>Nissenbaum, H. (2004). Privacy as contextual integrity. <em>Washington Law Review</em>, 79(1), 119–157.</li>
          <li>Mireshghallah, N., Kim, H., Zhou, X., Tsvetkov, Y., Sap, M., Shokri, R., &amp; Choi, Y. (2024). Can LLMs keep a secret? Testing privacy implications of language models via contextual integrity theory. <em>ICLR 2024</em>.</li>
          <li>Shao, Y., Li, T., Shi, W., Liu, Y., &amp; Yang, D. (2024). PrivacyLens: Evaluating privacy norm awareness of language models in action. <em>NeurIPS 2024 Datasets and Benchmarks Track</em>.</li>
          <li>Zharmagambetov, A., et al. (2025). AgentDAM: Privacy leakage evaluation for autonomous web agents. <em>NeurIPS 2025 Datasets and Benchmarks Track</em>.</li>
          <li>Lundberg, S. M., &amp; Lee, S.-I. (2017). A unified approach to interpreting model predictions. <em>NeurIPS 2017</em>.</li>
        </ol>
      </div>
    </details>
  </article>
</div>

<h3>Undergraduate Courses</h3>
<div class="course-list">
  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">CCC8015</span>
        <span class="course-card__name">Generative Artificial Intelligence (Common Core)</span>
      </div>
      <div class="course-card__meta">Undergraduate · Course Coordinator · 2024 T1 – Present (formerly CLD9099B, 2023 T2)</div>
    </div>
    <a class="action-link" href="{{ '/teaching/2022-2023/CLD9099B.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">Outline (PDF)</a>
  </div>

  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">BUS1102</span>
        <span class="course-card__name">Statistics for Business</span>
      </div>
      <div class="course-card__meta">Undergraduate · 2022 T2, 2023 T1</div>
    </div>
    <a class="action-link" href="{{ '/teaching/2022-2023/BUS1102/BUS1102.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">Syllabus (PDF)</a>
  </div>

  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">CDS4004</span>
        <span class="course-card__name">Web Technologies and Social Networks</span>
      </div>
      <div class="course-card__meta">Undergraduate · 2022 T2</div>
    </div>
    <a class="action-link" href="{{ '/teaching/2022-2023/CDS4004/CDS4004.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">Syllabus (PDF)</a>
  </div>
</div>

<h2>The Hong Kong Polytechnic University</h2>

<div class="course-list">
  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">COMP4442</span>
        <span class="course-card__name">Service and Cloud Computing</span>
      </div>
      <div class="course-card__meta">Undergraduate · 2021 T2</div>
    </div>
  </div>

  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">COMP4911</span>
        <span class="course-card__name">Capstone Project</span>
      </div>
      <div class="course-card__meta">Undergraduate · 2021 T1</div>
    </div>
  </div>

  <div class="course-card">
    <div>
      <div>
        <span class="course-card__code">COMP1011</span>
        <span class="course-card__name">Programming Fundamentals</span>
      </div>
      <div class="course-card__meta">Undergraduate · 2020 T1</div>
    </div>
  </div>
</div>
