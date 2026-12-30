<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/banner-dark.svg">
  <img alt="Aman Kumar Singh: AI systems, ML models and native apps. Hyderabad." src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/banner-light.svg" width="100%">
</picture>

**I build AI systems, and I measure them before I call them done.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/terminal-dark.svg">
  <img alt="Terminal card with my role, stack, wins and email" src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/terminal-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amanetize/amanetize/output/github-snake-dark.svg">
  <img alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/amanetize/amanetize/output/github-snake.svg" width="100%">
</picture>

### TL;DR

- I'm a Software Engineer (Data Science) at ASBL in Hyderabad. Most days that means LLM pipelines, a natural-language-to-SQL agent and ML models running in production.
- Outside work I build things end to end: PC games in the browser, native Mac and Android apps, voice ML, a stealth game.
- I trust evals more than demos, so every project below says how I checked it.
- Two first prizes: Smart India Hackathon 2023 and KSP Datathon 2024.

### Things I've built

<table>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-wasmr.svg" width="280" alt=""></td>
<td>
<b>wasmr</b><br>
Real Windows PC games running in a browser tab. The games run on Boxedwine, an x86 emulator compiled to WebAssembly, and I built everything around it: chunked, checksummed downloads that resume, offline caching, the player with controller support, saves, and CI that tests in Chrome and Edge on Windows before every deploy. 91 unit tests, two security audits, every number dated in the repo.<br>
<a href="https://wasmr.pages.dev">Play</a> · <a href="https://github.com/amanetize/wasmr">Code</a> · <a href="https://github.com/amanetize/wasmr/blob/main/docs/results.md">Results</a>
</td>
</tr>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-payment-matcher.svg" width="280" alt=""></td>
<td>
<b>Payment Matcher</b><br>
Bank payments often arrive with no invoice number. Code does the matching, and an LLM is asked only to pick among options the code already built, on about 15% of payments. On a held-out hard set, fully correct payments went from 46.2% to 81.8%, with 98.4% auto-match precision.<br>
<a href="https://github.com/amanetize/payment-matcher">Code</a> · <a href="https://payment-matcher-six.vercel.app">Live demo</a> · <a href="https://github.com/amanetize/payment-matcher/blob/main/eval/results/report.md">Eval report</a>
</td>
</tr>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-grounded-or-not.svg" width="280" alt=""></td>
<td>
<b>Grounded or not</b><br>
Give it documents and an AI answer. It splits the answer into claims and labels each one supported, in between or not supported, with the quote as proof. AI only reads; plain code checks every quote, does the sums and picks the label. On held-out RAGTruth++ answers it flagged 13 of 15 answers that had a mistake, and the README says plainly that it misses most subtle ones.<br>
<a href="https://github.com/amanetize/grounded-or-not">Code</a> · <a href="https://github.com/amanetize/grounded-or-not#how-accurate-it-is">How accurate it is</a>
</td>
</tr>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-nexin.svg" width="280" alt=""></td>
<td>
<b>Nexin</b><br>
I wanted my Android phone to work with my Mac the way an iPhone does. So I wrote two native apps in Swift and Kotlin and my own wire protocol, encrypted with Noise. Notifications with reply, one-time codes, calls, files and clipboard both ways. Early alpha, GPL-3.0.<br>
<a href="https://nexin.pages.dev">Download site</a> · repo going public soon
</td>
</tr>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-turn-detection.svg" width="280" alt=""></td>
<td>
<b>Turn Detection for Hinglish voice agents</b><br>
When should a voice agent start talking? A CPU-only end-of-turn detector: 98.9% test accuracy at 0.05 ms. The surprise was that heads trained on synthetic TTS speech failed on real people, so I retrained on real Hindi and Hinglish speech.<br>
Publishing soon
</td>
</tr>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-banjo.svg" width="280" alt=""></td>
<td>
<b>Banjo</b><br>
A trip planner where research agents work in parallel, budgets and routes are checked in code, and a person approves the plan. Plans waiting for review survive restarts, and models fail over across providers.<br>
Publishing soon
</td>
</tr>
<tr>
<td width="300"><img src="https://raw.githubusercontent.com/amanetize/amanetize/main/assets/art-night-heist.svg" width="280" alt=""></td>
<td>
<b>Night Heist</b><br>
A one-minute stealth game. Every run is replayed on the server step by step, so a faked escape doesn't count. Each night the guards move onto the routes most players escaped by. All on Cloudflare's free plan.<br>
<a href="https://night-heist.nexin.workers.dev">Play</a>
</td>
</tr>
</table>

