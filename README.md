<table>
  <tr>
    <td valign="middle">
      <h2>Hi, I'm Hongsheng (Jason) Yang</h2>
      <p>
        <b>Computer Science @ University of Toronto</b> · Toronto, ON<br />
        Building <b>AI security &amp; agent tooling</b>, <b>LLM post-training pipelines</b>, and <b>low-overhead systems software</b>.
      </p>
      <p>🟢 <b>Seeking AI Engineering &amp; Software Engineering Internships</b></p>
      <p>
        📧 <a href="mailto:jason205007457@gmail.com">jason205007457@gmail.com</a> · 📱 <code>+1 (368) 977-0988</code>
        <!-- Optional links (uncomment when ready):
        · 💼 <a href="https://www.linkedin.com/in/your-handle">LinkedIn</a> · 📄 <a href="https://your-resume-link">Resume</a>
        -->
      </p>
      <p>
        <b>Languages:</b> <code>Rust</code> · <code>Python</code> · <code>Java</code> · <code>TypeScript</code> · <code>SQL</code><br />
        <b>AI &amp; ML:</b> <code>Activation Probing</code> · <code>LoRA / QLoRA</code> · <code>Iterative DPO</code> · <code>llama.cpp</code> · <code>OpenAI-Compatible Proxies</code><br />
        <b>Systems &amp; SWE:</b> <code>Tauri 2</code> · <code>FastAPI / Uvicorn</code> · <code>Win32 API (ctypes / WOF)</code> · <code>PySide6</code> · <code>GitHub Actions CI/CD</code>
      </p>
    </td>
    <td width="415" valign="middle" align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-card-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/profile-card-light.svg" />
        <img width="390" alt="profile.json" src="./assets/profile-card-dark.svg" />
      </picture>
    </td>
  </tr>
</table>

### Featured Engineering &amp; AI Projects
<!-- Easily edit, reorder, or swap any project card below -->

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Ja40n/sentinel-injection-detector">Ja40n / sentinel-injection-detector</a></h3>
      <sub><b>AI Security · Mechanistic Probing &amp; Inference Proxy</b></sub>
      <ul>
        <li>OpenAI-compatible proxy detecting prompt injection from <b>layer-12 hidden activations</b> of 4-bit <b>Phi-4-mini</b> + a custom <b>LoRA adapter</b> &amp; linear probe ensemble (zero text generation).</li>
        <li>Runs in <b>0.13s/email</b> &amp; <b>0.65 GB VRAM</b> (RTX 3060); achieves <b>99.6% recall</b> on LLMail-Inject (498/500) at <b>0.06% FPR</b> (4/6,498 clean multilingual texts), with black/white-box red-team evals &amp; tool-policy guardrails.</li>
      </ul>
      <code>Python</code> · <code>PyTorch</code> · <code>Phi-4-mini</code> · <code>LoRA</code> · <code>FastAPI / Uvicorn</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/EmergentExit/vPrompt">EmergentExit / vPrompt</a></h3>
      <sub><b>AI Agent Tooling · Native Desktop SWE</b></sub>
      <ul>
        <li>Local-first desktop app (<b>1.3MB+ Rust workspace</b> + Tauri 2 + TypeScript) turning voice into structured, code-identifier-accurate prompts for <b>Claude Code</b> &amp; <b>Codex</b>.</li>
        <li>Engineered <b>VRAM-adaptive local LLM inference</b> via <code>llama-server</code> (GPU-full / low-VRAM tiers + cloud fallback), silent background lifecycle hook (<code>vprompt-hook.exe</code>), and cross-volume model migration.</li>
      </ul>
      <code>Rust</code> · <code>Tauri 2</code> · <code>TypeScript</code> · <code>llama.cpp</code> · <code>OpenAI API</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Ja40n/mat139-cot-tutor">Ja40n / mat139-cot-tutor</a></h3>
      <sub><b>LLM Post-Training · Multimodal Reasoning &amp; A/B Eval</b></sub>
      <ul>
        <li>Full-stack Chain-of-Thought distillation &amp; minimal-edit proof tutoring platform supporting <b>4-bit QLoRA + iterative DPO</b> training on T4/L4 GPUs across 4 mathematical domains.</li>
        <li>Built multimodal trace capture (live LaTeX, stroke-level handwriting snapshots, vision OCR), an <b>Adversarial Dual-Path Critic</b> hallucination gate, and controlled <b>A/B Transfer-Lift &amp; KL</b> analytics.</li>
      </ul>
      <code>Python</code> · <code>QLoRA</code> · <code>Iterative DPO</code> · <code>Vision OCR</code> · <code>REST API</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/ajfianfj/CryoSpace">ajfianfj / CryoSpace</a></h3>
      <sub><b>Systems Software · Win32 Storage Engine</b></sub>
      <ul>
        <li>Zero-dependency Python <code>ctypes</code> Win32 engine driving <b>Windows WOF (<code>XPRESS16K</code> / <code>LZX</code>)</b> transparent compression—cutting software footprint by <b>38–62%</b> while speeding up NVMe cold reads by <b>16–28%</b>.</li>
        <li>Designed an <b>8-thread unbuffered I/O micro-benchmark loop</b> with automatic regression rollback, privilege-separated UAC verification, CLI + PySide6 GUI, and <b>400+ isolated tests</b> in CI.</li>
      </ul>
      <code>Python</code> · <code>Win32 API (ctypes / WOF)</code> · <code>PySide6</code> · <code>400+ Pytest</code>
    </td>
  </tr>
</table>

<br />

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ja40n/Ja40n/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Ja40n/Ja40n/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/Ja40n/Ja40n/output/github-contribution-grid-snake.svg" />
  </picture>
</p>
