---
permalink: /cv/
title: "Curriculum Vitae"
excerpt: "Curriculum Vitae (English / 中文) - Zihao Xuan"
author_profile: true
---

<div class="cv-toolbar">
  <h1 class="cv-toolbar__title">
    <span class="lang-en">Curriculum Vitae</span>
    <span class="lang-zh">个人简历</span>
  </h1>
  <div class="cv-toolbar__controls">
    <a class="cv-download-btn" href="{{ '/files/Zihao_Xuan_CV_ZH.pdf' | relative_url }}" download="Zihao_Xuan_CV_ZH.pdf">
      <i class="fas fa-file-pdf" aria-hidden="true"></i>
      <span class="lang-en">Download CV (PDF, ZH)</span>
      <span class="lang-zh">下载学术简历 (PDF)</span>
    </a>
    <button type="button" class="cv-print-btn" onclick="window.print()">
      <i class="fas fa-print" aria-hidden="true"></i>
      <span class="lang-en">Print Page</span>
      <span class="lang-zh">打印当前页</span>
    </button>
  </div>
</div>

<!-- ======================= ENGLISH CV ======================= -->
<div id="cv-en" class="cv-pane lang-en" lang="en">
  <div class="cv-header-card">
    <div class="cv-header-card__name">Zihao Xuan, Ph.D.</div>
    <p class="cv-header-card__meta">
      Postdoctoral Fellow, AI Chip Center for Emerging Smart Systems (ACCESS), HKUST<br>
      Email: <a href="mailto:zihaoxuan@ust.hk">zihaoxuan@ust.hk</a> &middot;
      <a href="https://scholar.google.com/citations?user=v9wNPcgAAAAJ" target="_blank" rel="noopener noreferrer">Google Scholar</a> &middot;
      <a href="https://orcid.org/0000-0002-4573-4556" target="_blank" rel="noopener noreferrer">ORCID</a> &middot;
      <a href="https://github.com/ZihaoXuan" target="_blank" rel="noopener noreferrer">GitHub</a>
    </p>
  </div>

  <h2 class="section-heading">Biography</h2>
  <p>I am currently a Postdoctoral Fellow at the AI Chip Center for Emerging Smart Systems (ACCESS), The Hong Kong University of Science and Technology (HKUST), under the leadership of Prof. Kwang-Ting Cheng, working with Dr. Xiao Huo and Prof. Fengbin Tu. I received my Ph.D. in Circuits and Systems from the University of Science and Technology of China (USTC) in 2023 under the supervision of Prof. Yi Kang, and my B.S. in Electronic Packaging Technology from Xidian University (XDU) in 2017 (Rank 1/33).</p>
  <p>My research targets efficient AI computing systems through cross-layer <strong>Algorithm&ndash;Circuit&ndash;Architecture&ndash;Chip</strong> co-optimization, spanning neural network hardware accelerators, computing-in-memory (CIM) macros, and emerging device-driven intelligent circuits. I have published over 20 papers in leading international conferences and journals including DAC, CICC, ICLR, ICML, IEEE TCAD, IEEE TCAS-II, and IEEE TVLSI, and serve as a Guest Editor for <em>Electronics</em> and regular reviewer for IEEE Transactions and top interdisciplinary journals.</p>

  <h2 class="section-heading">Education &amp; Experience</h2>
  <ul class="cv-list">
    <li class="cv-item">
      <span class="cv-date">2023.10 – 2027.03</span>
      <span class="cv-body">
        <span class="cv-role">Postdoctoral Fellow</span>, <span class="cv-org">AI Chip Center for Emerging Smart Systems (ACCESS), HKUST, Hong Kong</span>
        <span class="cv-detail">Led by Prof. Kwang-Ting Cheng &middot; Working with Dr. Xiao Huo &amp; Prof. Fengbin Tu &middot; Focus: LLM inference accelerators, digital CIM architectures, hardware-software co-design.</span>
      </span>
    </li>
    <li class="cv-item">
      <span class="cv-date">2023.06 – 2023.10</span>
      <span class="cv-body">
        <span class="cv-role">Senior Engineer</span>, <span class="cv-org">ChangXin Memory Technologies (CXMT)</span>
        <span class="cv-detail">Focus: DRAM data path design.</span>
      </span>
    </li>
    <li class="cv-item">
      <span class="cv-date">2017.09 – 2023.06</span>
      <span class="cv-body">
        <span class="cv-role">Ph.D. in Circuits and Systems</span>, <span class="cv-org">University of Science and Technology of China (USTC), Hefei, China</span>
        <span class="cv-detail">Advisor: Prof. Yi Kang &middot; Dissertation: <em>Computing-in-Memory Circuits and Systems for Edge Neural Network Accelerators</em>.</span>
      </span>
    </li>
    <li class="cv-item">
      <span class="cv-date">2013.09 – 2017.06</span>
      <span class="cv-body">
        <span class="cv-role">B.S. in Electronic Packaging Technology</span>, <span class="cv-org">Xidian University (XDU), Xi'an, China</span> <span class="cv-note">GPA: 3.6/4.0 &middot; Rank: 1/33</span>
      </span>
    </li>
  </ul>

  <h2 class="section-heading">Research Interests</h2>
  <div class="research-grid">
    <div class="research-card">
      <div class="research-card__title">AI Accelerators &amp; Computer Architecture</div>
      <p class="research-card__desc">Dedicated dataflows, operator fusion, on-chip interconnects, and memory hierarchy optimization for Transformers, LLMs, and DNNs.</p>
    </div>
    <div class="research-card">
      <div class="research-card__title">Digital / Analog / Mixed-Signal CIM</div>
      <p class="research-card__desc">High-efficiency SRAM and ReRAM MAC arrays supporting ADC-free readout, charge-domain compute, and hybrid-precision architectures.</p>
    </div>
    <div class="research-card">
      <div class="research-card__title">Hardware-Software Co-Design</div>
      <p class="research-card__desc">Model compression, structured N:M sparsity, quantization, and hardware mapping for performance, energy/area efficiency, and security.</p>
    </div>
    <div class="research-card">
      <div class="research-card__title">Emerging Devices &amp; Intelligent Circuits</div>
      <p class="research-card__desc">ReRAM, 2D van der Waals heterostructures, and ion/electrolyte-gated transistors for CIM and neuromorphic computing.</p>
    </div>
  </div>

  <h2 class="section-heading">Engineering &amp; Chip Tape-Out Projects</h2>
  <div class="cv-project">
    <div class="cv-project__header">
      <div class="cv-project__title">Operator Fusion-Driven CIM Architecture &amp; Agile Hardware Development</div>
      <span class="cv-project__date">2025 – Present</span>
    </div>
    <ul class="cv-project__points">
      <li><strong>Operator Analysis:</strong> Developed a module to deconstruct computation graphs and extract data dependencies for CIM operator fusion and scheduling.</li>
      <li><strong>Reconfigurable DCIM:</strong> Designed a dynamic Digital-CIM architecture with programmable interconnects enabling real-time adaptation across Conv, GEMM, and non-linear operators.</li>
      <li><strong>DCIM Compiler Tool:</strong> Built an automated generator producing optimized DCIM macro circuits and physical layouts tailored to design specifications.</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__header">
      <div class="cv-project__title">High Energy-Efficiency SRAM-Based Digital CIM Accelerator Chip Design</div>
      <span class="cv-project__date">2024 – 2025</span>
    </div>
    <ul class="cv-project__points">
      <li><strong>Digital CIM Circuit &amp; Verification:</strong> Designed SRAM Digital-CIM macros, performed full-custom layout drawing and post-layout simulations (Post-Sim) for timing and functional sign-off.</li>
      <li><strong>Architecture &amp; RTL:</strong> Conducted end-to-end AI accelerator architecture design and Verilog/SystemVerilog RTL development with a workload-balanced pipelined attention dataflow.</li>
      <li><strong>Tape-Out &amp; Silicon Validation:</strong> Completed chip tape-out and lab silicon testing, achieving <strong>30.4 TOPS/W</strong> peak energy efficiency and <strong>0.9 TOPS/mm&sup2;</strong> compute density.</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__header">
      <div class="cv-project__title">LLM Inference Accelerator SoC Development</div>
      <span class="cv-project__date">2023 – 2024</span>
    </div>
    <ul class="cv-project__points">
      <li><strong>Architecture Modeling:</strong> Developed SystemC/C++ cycle-accurate simulators to evaluate system bottlenecks and quantify SRAM and bandwidth requirements at Llama-8B scale.</li>
      <li><strong>Operator Optimization:</strong> Re-architected the Softmax unit with Online Softmax to cut memory access and designed high-throughput INT8 Tensor Cores.</li>
      <li><strong>RTL &amp; PPA:</strong> Implemented and refactored critical compute modules in Verilog/SystemVerilog targeting timing closure and area/power trade-offs.</li>
    </ul>
  </div>

  <h2 class="section-heading">Research Experience</h2>
  <div class="cv-project">
    <div class="cv-project__title">1. Reconfigurable AI Accelerator Architectures for DNNs &amp; Transformers</div>
    <ul class="cv-project__points">
      <li><strong>Contributions:</strong> Proposed local integration, <em>ConvCross</em> mapping, and hybrid in-memory computing (<strong>YOCO</strong>) supporting convolution, dot-product, and attention; architected multi-core reconfigurable accelerators with hierarchical tile/PE/CIM arrays and local/bus/mesh interconnects to minimize data movement.</li>
      <li><strong>Co-Design Extensions:</strong> Explored hybrid N:M structured sparsity (<strong>HNM-CIM</strong>) and hardware-software co-designed secure scheduling (<strong>SeDA</strong>) to jointly boost utilization, efficiency, and security.</li>
      <li><strong>Representative Venues:</strong> DAC 2025 (2 papers), ACM TODAES 2025, IEEE TCAD 2026 (2 papers).</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__title">2. Novel LLM Architectures, Dynamic Sparsity Compression &amp; Digital CIM Accelerators</div>
    <ul class="cv-project__points">
      <li><strong>Novel LLM Architecture &amp; Dynamic Sparsity (Algorithm Level):</strong> Explored novel strong-lottery-ticket LLM architectures in <strong>RandomLLM</strong> (<strong>ICLR</strong>), replacing per-projection independent random weights with slices from a frozen low-rank shared random pool paired with projection-specific multivalued masks—cutting randomness budgets by ~10<sup>5</sup>&times; at 3B scale while accelerating GPU prefill, decode, and training via mask packing and threshold caching; proposed a look-ahead dynamic sparsity and token-level computation allocation framework guided by a Lightweight Feature Forecaster (<strong>ICML 2026</strong>) to avoid myopic greedy routing loss.</li>
      <li><strong>LLM Digital CIM Accelerators (Hardware Level):</strong> Architected <strong>D2CIM</strong> (<strong>IEEE CICC 2026</strong>, Oral), a 28nm digital CIM macro tailored for FlashMLA attention decoding achieving <strong>53.3 TFLOPS/W</strong>; proposed operator-fusion-driven <strong>FusionCIM</strong> to cut off-chip and on-chip traffic for high-throughput, low-power LLM decoding.</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__title">3. Energy-Efficient Mixed-Precision &amp; Charge-Domain CIM Macro Circuits</div>
    <ul class="cv-project__points">
      <li><strong>BSIC (IEEE TCAS-II, Highlight Paper):</strong> ADC-free SRAM-based CIM macro replacing conventional ADCs with time-encoded spiking neuron circuits and in-array digital adder trees for high-precision, flexible-bitwidth MAC.</li>
      <li><strong>RFIMC (IEEE TVLSI):</strong> Proposed DTAC and reconfigurable JQNL-ADC interfaces to build high-efficiency reconfigurable function-in-memory macros with low conversion overhead.</li>
      <li><strong>CDCC / Charge CIM (IEEE ASICON 2025, Best Paper Award):</strong> Charge-domain SRAM CIM macro with complement compensation design mitigating high-precision ADC/DAC bottlenecks.</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__title">4. Emerging Non-Volatile Memory &amp; Novel Device-Driven CIM and Neuromorphic Computing</div>
    <ul class="cv-project__points">
      <li><strong>ReRAM &amp; Hybrid Non-Volatile CIM:</strong> Proposed heterogeneous-precision signed-weight 1T1R ReRAM arrays (<strong>HPSW-CIM</strong>, IEEE ISCAS 2022) suppressing IR-drop; architected hybrid FeFET-SRAM CIM (<strong>HFSCIM</strong>, ICCAD 2026) for continuous-time inference and online RL; built an automated compiler for programmable Ising machines (<strong>AutoIsing</strong>, ASP-DAC 2027).</li>
      <li><strong>Emerging Synaptic &amp; 2D Devices:</strong> Designed time-encoded SNNs with electrolyte-gated transistors verifying in-situ STDP learning and explored sub-fJ 2D van der Waals heterostructure memory devices (<em>AFM</em>, <em>Chip</em>, IEEE EDL).</li>
    </ul>
  </div>

  <h2 class="section-heading">Selected Publications &amp; Patents</h2>
  <p class="pub-legend">First-Author, Corresponding-Author (*), and Co-First-Author (&dagger;) Papers &middot; <a href="/publications/">View all 26 publications &rarr;</a></p>
  <ul class="pub-list">
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ICLR'27]</span> RandomLLM: How Little Randomness Does a Strong Lottery Ticket Need?</div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Chao Han, and Yewen Li*</div>
      <div class="pub-venue-line">ICLR 2027 <span class="pub-venue-note">&middot; CCF-A Conference, Accepted</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[DAC'25]</span> <a href="https://ieeexplore.ieee.org/abstract/document/11133156" target="_blank" rel="noopener noreferrer">YOCO: A Hybrid In-Memory Computing Architecture with 8-bit Sub-PetaOps/W In-situ Multiply Arithmetic for Large-Scale AI</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Yuxuan Yang, Wei Xuan, Zijia Su, Song Chen, and Yi Kang*</div>
      <div class="pub-venue-line">DAC 2025 <span class="pub-venue-note">&middot; CCF-A Conference (AR: 23%)</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[TCAS-II'22]</span> <a href="https://ieeexplore.ieee.org/document/9960777" target="_blank" rel="noopener noreferrer">A Brain-inspired ADC-free SRAM-Based In-Memory Computing Macro with High-Precision MAC for AI Application</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Chang Liu, Yue Zhang, Yuan Li, and Yi Kang*</div>
      <div class="pub-venue-line">IEEE TCAS-II 2022 <span class="pub-venue-note">&middot; Highlight / Spotlight Paper</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[TVLSI'22]</span> <a href="https://ieeexplore.ieee.org/document/9795103" target="_blank" rel="noopener noreferrer">High-efficiency Data Conversion Interface for Reconfigurable Function-in-Memory Computing</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span> and Yi Kang*</div>
      <div class="pub-venue-line">IEEE TVLSI 2022 <span class="pub-venue-note">&middot; CCF-B Journal</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ISCAS'22]</span> <a href="https://ieeexplore.ieee.org/document/9937828" target="_blank" rel="noopener noreferrer">HPSW-CIM: A Novel ReRAM-Based Computing-in-Memory Architecture with Constant-Term Circuit for Full Parallel Hybrid-Precision-Signed-Weight MAC Operation</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Yue Zhang, Yuan Li, Chang Liu, and Yi Kang*</div>
      <div class="pub-venue-line">IEEE ISCAS 2022 <span class="pub-venue-note">&middot; CCF-B Conference</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ASICON'25]</span> CDCC: A High-Efficiency SRAM-Based Charge-Domain Compute-in-Memory Macro with Complement Compensation Design for AI Applications</div>
      <div class="pub-authors">Wanting Zhou, <span class="author-me">Zihao Xuan*</span>, Song Chen, and Yi Kang</div>
      <div class="pub-venue-line">IEEE ASICON 2025 <span class="pub-venue-note">&middot; Oral, Best Paper Award</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ASP-DAC'27]</span> AutoIsing: An Automated Compiler for Programmable Ising Machine</div>
      <div class="pub-authors">Yi Deng&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Ning Lin, Kwunhang Wong, Han Wang, and Zhongrui Wang</div>
      <div class="pub-venue-line">ASP-DAC 2027</div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[TCAD'26]</span> Towards Secure and Efficient DNN Accelerators via Hardware-Software Co-Design</div>
      <div class="pub-authors">Wei Xuan&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Rongliang Fu, Ning Lin, Kwunhang Wong, Zikang Yuan, Lang Feng, et al.</div>
      <div class="pub-venue-line">IEEE TCAD 2026 <span class="pub-venue-note">&middot; CCF-A Journal</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[Chip'22]</span> <a href="https://www.sciencedirect.com/science/article/pii/S2709472322000120" target="_blank" rel="noopener noreferrer">Sub-femto-Joule Energy Consumption Memory Device Based on van der Waals Heterostructure for In-Memory Computing</a></div>
      <div class="pub-authors">Zijia Su&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Jing Liu, Yi Kang, Chun-Sen Liu, and Cheng-Jie Zuo*</div>
      <div class="pub-venue-line">Chip 2022 <span class="pub-venue-note">&middot; JCR Q1, IF = 7.1</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[AFM'19]</span> <a href="https://advanced.onlinelibrary.wiley.com/doi/abs/10.1002/adfm.202100042" target="_blank" rel="noopener noreferrer">One Transistor One Electrolyte-Gated Transistor Based Spiking Neural Network for Power-Efficient Neuromorphic Computing System</a></div>
      <div class="pub-authors">Yue Li&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Jikai Lu, Zhongrui Wang, Xumeng Zhang, Zuheng Wu, Yongzhou Wang, Han Xu, Chunmeng Dou, Yi Kang, Qi Liu, Hangbing Lv, and Dashan Shang*</div>
      <div class="pub-venue-line">Advanced Functional Materials 2019 <span class="pub-venue-note">&middot; Top Journal, IF = 19.4</span></div>
    </li>
  </ul>

  <h3 class="subsection-heading">Selected Patents</h3>
  <ul class="patent-list">
    <li>A Lossless Digital Computing-in-Memory Accelerator for Pipelined MLA Computation</li>
    <li>A 1T1R-Based Synaptic Array Circuit Supporting Signed Weight Coefficients</li>
    <li>A High-Efficiency Direct Function-Mapping Analog-to-Digital Conversion Circuit</li>
  </ul>

  <h2 class="section-heading">Honors &amp; Awards</h2>
  <ul class="cv-list">
    <li class="cv-item"><span class="cv-date">2025</span><span class="cv-body"><span class="cv-role">IEEE ASICON Best Paper Award</span> <span class="cv-note">Sole Corresponding Author</span></span></li>
    <li class="cv-item"><span class="cv-date">2023 – Present</span><span class="cv-body"><span class="cv-role">Hong Kong Innovation and Technology Funding</span></span></li>
    <li class="cv-item"><span class="cv-date">2017, 19, 21, 22</span><span class="cv-body"><span class="cv-role">First-Class Academic Scholarship</span>, <span class="cv-org">USTC</span></span></li>
    <li class="cv-item"><span class="cv-date">2019</span><span class="cv-body"><span class="cv-role">Guanghua Scholarship</span></span></li>
    <li class="cv-item"><span class="cv-date">2017</span><span class="cv-body"><span class="cv-role">Outstanding Graduate of Xidian University</span></span></li>
    <li class="cv-item"><span class="cv-date">2016</span><span class="cv-body"><span class="cv-role">National Scholarship</span></span></li>
    <li class="cv-item"><span class="cv-date">2015</span><span class="cv-body"><span class="cv-role">National Inspirational Scholarship</span></span></li>
  </ul>

  <h2 class="section-heading">Technical Skills</h2>
  <div class="skills-grid">
    <div class="skill-card">
      <div class="skill-card__label">Architecture Modeling</div>
      <p class="skill-card__items">SystemC, C++, Python (cycle-accurate simulation &amp; roofline analysis)</p>
    </div>
    <div class="skill-card">
      <div class="skill-card__label">IC &amp; Circuit Design</div>
      <p class="skill-card__items">Verilog / SystemVerilog, Cadence Virtuoso, VCS, Verdi, DC Synthesis, Full-Custom Layout &amp; Post-Sim</p>
    </div>
    <div class="skill-card">
      <div class="skill-card__label">AI Algorithms &amp; Frameworks</div>
      <p class="skill-card__items">Python, PyTorch, Hugging Face</p>
    </div>
    <div class="skill-card">
      <div class="skill-card__label">Core Research Domains</div>
      <p class="skill-card__items">Novel LLM Architectures, Model Compression &amp; Dynamic Sparsity Algorithms, CIM / PIM Architecture, LLM &amp; DNN Accelerators, Hardware-Software Co-Design</p>
    </div>
  </div>

  <h2 class="section-heading">Academic Service</h2>
  <ul class="service-list">
    <li><strong>Guest Editor:</strong> <em>Electronics</em> — Special Issue on AI Chip Architecture and Computing-in-Memory.</li>
    <li><strong>Journal Reviewer:</strong> IEEE TCAS-I (2022, 2025), IEEE TCAS-II, IEEE TCAD (2025), IEEE TVLSI (2025), Advanced Functional Materials (2025), Advanced Science (2025), Sensors (2025).</li>
  </ul>
</div>

<!-- ======================= CHINESE CV ======================= -->
<div id="cv-zh" class="cv-pane lang-zh" lang="zh-CN">
  <div class="cv-header-card">
    <div class="cv-header-card__name">宣自豪 博士</div>
    <p class="cv-header-card__meta">
      香港科技大学智能芯片与系统研发中心（HKUST ACCESS）博士后研究员<br>
      邮箱：<a href="mailto:zihaoxuan@ust.hk">zihaoxuan@ust.hk</a> &middot; 微信：<code>ZihaoXUAN-numX</code> &middot;
      <a href="https://scholar.google.com/citations?user=v9wNPcgAAAAJ" target="_blank" rel="noopener noreferrer">Google Scholar</a> &middot;
      <a href="https://orcid.org/0000-0002-4573-4556" target="_blank" rel="noopener noreferrer">ORCID</a>
    </p>
  </div>

  <h2 class="section-heading">个人简介</h2>
  <p>我现任香港科技大学（HKUST）智能芯片与系统研发中心（ACCESS）博士后研究员，在 Kwang-Ting Cheng 教授领导下，与霍晓博士、涂锋斌教授开展合作研究。2023 年于中国科学技术大学（USTC）获电路与系统专业工学博士学位（导师：康一教授），2017 年于西安电子科技大学（XDU）获电子封装技术专业工学学士学位（专业排名 1/33）。</p>
  <p>我的研究面向高效人工智能计算系统，聚焦<strong>“算法–电路–架构–芯片”</strong>跨层协同优化，涵盖神经网络硬件加速器、存内计算（CIM）宏电路以及新型器件驱动的智能计算电路。已在 DAC、CICC、ICLR、ICML、IEEE TCAD、IEEE TCAS-II、IEEE TVLSI 等国际顶级会议与期刊发表论文 20 余篇，并长期担任 IEEE Transactions 系列期刊及高影响力交叉学科期刊审稿人与国际期刊客座编辑。</p>

  <h2 class="section-heading">教育与工作经历</h2>
  <ul class="cv-list">
    <li class="cv-item">
      <span class="cv-date">2023.10 – 2027.03</span>
      <span class="cv-body">
        <span class="cv-role">博士后研究员</span>，<span class="cv-org">香港科技大学（HKUST）智能芯片与系统研发中心（ACCESS），中国香港</span>
        <span class="cv-detail">由 Kwang-Ting Cheng 教授领导 &middot; 合作导师：霍晓博士、涂锋斌教授 &middot; 研究方向：大语言模型推理加速器、数字存内计算架构、软硬件协同优化。</span>
      </span>
    </li>
    <li class="cv-item">
      <span class="cv-date">2023.06 – 2023.10</span>
      <span class="cv-body">
        <span class="cv-role">高级工程师</span>，<span class="cv-org">长鑫存储科技有限公司（CXMT）</span>
        <span class="cv-detail">主要方向：DRAM 数据通路设计。</span>
      </span>
    </li>
    <li class="cv-item">
      <span class="cv-date">2017.09 – 2023.06</span>
      <span class="cv-body">
        <span class="cv-role">工学博士，电路与系统</span>，<span class="cv-org">中国科学技术大学（USTC）微电子学院，安徽合肥</span>
        <span class="cv-detail">博士导师：康一教授 &middot; 学位论文：《面向边缘神经网络加速器的存内计算电路和系统研究》。</span>
      </span>
    </li>
    <li class="cv-item">
      <span class="cv-date">2013.09 – 2017.06</span>
      <span class="cv-body">
        <span class="cv-role">工学学士，电子封装技术</span>，<span class="cv-org">西安电子科技大学（XDU）机电工程学院，陕西西安</span> <span class="cv-note">GPA: 3.6/4.0 &middot; 专业第一（1/33）</span>
      </span>
    </li>
  </ul>

  <h2 class="section-heading">研究方向</h2>
  <div class="research-grid">
    <div class="research-card">
      <div class="research-card__title">AI 加速器与计算机体系结构</div>
      <p class="research-card__desc">面向 Transformer、大语言模型和深度神经网络的专用数据流、算子融合、片上互连与存储层次优化。</p>
    </div>
    <div class="research-card">
      <div class="research-card__title">数字/模拟/混合信号存内计算</div>
      <p class="research-card__desc">基于 SRAM、ReRAM 等阵列的高能效乘累加计算，支持 ADC-free 读出、电荷域计算与混合精度架构。</p>
    </div>
    <div class="research-card">
      <div class="research-card__title">软硬件协同设计</div>
      <p class="research-card__desc">结合模型压缩、结构化稀疏、量化与硬件映射优化，提升 AI 芯片性能、能效、面积效率及安全性。</p>
    </div>
    <div class="research-card">
      <div class="research-card__title">新型器件与智能计算电路</div>
      <p class="research-card__desc">探索 ReRAM、二维材料异质结、离子/电解质栅晶体管等器件在存内计算和神经形态计算中的应用。</p>
    </div>
  </div>

  <h2 class="section-heading">重点芯片与工程项目</h2>
  <div class="cv-project">
    <div class="cv-project__header">
      <div class="cv-project__title">算子融合驱动的存内计算架构与敏捷硬件开发</div>
      <span class="cv-project__date">2025 – 现在</span>
    </div>
    <ul class="cv-project__points">
      <li><strong>算子分析：</strong>开发计算图拆解与数据依赖提取模块，面向存内计算优化算子融合与调度策略。</li>
      <li><strong>可重构 DCIM：</strong>设计具备可编程片上互连的动态数字存内计算架构，实时适配 Conv、GEMM 及非线性算子。</li>
      <li><strong>DCIM 自动化编译器：</strong>构建敏捷硬件生成工具，可根据目标需求自动生成优化的 DCIM 宏电路与物理版图。</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__header">
      <div class="cv-project__title">高能效 SRAM 数字存内计算加速器芯片设计与流片</div>
      <span class="cv-project__date">2024 – 2025</span>
    </div>
    <ul class="cv-project__points">
      <li><strong>数字存内电路与验证：</strong>完成 SRAM 数字存内计算宏电路设计、全定制版图绘制及后仿验证（Post-Sim），确保时序与功能正确性。</li>
      <li><strong>架构与 RTL 开发：</strong>主导端到端 AI 加速器架构与高性能 Verilog/SystemVerilog RTL 实现，并提出负载均衡的流水线注意力数据流。</li>
      <li><strong>流片与硅片测试：</strong>成功完成芯片流片与实验室硅片实测验证，实现 <strong>30.4 TOPS/W</strong> 峰值能效与 <strong>0.9 TOPS/mm&sup2;</strong> 算力密度。</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__header">
      <div class="cv-project__title">大语言模型推理加速器 SoC 研发</div>
      <span class="cv-project__date">2023 – 2024</span>
    </div>
    <ul class="cv-project__points">
      <li><strong>体系结构建模与评估：</strong>开发 SystemC/C++ 周期精确仿真器，评估系统瓶颈并量化 Llama-8B 规模下的片上 SRAM 与带宽需求。</li>
      <li><strong>算子与核心优化：</strong>基于 Online Softmax 重构 Softmax 单元以降低访存开销，设计高吞吐 INT8 Tensor Core。</li>
      <li><strong>RTL 与 PPA 收敛：</strong>使用 Verilog/SystemVerilog 实现并重构关键计算模块，完成时序收敛与面积/功耗 PPA 权衡优化。</li>
    </ul>
  </div>

  <h2 class="section-heading">研究经历</h2>
  <div class="cv-project">
    <div class="cv-project__title">一、面向深度神经网络与 Transformer 的可重构 AI 加速器架构</div>
    <ul class="cv-project__points">
      <li><strong>核心方法：</strong>提出本地集成、<em>ConvCross</em> 映射策略及混合存内计算架构（<strong>YOCO</strong>），统一支持卷积、点积与注意力算子；设计多层级 Tile/PE/CIM 可重构多核加速器，通过局部、Tile 内总线与 Tile 间 Mesh 三级互连降低数据搬移。</li>
      <li><strong>协同扩展：</strong>结合混合 N:M 结构化稀疏（<strong>HNM-CIM</strong>）与软硬件协同安全调度（<strong>SeDA</strong>），全面提升阵列利用率、吞吐能效与安全性。</li>
      <li><strong>代表成果：</strong>发表于 DAC 2025（2 篇）、ACM TODAES 2025、IEEE TCAD 2026（2 篇）等国际顶会与期刊。</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__title">二、面向大语言模型的新型架构、动态稀疏压缩与数字存内计算</div>
    <ul class="cv-project__points">
      <li><strong>新型大模型架构与动态稀疏压缩（算法层）：</strong>面向强彩票假说探索新型大模型架构 <strong>RandomLLM</strong>（<strong>ICLR</strong>），以冻结低秩共享随机权重池替代各层独立随机权重，并结合投影专属多值掩码学习，在 3B 模型上将随机性开销降低约 10<sup>5</sup> 倍，配合掩码打包与阈值缓存加速 GPU 预填充、解码与训练；针对 Token 级动态稀疏推理中传统贪心路由易造成不可逆信息损失的问题，提出基于轻量级特征预测器（LFF）的前瞻性动态计算分配框架（<strong>ICML 2026</strong>），显著削减冗余计算开销。</li>
      <li><strong>大模型推理数字存内架构（硬件层）：</strong>面向 FlashMLA 注意力解码设计 28nm 数字存内计算宏 <strong>D2CIM</strong>（<strong>IEEE CICC 2026</strong>，口头报告），实现 <strong>53.3 TFLOPS/W</strong> 高能效与低延迟；提出算子融合驱动的 <strong>FusionCIM</strong> 架构，有效减少片内外数据搬移，支撑高吞吐低功耗 LLM 解码加速。</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__title">三、高能效混合精度与模拟/电荷域存内计算宏电路</div>
    <ul class="cv-project__points">
      <li><strong>BSIC（IEEE TCAS-II，Highlight Paper）：</strong>设计基于 SRAM 的 ADC-free 存内计算宏，以时间编码脉冲神经元电路替代传统 ADC，并在阵列内部采用数字加法树累加，实现灵活位宽与高精度 MAC。</li>
      <li><strong>RFIMC（IEEE TVLSI）：</strong>提出 DTAC 与可重构联合量化非线性 ADC（JQNL-ADC），大幅降低数据转换误差与接口能耗。</li>
      <li><strong>CDCC / Charge CIM（IEEE ASICON 2025，最佳论文奖）：</strong>提出互补补偿电荷域存内计算宏，有效缓解高精度 ADC/DAC 依赖，提升模拟/混合信号 CIM 系统能效。</li>
    </ul>
  </div>

  <div class="cv-project">
    <div class="cv-project__title">四、基于新型非易失存储器与前沿器件的存内及神经形态计算</div>
    <ul class="cv-project__points">
      <li><strong>阻变/铁电与混合存内架构：</strong>提出异构精度符号权重 1T1R ReRAM 阵列（<strong>HPSW-CIM</strong>，IEEE ISCAS 2022）抑制 IR-drop 误差；构建 FeFET-SRAM 混合存内计算架构（<strong>HFSCIM</strong>，ICCAD 2026）支持连续时间推理与在线强化学习；面向可编程伊辛机开发自动编译器（<strong>AutoIsing</strong>，ASP-DAC 2027）。</li>
      <li><strong>新型突触与二维存储器件：</strong>基于离子/电解质栅晶体管设计时间编码脉冲神经网络验证 STDP 原位学习，并探索二维范德华异质结亚飞焦级存内计算器件（<em>AFM</em>、<em>Chip</em>、IEEE EDL）。</li>
    </ul>
  </div>

  <h2 class="section-heading">代表性论文与主要专利</h2>
  <p class="pub-legend">按第一作者、通讯作者（*）、共同第一作者（&dagger;）排序 &middot; <a href="/publications/">查看全部 26 篇完整论文列表 &rarr;</a></p>
  <ul class="pub-list">
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ICLR'27]</span> RandomLLM: How Little Randomness Does a Strong Lottery Ticket Need?</div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Chao Han, and Yewen Li*</div>
      <div class="pub-venue-line">ICLR 2027 <span class="pub-venue-note">&middot; CCF-A 会议，已录用</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[DAC'25]</span> <a href="https://ieeexplore.ieee.org/abstract/document/11133156" target="_blank" rel="noopener noreferrer">YOCO: A Hybrid In-Memory Computing Architecture with 8-bit Sub-PetaOps/W In-situ Multiply Arithmetic for Large-Scale AI</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Yuxuan Yang, Wei Xuan, Zijia Su, Song Chen, and Yi Kang*</div>
      <div class="pub-venue-line">DAC 2025 <span class="pub-venue-note">&middot; CCF-A 会议（录用率 23%）</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[TCAS-II'22]</span> <a href="https://ieeexplore.ieee.org/document/9960777" target="_blank" rel="noopener noreferrer">A Brain-inspired ADC-free SRAM-Based In-Memory Computing Macro with High-Precision MAC for AI Application</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Chang Liu, Yue Zhang, Yuan Li, and Yi Kang*</div>
      <div class="pub-venue-line">IEEE TCAS-II 2022 <span class="pub-venue-note">&middot; Highlight / Spotlight 论文</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[TVLSI'22]</span> <a href="https://ieeexplore.ieee.org/document/9795103" target="_blank" rel="noopener noreferrer">High-efficiency Data Conversion Interface for Reconfigurable Function-in-Memory Computing</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span> and Yi Kang*</div>
      <div class="pub-venue-line">IEEE TVLSI 2022 <span class="pub-venue-note">&middot; CCF-B 期刊</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ISCAS'22]</span> <a href="https://ieeexplore.ieee.org/document/9937828" target="_blank" rel="noopener noreferrer">HPSW-CIM: A Novel ReRAM-Based Computing-in-Memory Architecture with Constant-Term Circuit for Full Parallel Hybrid-Precision-Signed-Weight MAC Operation</a></div>
      <div class="pub-authors"><span class="author-me">Zihao Xuan</span>, Yue Zhang, Yuan Li, Chang Liu, and Yi Kang*</div>
      <div class="pub-venue-line">IEEE ISCAS 2022 <span class="pub-venue-note">&middot; CCF-B 会议</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ASICON'25]</span> CDCC: A High-Efficiency SRAM-Based Charge-Domain Compute-in-Memory Macro with Complement Compensation Design for AI Applications</div>
      <div class="pub-authors">Wanting Zhou, <span class="author-me">Zihao Xuan*</span>, Song Chen, and Yi Kang</div>
      <div class="pub-venue-line">IEEE ASICON 2025 <span class="pub-venue-note">&middot; 口头报告，最佳论文奖</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[ASP-DAC'27]</span> AutoIsing: An Automated Compiler for Programmable Ising Machine</div>
      <div class="pub-authors">Yi Deng&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Ning Lin, Kwunhang Wong, Han Wang, and Zhongrui Wang</div>
      <div class="pub-venue-line">ASP-DAC 2027</div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[TCAD'26]</span> Towards Secure and Efficient DNN Accelerators via Hardware-Software Co-Design</div>
      <div class="pub-authors">Wei Xuan&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Rongliang Fu, Ning Lin, Kwunhang Wong, Zikang Yuan, Lang Feng, et al.</div>
      <div class="pub-venue-line">IEEE TCAD 2026 <span class="pub-venue-note">&middot; CCF-A 期刊</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[Chip'22]</span> <a href="https://www.sciencedirect.com/science/article/pii/S2709472322000120" target="_blank" rel="noopener noreferrer">Sub-femto-Joule Energy Consumption Memory Device Based on van der Waals Heterostructure for In-Memory Computing</a></div>
      <div class="pub-authors">Zijia Su&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Jing Liu, Yi Kang, Chun-Sen Liu, and Cheng-Jie Zuo*</div>
      <div class="pub-venue-line">Chip 2022 <span class="pub-venue-note">&middot; JCR Q1，IF = 7.1</span></div>
    </li>
    <li class="pub-item">
      <div class="pub-title"><span class="pub-abbr">[AFM'19]</span> <a href="https://advanced.onlinelibrary.wiley.com/doi/abs/10.1002/adfm.202100042" target="_blank" rel="noopener noreferrer">One Transistor One Electrolyte-Gated Transistor Based Spiking Neural Network for Power-Efficient Neuromorphic Computing System</a></div>
      <div class="pub-authors">Yue Li&dagger;, <span class="author-me">Zihao Xuan&dagger;</span>, Jikai Lu, Zhongrui Wang, Xumeng Zhang, Zuheng Wu, Yongzhou Wang, Han Xu, Chunmeng Dou, Yi Kang, Qi Liu, Hangbing Lv, and Dashan Shang*</div>
      <div class="pub-venue-line">Advanced Functional Materials 2019 <span class="pub-venue-note">&middot; 顶级期刊，IF = 19.4</span></div>
    </li>
  </ul>

  <h3 class="subsection-heading">主要专利</h3>
  <ul class="patent-list">
    <li>一种计算无损的数字存内计算加速器用于流水线 MLA 计算</li>
    <li>基于 1T1R 的可实现带符号权重系数的突触阵列电路</li>
    <li>一种高效直接功能函数映射模数转换电路</li>
  </ul>

  <h2 class="section-heading">荣誉与奖项</h2>
  <ul class="cv-list">
    <li class="cv-item"><span class="cv-date">2025</span><span class="cv-body"><span class="cv-role">IEEE ASICON 最佳论文奖</span> <span class="cv-note">唯一通讯作者</span></span></li>
    <li class="cv-item"><span class="cv-date">2023 – 现在</span><span class="cv-body"><span class="cv-role">香港创新及科技基金资助</span></span></li>
    <li class="cv-item"><span class="cv-date">2017, 19, 21, 22</span><span class="cv-body"><span class="cv-role">中国科学技术大学一等学业奖学金</span></span></li>
    <li class="cv-item"><span class="cv-date">2019</span><span class="cv-body"><span class="cv-role">光华奖学金</span></span></li>
    <li class="cv-item"><span class="cv-date">2017</span><span class="cv-body"><span class="cv-role">西安电子科技大学优秀毕业生</span></span></li>
    <li class="cv-item"><span class="cv-date">2016</span><span class="cv-body"><span class="cv-role">国家奖学金</span></span></li>
    <li class="cv-item"><span class="cv-date">2015</span><span class="cv-body"><span class="cv-role">国家励志奖学金</span></span></li>
  </ul>

  <h2 class="section-heading">专业技能</h2>
  <div class="skills-grid">
    <div class="skill-card">
      <div class="skill-card__label">体系结构建模</div>
      <p class="skill-card__items">SystemC、C++、Python（周期精确仿真与性能瓶颈分析）</p>
    </div>
    <div class="skill-card">
      <div class="skill-card__label">芯片与电路设计</div>
      <p class="skill-card__items">Verilog / SystemVerilog、Cadence Virtuoso、VCS、Verdi、DC 综合、全定制版图与后仿验证</p>
    </div>
    <div class="skill-card">
      <div class="skill-card__label">算法与框架</div>
      <p class="skill-card__items">Python、PyTorch、Hugging Face</p>
    </div>
    <div class="skill-card">
      <div class="skill-card__label">核心研究领域</div>
      <p class="skill-card__items">新型大模型架构设计、模型压缩与动态稀疏算法、CIM / PIM 存内计算架构、LLM 与 DNN 加速器、软硬件协同设计</p>
    </div>
  </div>

  <h2 class="section-heading">学术服务</h2>
  <ul class="service-list">
    <li><strong>期刊客座编辑：</strong>担任国际期刊 <em>Electronics</em> 专题特刊客座编辑，负责 AI 芯片架构与存内计算方向稿件审理。</li>
    <li><strong>IEEE Transactions 系列审稿人：</strong>IEEE TCAS-I (2022, 2025)、IEEE TCAD (2025)、IEEE TVLSI (2025)、IEEE TCAS-II 等。</li>
    <li><strong>高影响力交叉学科与器件期刊审稿人：</strong>Advanced Functional Materials (2025)、Advanced Science (2025)、Sensors (2025) 等。</li>
  </ul>
</div>
