<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/profile-banner-mobile.webp">
    <img src="assets/profile-banner.webp" alt="Utkarsh Mishra, frontend developer, builder, learner" width="100%">
  </picture>
</p>

<br>

<p><code>01 / ABOUT</code></p>

## I learn by shipping

I'm a B.Tech CSE (AI-ML) student in Patna, and almost everything I know came from building something
with a deadline attached to it.

A crop advisor for Bihar farmers, built solo in a three hour hackathon. An anonymous focus timer a
study group now runs on. A study app that reads your own PDFs and tells you why your answers were
wrong, not only that they were wrong.

Two things decide whether I keep working on a project: how fast it feels, and whether it holds up
when someone tries to break it. That is why most of what I build sits between frontend engineering
and web security.

> Turning ideas into impact.

<br>

<p><code>02 / SELECTED WORK</code></p>

## Things I actually shipped

The screenshots are the live apps, not mockups. Every card links to the code.

### 01 / ESpark

`React Native · Expo` `Node · Express` `Supabase` `FastAPI · ChromaDB` `Gemini`

<p align="center">
  <img src="assets/shots/espark-app.webp" alt="ESpark home screen: Practice Test, Doubt Solver, Focus Timer and Leaderboard" width="380">
</p>

A study app that closes the loop after a wrong answer. You bring a chapter, ESpark generates a test
from it, and when you miss a question it pulls the four most relevant chunks of your own material,
tells you where the reasoning broke, and hands you a practice question on the same gap.

Four services: an Expo mobile app, a React web portal, an Express API, and a separate Python RAG
service that does extraction, chunking, embeddings and the Gemini calls. Tenants are separated in
Postgres row level security, so one student's documents, attempts and mistakes are unreachable from
another student's session.

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/espark-mobile.svg">
    <img src="assets/espark.svg" alt="ESpark architecture: Expo app and React web portal calling an Express API, which calls a FastAPI RAG service and Supabase" width="620">
  </picture>
</p>

