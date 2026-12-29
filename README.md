<div align="center">

<h3><code>sarath@github ~ $ whoami</code></h3>

<img src="./info-card.svg" width="700" alt="Sarath Sasi, Senior iOS Engineer and Tech Lead" />

<p><b>Senior iOS engineer for payments</b> · EMV &amp; NFC · Apple Pay provisioning · SDKs shipped as XCFrameworks · Doha, Qatar</p>

<p>
  <a href="https://sarathsasi.ardiva.net/"><img src="https://img.shields.io/badge/Portfolio-sarathsasi.ardiva.net-111827?style=for-the-badge&logo=safari&logoColor=white" alt="Portfolio" /></a>
  <a href="https://ardiva.net/"><img src="https://img.shields.io/badge/Ardiva-Qatar%20Tech%20Jobs-0F766E?style=for-the-badge&logo=safari&logoColor=white" alt="Ardiva" /></a>
  <a href="https://www.linkedin.com/in/sarath-sasi-ios/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://stackoverflow.com/users/4264233/sarath-sasi"><img src="https://img.shields.io/badge/Stack%20Overflow-Profile-F58025?style=for-the-badge&logo=stackoverflow&logoColor=white" alt="Stack Overflow" /></a>
  <a href="mailto:sarathspkum@gmail.com"><img src="https://img.shields.io/badge/Email-Say%20hello-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

</div>

---

### 👋 About

Senior iOS engineer and tech lead based in **Doha, Qatar**, with **11 years** building mobile apps and SDKs. My focus is **payments and banking** in **Swift and SwiftUI**: EMV and NFC flows, Apple Pay card provisioning, and a point-of-sale SDK that achieved **100% Worldpay certification compliance**.

