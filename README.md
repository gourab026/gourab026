I'm a security engineer and the founder of Sentrint. I build security tools, Linux software in Rust, and small robots.

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/walk-dark.svg"><img src="assets/walk-light.svg" alt="My GitHub contribution calendar, with a small four-legged robot walking along the top and lighting up each week it passes" width="100%"></picture>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/figures-1-dark.svg"><img src="assets/figures-1-light.svg" alt="545 contributions in the past year, best streak 8 days" width="300" align="middle"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/figures-2-dark.svg"><img src="assets/figures-2-light.svg" alt="14 public releases, 32 stars" width="300" align="middle"></picture>
<a href="https://founderbureau.com"><img src="assets/founder-bureau.svg" alt="Featured in Founder Bureau" width="220" align="middle"></a>
</p>

<sub>Updated daily from public GitHub data.</sub>

### [Sentrint](https://sentrint.com): security scanner for AI-generated code

Sentrint scans a GitHub repository for leaked secrets, vulnerable dependencies, open database rules and missing login checks. Each finding is explained in plain English, with a prompt you can paste into your AI coding tool to fix it. I built it for founders and small teams who ship AI-generated or vibe-coded apps. It's a code scan, not a pentest: nothing runs, and it never logs in to your app.

<a href="https://sentrint.com/demo"><img src="assets/sentrint-verdict.webp" alt="A Sentrint report: grade C, 67 out of 100, 20 findings, what to fix first, and a table of risks by type and severity" width="49%"></a>
<a href="https://sentrint.com/demo"><img src="assets/sentrint-map.webp" alt="A Sentrint risk map: folders and files drawn as a graph, sized by risk, beside a list of the files to fix first" width="49%"></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-sentrint-dark.svg"><img src="assets/stack-sentrint-light.svg" alt="Built with Python, FastAPI, PostgreSQL and Docker" width="353"></picture>

<sub>[See a scan](https://sentrint.com/demo) · [How it works](https://sentrint.com/wiki) · [MCP server](https://github.com/Sentrint/sentrint-mcp)</sub>

### [SFE](https://github.com/gourab026/SFE): Linux file manager in Rust

SFE (Smart File Explorer) is a file manager for Linux that you can run from the keyboard. Type a search in plain words, preview files without opening them, and work in split view. If you rename fifty files and get it wrong, one Ctrl+Z puts them all back. There's no account and no tracking. I started it as a fork of [Strata](https://github.com/lgse/strata).

<a href="https://github.com/gourab026/SFE#see-it-work"><img src="https://raw.githubusercontent.com/gourab026/SFE/main/docs/assets/clips/search.webp" alt="SFE turning the sentence PDFs from last week over 10 MB into filters that leave two files" width="49%"></a>
<a href="https://github.com/gourab026/SFE#see-it-work"><img src="https://raw.githubusercontent.com/gourab026/SFE/main/docs/assets/clips/preview.webp" alt="SFE showing photos, code, a PDF and Markdown beside the file list while the arrow keys move down it" width="49%"></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-sfe-dark.svg"><img src="assets/stack-sfe-light.svg" alt="Built with Rust, GTK 4 and Linux" width="265"></picture>

<sub>[Download](https://github.com/gourab026/SFE/releases/latest) · [Features](https://github.com/gourab026/SFE/blob/main/docs/features.md) · [MIT licence](https://github.com/gourab026/SFE/blob/main/LICENSE)</sub>

### Robotics: ESP32 quadruped robot

My first robot is a four-legged ESP32 prototype with eight servos. I built it by hand from the open-source [Sesame robot](https://github.com/dorianborian/sesame-robot) design. The upgrade is Bastion, an armoured body I've modelled in CAD. I haven't built that one yet.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/bastion-dark.webp">
  <img src="assets/bastion-light.webp" alt="CAD render of Bastion turning on the spot: a four-legged robot with a dark armoured body, curved leg shields and orange toes" width="480">
</picture>

<sub>CAD render of Bastion</sub>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-robot-dark.svg"><img src="assets/stack-robot-light.svg" alt="Built with ESP32, Arduino and FreeCAD" width="265"></picture>

### Other projects

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://github.com/gourab026/field-terminal"><img src="https://raw.githubusercontent.com/gourab026/field-terminal/HEAD/previews/1-dash.png" alt="Field Terminal's dashboard in green on black: battery, CPU, memory, storage, network and top programs" width="100%"></a><br><b><a href="https://github.com/gourab026/field-terminal">Field Terminal</a></b><br>System monitor and Wi-Fi scanner for the Anbernic RG40XXH handheld on Knulli. It also tracks battery health and captures packets.<br><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-field-terminal-dark.svg"><img src="assets/stack-field-terminal-light.svg" alt="Built with Python and Linux" width="177"></picture></td>
    <td width="50%" valign="top"><a href="https://github.com/gourab026/claude_companion"><img src="assets/pip.webp" alt="Pip, a purple pixel-art character, greeting you with a speech bubble and blinking" width="100%"></a><br><b><a href="https://github.com/gourab026/claude_companion">Pip</a></b><br>AI desktop companion for Linux, drawn in pixel art. She talks to you, and dances when a new song starts.<br><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-pip-dark.svg"><img src="assets/stack-pip-light.svg" alt="Built with Python and Claude Code" width="177"></picture></td>
  </tr>
</table>

### Writing on AI code security

- [What the 2026 research actually says about AI-generated code](https://gourab026.github.io/what-the-research-says-about-ai-generated-code-security.html)
- [Broken access control is still A01, and AI builders made it worse](https://gourab026.github.io/broken-access-control-ai-built-apps.html)
- [Prompt injection is not a prompt problem](https://gourab026.github.io/prompt-injection-is-not-a-prompt-problem.html)

<sub>[All notes](https://gourab026.github.io)</sub>

### Roadmap

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/quests-1-dark.svg"><img src="assets/quests-1-light.svg" alt="Roadmap: Sentrint, done. Live since Aug 2026. Robot prototype, done. Built by hand. SFE, done. Released Dec 2026." width="410"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/quests-2-dark.svg"><img src="assets/quests-2-light.svg" alt="Roadmap: Bastion, next. Upgrade, not built. SFE terminal, next. Planned." width="410"></picture>
</p>

<br>

<p align="left"> <img src="https://komarev.com/ghpvc/?username=gourab026" alt="Profile views" /> </p>