[Repository](https://github.com/imutkarshh07/Espark) · no public deploy yet

### 02 / NoText

`Vanilla JS` `localStorage` `BroadcastChannel` `prototype`

<p align="center">
  <img src="assets/shots/notext.webp" alt="NoText landing page: not every conversation needs to last" width="100%">
</p>

A messaging app built around an ending. An anonymous room gets a name, a purpose, an access mode and
an expiry, and then runs against a visible countdown: a warning before it closes, a way to request
more time, and pinned decisions, tasks and polls exported as Markdown before the room locks. Around
that sits a normal chat layer with groups, search, pinning and a template system for workspaces.

A client side prototype. State lives in `localStorage` and syncs across tabs through a
`BroadcastChannel`, and there is no backend yet. The feature checklist in the repo is explicit about
what is real and what is still UI.

[Repository](https://github.com/imutkarshh07/NoText)

### 03 / Focus League

`Vanilla JS` `Vercel` `Postgres` `PWA`

<p align="center">
  <img src="assets/shots/focus-league.webp" alt="Focus League timer page with a running clock, focus categories and today's board" width="100%">
</p>

An anonymous focus timer with a daily and weekly leaderboard. No accounts and no names: each browser
gets a random tag like `Anon K7QF` and the board only ever shows hours. Time is stamped by the
server, so editing the page or the system clock changes nothing, and a session that dies mid run is
credited up to its last heartbeat instead of disappearing.

Built for a study group that wanted consistency without turning studying into a social network.

[Live](https://focus-league-app.vercel.app) · [Repository](https://github.com/imutkarshh07/focus-league)

### 04 / Fasal Saathi

`Vanilla JS` `Node proxy` `Gemini vision` `Open-Meteo` `Hindi-first`

<p align="center">
  <img src="assets/shots/fasal-saathi.webp" alt="Fasal Saathi Hindi landing page with district, land type, irrigation and season inputs" width="100%">
</p>

A flood aware crop advisor for Bihar smallholders. A farmer picks district, land type, irrigation and
season, photographs a Soil Health Card, and gets three ranked crops with flood tolerance ratings and
a month by month sowing calendar, written in simple Hindi.

The flood score is a transparent blend of the district's BSDMA class, live elevation, distance to the
nearest major river and forecast rain. The Gemini call is constrained to a curated set of ICAR, IRRI
and KVK notes and has to answer in a fixed JSON shape, so the advice stays grounded. A ~40 KB static
page with the API key held server side, built to open on a basic phone.

Solo build at PromptWars x Quad Patna, AgriTech Bihar track.

[Live](https://fasal-saathi-eight.vercel.app/) · [Repository](https://github.com/imutkarshh07/fasal-saathi)

### 05 / BCL

`React` `with Sanny` `source link pending`

<p align="center">
  <img src="assets/shots/bcl.webp" alt="BCL home page: the OWN THE GAME hero, a next match card with a live countdown, and the match venue" width="100%">
</p>

A league management website for box cricket, built with [Sanny](https://github.com/Sanny1921):
homepage and match information, live matches and match countdowns, teams and players, leaderboards
and rankings, an auction and bidding interface, and admin and scorer interfaces.

Collaborative build. I worked on the website development and the UI. Repository link to follow.

[Live](https://box-cricket-league.onrender.com) · Repository pending

### 06 / Valor Cup

`Next.js` `MongoDB` `Vercel Blob` `ongoing`

<p align="center">
  <img src="assets/shots/valor-cup.webp" alt="Valor Cup home page with season banner, points table and latest results" width="100%">
</p>

The inter team sports league platform for Quad AI School, Patna: teams, fixtures, points tables,
results, player profiles, stats and a gallery, with an admin panel for the people running the league.
Fixtures and live scorecards appear once they are published for the season.

Built with [Sanny](https://github.com/Sanny1921) and still being built. My work has been on the
frontend, mostly on how fast the pages arrive on a phone.

[Live](https://valorcup.vercel.app)

<br>

<p><code>03 / STACK</code></p>

## Tools I've shipped with

<p align="center">
  <img src="https://skillicons.dev/icons?i=js,ts,react,nextjs,nodejs,express,python,postgres,supabase,mongodb,git,vercel,html,css&perline=7&theme=dark" alt="JavaScript, TypeScript, React, Next.js, Node.js, Express, Python, PostgreSQL, Supabase, MongoDB, Git, Vercel, HTML, CSS">
</p>

<p align="center"><code>also: FastAPI · ChromaDB · Gemini API · Open-Meteo · service workers</code></p>

<br>

<p><code>04 / CURRENTLY EXPLORING</code></p>

## What I'm learning right now

```txt
$ ls -1 ~/learning

advanced-javascript
  the language underneath the frameworks
frontend-engineering
  rendering, performance, design systems
backend-development
  APIs, auth, data modelling
ai-applications
  retrieval, prompting, useful apps
cybersecurity
  web app security, OWASP top 10
ethical-hacking
  recon, labs, how attacks work
linux-networking
  the layer everything else runs on
```

<br>

<p><code>05 / HACKATHONS & COLLABORATION</code></p>

## Built under a clock, and with other people

Most of what I know about shipping came from these.

**PromptWars x Quad Patna**, December 2026. The problem statement dropped on the day and the clock
gave everyone three hours. I went solo on the AgriTech Bihar track and shipped
[Fasal Saathi](https://github.com/imutkarshh07/fasal-saathi): soil card reading, a flood risk model
and a Hindi crop calendar, built and deployed inside the window. The lesson was not about writing
code faster, it was about deciding what to leave out.

**Valor Cup**, with [Sanny](https://github.com/Sanny1921). A real product with real users on campus,
which is a different kind of pressure: seasons, teams, an admin panel and a phone page that has to
open quickly on campus wifi.

**BCL**, also with Sanny. A collaborative build for a box cricket league, where I worked on the website
development and the UI.

<br>

<p><code>06 / ANALYTICS</code></p>

## The graph so far

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=imutkarshh07&show_icons=true&include_all_commits=true&hide=prs,issues,contribs&bg_color=050B16&title_color=1677FF&icon_color=00C8FF&text_color=EAF2FF&border_color=172A43" alt="GitHub statistics for imutkarshh07">
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=imutkarshh07&layout=compact&langs_count=8&bg_color=050B16&title_color=1677FF&text_color=EAF2FF&border_color=172A43" alt="Most used languages for imutkarshh07">
</p>

<p align="center">
  <img width="60%" src="https://streak-stats.demolab.com?user=imutkarshh07&background=050B16&border=172A43&stroke=172A43&ring=1677FF&fire=00C8FF&currStreakNum=EAF2FF&sideNums=EAF2FF&currStreakLabel=00C8FF&sideLabels=8B9BB4&dates=8B9BB4" alt="Contribution streak for imutkarshh07">
</p>

<br>

<p><code>07 / END OF FILE</code></p>

<h3 align="center">Still learning. Still building. Still shipping.</h3>

<p align="center">Let's build something meaningful.</p>

<p align="center">
  <a href="https://github.com/imutkarshh07">GitHub</a> ·
  <a href="https://www.linkedin.com/in/utkarsh-mishra-2a16653ab/">LinkedIn</a>
</p>