I also ship cross-platform with **Flutter**, work across Android where needed, and build backend services and web products — including [Ardiva](https://ardiva.net/), a verified Qatar tech jobs portal I run on Cloudflare Workers + D1.

- 🏦 Payments and fintech: EMV, NFC contactless, card terminals (Ingenico, BLE), Apple Pay (PassKit)
- 📦 SDK design: XCFrameworks, modular architecture, reusable libraries
- 🔐 Secure apps: OAuth2 / OIDC with PKCE, secure transaction flows
- 🌐 Building in public: [portfolio](https://sarathsasi.ardiva.net/) · [Ardiva — Qatar tech jobs](https://ardiva.net/)
- 🤝 Open to interesting freelance work and conversations about mobile engineering

---

### 🛠️ Tech stack

<div align="center">

<!-- Icons from skillicons.dev. Add or remove only what you want to be hired for. -->
<img src="https://skillicons.dev/icons?i=swift,apple,flutter,dart,kotlin,go,postgres,svelte,cloudflare,docker,git,githubactions&perline=12" alt="Tech stack" />

</div>

| Area | What I use |
| :-- | :-- |
| **iOS** | Swift, SwiftUI, UIKit, Objective-C, Combine, async/await, XCTest, XCFrameworks, PassKit |
| **Payments** | EMV chip and NFC, card terminal integration, Worldpay certification, Apple Pay |
| **Architecture** | Modular apps, MVVM, clean architecture, SDK and framework design |
| **Cross-platform** | Flutter, Dart, Kotlin, Jetpack Compose |
| **Backend and tooling** | Go, PostgreSQL, SvelteKit, Cloudflare Workers + D1, Docker, OAuth2 / OIDC, WebRTC / LiveKit |

---

### 🌱 Open source

Small, root-cause fixes that come with tests and follow each project's conventions (changelogs, changesets, docs).

**Merged**
- [VeryGoodOpenSource/very_good_cli#1898](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1898): `very_good create` now reports a failed post-generation step (for example `pub get`) with a clear recovery message and a non-zero exit code, instead of crashing with a raw `ProcessException`. Merged to `main`.
- [ReactiveX/rxdart#821](https://github.com/ReactiveX/rxdart/pull/821): fixed `switchMap` stalling after pause/resume on broadcast sources by forwarding each listener's pause/resume to its sink. Six-line fix plus regression tests for `StreamController.broadcast` and `PublishSubject`. Merged to the `integration/pr-821` branch, pending release.

**In review**
- [yonaskolb/XcodeGen#1693](https://github.com/yonaskolb/XcodeGen/pull/1693): scheme `run.executable` can reference a target in another project (`Project/Target`) instead of silently falling back to the first build target (#1258).
- [felangel/bloc#5033](https://github.com/felangel/bloc/pull/5033): new `prefer_bloc_provider` lint rule for `bloc_lint`, with tests and docs.
- [langchain-ai/langchainjs#12615](https://github.com/langchain-ai/langchainjs/pull/12615): `JsonOutputParser` throws `OutputParserException` on invalid JSON, so retry and fallback handlers can catch it.
- [noemica-io/open-claude-in-chrome#60](https://github.com/noemica-io/open-claude-in-chrome/pull/60): native host hardening (path-traversal-safe disk writes, bounded framing buffers, request routing that expires stale entries).
- [Milad-Akarie/auto_route_library#2358](https://github.com/Milad-Akarie/auto_route_library/pull/2358): skip the optional `Key` parameter in generated routes.

---

### 📌 Selected work

Details on my [portfolio](https://sarathsasi.ardiva.net/#work). The client work below is under NDA, so the code isn't public. I'm happy to walk through the architecture and design decisions on a call.

| Project | What it is | Stack |
| :-- | :-- | :-- |
| **Card-present payments SDK** | Point-of-sale SDK shipped as XCFrameworks so partner apps can accept card payments. Passed Worldpay certification and drives an Ingenico terminal over BLE for EMV chip and NFC tap. | Swift, XCFrameworks, BLE, EMV, NFC |
| **Card management and Apple Pay provisioning** | Card management app for credit union cardholders (balances, alerts, card on/off) with a native Apple Pay provisioning plugin for adding cards to Apple Wallet. | Swift, PassKit, Objective-C, Ionic Cordova |
| **[Ardiva](https://ardiva.net/)** | Verified Qatar tech jobs portal — search, company pages, saved jobs and daily-checked listings, plus a tech jobs blog. | Cloudflare Workers, D1, JavaScript |
| **Secure government messaging** | High-security internal messaging platform forked from Signal, with username-only identity and an in-house MDM that keeps device data in country. | Swift, SwiftUI, Signal Protocol, NanoMDM |
| **Push-to-talk platform, next generation** | Architecture audit of a field-operations voice estate and a replacement design on a WebRTC SFU with floor control, priority interruption and recording. | Go, LiveKit, WebRTC, QUIC, NATS |
| **Multi-tenant control plane** | Isolated tenant stacks managed by a central control plane, with tenant lifecycle management and a bilingual English/Arabic operations console. | Go, Chi, PostgreSQL, SvelteKit, TypeScript |

---

<!--
  Uncomment each section once its links exist.

### 🔭 Code you can inspect

| Repo | What it shows |
| :-- | :-- |
| [swift-emv-tlv](https://github.com/sarathdev/swift-emv-tlv) | EMV BER-TLV parser, tag dictionary and APDU builders, tested against EMVCo examples |
| [applepay-provisioning-demo](https://github.com/sarathdev/applepay-provisioning-demo) | SwiftUI in-app provisioning flow with a Go mock issuer |

### ✍️ Writing

- Why switchMap stalled after pause/resume on broadcast streams (rxdart #821)
- How Ardiva runs on Cloudflare Workers + D1
-->

<div align="center">

<h3><code>sarath@github ~ $ gh contributions --last-year</code></h3>

<img src="./contrib-heatmap.svg" width="860" alt="Contribution heatmap for the last year" />

<br />

<a href="https://github.com/sarathdev?tab=repositories">Browse all repositories →</a>

</div>

<!--
  The two SVGs are generated, not hand-drawn:

    python scripts/make_info_card.py           # -> info-card.svg
    python scripts/fetch_contributions.py      # public calendar -> data/contributions.json
    python scripts/render_heatmap_svg.py       # -> contrib-heatmap.svg

  The info card only changes when the details change.
  .github/workflows/update-profile-art.yml refreshes the heatmap daily.
-->