Also: [Sherlock](https://github.com/amanetize/Sherlock_KSP26), a chat over police crime data in English or Kannada; a [PII anonymiser](https://github.com/amanetize/KSP_24) that won KSP Datathon 2024; work on [Corkscrew](https://github.com/Prateek-Srivastav/corkscrew) (Windows games on Apple Silicon Macs); [claude-skills](https://github.com/amanetize/claude-skills), [Brohab](https://github.com/amanetize/promptwars_main) and [person tracking with YOLOv10](https://github.com/amanetize/cogniable_assignment).

### At work

At ASBL I built Database AI with one teammate: an agent that turns plain questions into SQL for our product and management teams. On the hardest team's data it went from 43% to 89% accurate. I also built voicemail detection over call audio (96% accurate) and lead scoring that runs on 152K+ visits a day in under 100 ms per lead. That code is the company's, so it lives here as a story, not a repo.

### Recently

<table><tr><td valign="top" width="50%">

**Pushed lately**

<!-- RECENT:START -->
- [claude-skills](https://github.com/amanetize/claude-skills) · Dec 28, 2026
- [grounded-or-not](https://github.com/amanetize/grounded-or-not) · Dec 28, 2026
- [wasmr](https://github.com/amanetize/wasmr) · Dec 26, 2026
- [payment-matcher](https://github.com/amanetize/payment-matcher) · Dec 18, 2026
- [Sherlock_KSP26](https://github.com/amanetize/Sherlock_KSP26) · Jul 27, 2026
<!-- RECENT:END -->

</td><td valign="top" width="50%">

**Writing**

- [Hyderabad ride-hailing report](https://amanetize.github.io/hyderabad_ridehailing_report/)
- [IRCTC technical deep dive](https://github.com/amanetize/irctc-technical-deep-dive)

</td></tr></table>

### Play a round

<a href="https://night-heist.nexin.workers.dev"><img src="https://night-heist.nexin.workers.dev/card.svg" alt="Night Heist: tonight's guards and escapes" width="100%"></a>

Got a minute? Sneak past the guards in **[Night Heist](https://night-heist.nexin.workers.dev)**. No account needed.

Or play me at tic-tac-toe right here. You're ❌: click an empty square, GitHub opens an issue with your move, press **Create**, and my bot answers within a minute.

<!-- GAME:START -->
<table>
<tr><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C0&body=Press+Create+to+play+this+square.">⬜</a></td><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C1&body=Press+Create+to+play+this+square.">⬜</a></td><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C2&body=Press+Create+to+play+this+square.">⬜</a></td></tr>
<tr><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C3&body=Press+Create+to+play+this+square.">⬜</a></td><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C4&body=Press+Create+to+play+this+square.">⬜</a></td><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C5&body=Press+Create+to+play+this+square.">⬜</a></td></tr>
<tr><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C6&body=Press+Create+to+play+this+square.">⬜</a></td><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C7&body=Press+Create+to+play+this+square.">⬜</a></td><td align="center" width="64" height="64"><a href="https://github.com/amanetize/amanetize/issues/new?title=ttt%7C8&body=Press+Create+to+play+this+square.">⬜</a></td></tr>
</table>

Score so far: you all 0, bot 0, draws 0. Last players: nobody yet.
<!-- GAME:END -->

---

That's the whole page. Say hi at [workingbotaman@gmail.com](mailto:workingbotaman@gmail.com) or on [LinkedIn](https://www.linkedin.com/in/amanetize/).
