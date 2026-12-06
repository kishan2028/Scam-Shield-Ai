# 🛡️ ScamShield

> **AI-powered scam detection in 20 languages** — Paste a message, upload a screenshot, or record a call. Get an instant verdict with plain-language explanations and official helplines.

[![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-1.5-4285F4?logo=google&logoColor=white)](https://ai.google.dev)
[![Vercel](https://img.shields.io/badge/Deploy-Vercel-000000?logo=vercel&logoColor=white)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fkishan2028%2FScam-Shield-Ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 🎯 Why ScamShield?

| Problem | ScamShield Solution |
|---------|---------------------|
| 🌐 **Language barriers** — Most tools English-only | **20 languages** — UI, AI analysis, and text-to-speech |
| 👵 **Too technical for vulnerable users** | **Plain language** — Written for "a 65-year-old non-technical person" |
| 🔗 **Link/phone checkers only** | **Multimodal** — Text, screenshots (OCR), voice recordings |
| 🤖 **AI hallucinations** | **Verified data** — Helplines from curated database, never AI-generated |
| 💾 **Privacy concerns** | **Zero storage** — Analyzed and discarded, no accounts needed |
| 📱 **Desktop-only tools** | **PWA + Android Share Target** — Installable, works offline, receives shared messages |

---

## ✨ Features at a Glance

### 🔍 **Three Ways to Check**
| Input Type | How It Works | Best For |
|------------|--------------|----------|
| **✉️ Text** | Paste SMS, WhatsApp, email, social media message | Quick copy-paste checks |
| **🖼️ Screenshot** | Upload chat screenshot — Gemini reads text from image | WhatsApp/Telegram conversations, images with text |
| **🎙️ Voice/Call** | Record or upload audio — Gemini transcribes & analyzes | Phone calls, voice notes, unknown callers |

### 📊 **Instant Verdict**
- **Risk Level**: 🟢 Safe • 🟠 Suspicious • 🔴 Dangerous
- **Risk Score**: 0–100 with visual meter
- **Scam Type**: Named category (e.g., "Digital Arrest", "Task Scam", "Fake KYC")
- **Summary**: One-paragraph plain-language explanation

### 🚩 **Warning Signs (Red Flags)**
Each flag points to **exact words** in the message:
```
⚠️ "Urgent action required" — Creates pressure to bypass thinking
⚠️ "Don't tell anyone" — Isolation tactic used by scammers
⚠️ "Pay to release parcel" — Legitimate customs never asks for upfront payment
```

### 🛡️ **Actionable Next Steps**
1. **Immediate**: Don't click, don't pay, don't share codes
2. **Verify**: Contact organization via official app/website (never links in message)
3. **Report**: One-tap access to official helplines for your country

### 🌍 **20 Languages Supported**
```
English, Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada,
Malayalam, Punjabi, Urdu, French, Spanish, Portuguese, Arabic,
Swahili, Yoruba, Hausa, Indonesian, Chinese
```
> **UI + AI answer + Text-to-Speech** all in your chosen language

### 💬 **AI Follow-up Chat**
After a verdict, ask questions like:
- *"I already clicked the link — am I in danger?"*
- *"They know my name and address, is it real?"*
- *"What exactly should I tell my bank?"*

**Stays on topic** • **Never asks for OTPs/PINs** • **Read aloud in your language**

### 🚨 **Emergency Mode** — "I Already Paid/Shared Details"
Step-by-step guide (20 languages, with audio):
1. 📞 Call bank **immediately** — block card/account
2. 🚔 Report fraud — **1930** (India) or local cybercrime portal
3. 🔐 Change passwords — enable 2FA everywhere
4. 📸 Preserve evidence — screenshots, call logs, transaction IDs
5. ⚠️ Beware "recovery scams" — anyone asking for money to recover funds is a scammer

### 📚 **Scam Library** — Learn Before You're Targeted
8 common scams with **warning signs** + **one-click test examples**:
| Scam Type | Key Red Flag |
|-----------|--------------|
| Digital Arrest | "Stay on video call, don't tell family" |
| Fake KYC/Bank | "Update KYC or account closes in 2 hours" |
| Task/Job Scam | "Earn ₹3000/day liking reviews — pay registration fee" |
| "Hi Mum" Family | New number, urgent money request |
| Fake Delivery | "Pay ₹199 customs duty via this link" |
| Lottery/Prize | "You won ₹25L — send Aadhaar/PAN to claim" |
| Investment/Crypto | "Guaranteed 2x returns in 30 days" |
| Utility Disconnection | "Electricity cut tonight — call this number" |

### 🎯 **Interactive Quiz** — 22 Questions
Test your scam-spotting skills with realistic messages. Get explanations for every answer. Share your score to challenge friends.

### 📲 **Installable PWA (Progressive Web App)**
- **Add to Home Screen** — works like a native app
- **Offline-first** — service worker caches shell
- **Android Share Target** — share suspicious SMS/WhatsApp directly to ScamShield
- **No app store needed** — just visit the URL

### 🛡️ **Built-in Abuse Protection**
- **Per-IP rate limiting** — prevents automated abuse
- **Daily AI budget** — protects free Gemini quota
- **Graceful fallback** — offline heuristic analyzer when budget exhausted

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        BROWSER (PWA)                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────────────┐  │
│  │  Text    │  │ Image    │  │  Audio   │  │  Language/     │  │
│  │  Input   │  │ Upload   │  │  Record  │  │  Country Select│  │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └───────┬────────┘  │
│       │             │             │                 │          │
│       └─────────────┼─────────────┼─────────────────┘          │
│                     ▼             ▼                            │
│            ┌──────────────────────────────┐                   │
│            │   POST /api/analyze          │                   │
│            │   (multipart/form-data)      │                   │
│            └──────────────┬───────────────┘                   │
└───────────────────────────│───────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                              │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Rate Limiter  →  Input Validator  →  Model Router       │  │
│  └────────────────────────────┬─────────────────────────────┘  │
│                               │                                 │
│              ┌────────────────┼────────────────┐                │
│              ▼                ▼                ▼                │
│       ┌────────────┐  ┌────────────┐  ┌────────────┐          │
│       │  Gemini    │  │  Gemini    │  │  Offline   │          │
│       │  Flash-Lite│  │  Flash/Pro │  │  Heuristics│          │
│       │  (fastest) │  │  (fallback)│  │  (last)    │          │
│       └─────┬──────┘  └─────┬──────┘  └─────┬──────┘          │
│             │               │               │                   │
│             └───────────────┼───────────────┘                   │
│                             ▼                                   │
│                   ┌──────────────────┐                          │
│                   │  Response        │                          │
│                   │  Normalizer      │                          │
│                   │  (bounds check,  │                          │
│                   │   sanitize)      │                          │
│                   └────────┬─────────┘                          │
│                            │                                    │
│                            ▼                                    │
│                   ┌──────────────────┐                          │
│                   │  Verified        │                          │
│                   │  Helplines       │                          │
│                   │  (per country)   │                          │
│                   └──────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
```

### Key Design Decisions
| Decision | Rationale |
|----------|-----------|
| **FastAPI + Mangum** | Async, type-safe, serverless-ready (Vercel, AWS Lambda) |
| **Gemini Multimodal** | Single model handles text, vision, audio — no pipeline complexity |
| **Structured Output (JSON Schema)** | Guaranteed schema compliance, no parsing errors |
| **Prompt Fencing + System Instructions** | Injection-resistant; user content treated as data only |
| **Model Rotation with Cooldown** | Auto-skips rate-limited/busy models; keeps demo responsive |
| **Offline Heuristic Fallback** | Always works, even without API key or quota |
| **Static Helpline Database** | Zero hallucination risk for critical safety info |

---

## 🚀 Quick Start

### Prerequisites
- **Python 3.12+**
- **Google Gemini API Key** — free from [Google AI Studio](https://aistudio.google.com/apikey)

### Local Development
```bash
# 1. Clone & enter
git clone https://github.com/kishan2028/Scam-Shield-Ai.git
cd Scam-Shield-Ai

# 2. Virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# 5. Run server
uvicorn app.main:app --reload
```

Open **http://localhost:8000** 🎉

> **No API key?** The app runs in **offline mode** using rule-based heuristics — still catches common patterns!

### Run Tests
```bash
pip install pytest httpx
pytest -q --cov=app --cov-report=term-missing
```

---

## ☁️ Deployment

### Option 1: Vercel (Recommended — Free Tier)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fkishan2028%2FScam-Shield-Ai)

1. Fork this repo
2. Click **Deploy with Vercel** above (or import in Vercel dashboard)
3. Add Environment Variable: `GEMINI_API_KEY` = your key
4. Deploy — automatic HTTPS, global CDN, serverless functions

**Why Vercel?**
- ✅ Zero-config FastAPI via `vercel.json`
- ✅ Edge caching for static assets (`/static/*`, `/icons/*`)
- ✅ Automatic scaling to zero (no cold-start cost on hobby tier)
- ✅ Custom domains, preview deployments, analytics built-in

### Option 2: Render (Free Web Service)
1. New → **Blueprint** → connect this repo
2. Add `GEMINI_API_KEY` in Environment Variables
3. Apply — uses `render.yaml` for config

### Option 3: Google Cloud Run
```bash
gcloud run deploy scamshield \
  --source . \
  --region asia-south1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=YOUR_KEY
```

### Option 4: Docker (Anywhere)
```bash
docker build -t scamshield .
docker run -p 8000:8000 -e GEMINI_API_KEY=YOUR_KEY scamshield
```

---

## 🔧 Configuration

### Environment Variables
| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GEMINI_API_KEY` | Yes* | — | Google Gemini API key from AI Studio |
| `GEMINI_MODEL` | No | — | Override primary model (e.g., `gemini-1.5-flash`) |
| `GEMINI_MODELS` | No | `gemini-1.5-flash,gemini-1.5-pro` | Comma-separated fallback chain |
| `VERCEL` | Auto | — | Set to `1` on Vercel (disables static mount) |

> *Optional — app works offline without it

### Customize Helplines
Edit `app/helplines.py` — add your country's official reporting channels:
```python
HELPLINES["YOUR_COUNTRY_CODE"] = {
    "name": "Country Name",
    "items": [
        {"label": "Cybercrime Helpline", "value": "123-456-789", "href": "https://..."},
        {"label": "Police", "value": "100", "href": ""},
    ]
}
```

### Add Languages
1. Add to `LANGUAGES` set in `app/main.py`
2. Add translations to `app/emergency_i18n.json`
3. Update `static/index.html` language `<select>` options

---

## 📁 Project Structure

```
scamshield/
├── api/
│   └── index.py              # Vercel serverless entry point (Mangum)
├── app/
│   ├── __init__.py
│   ├── main.py               # FastAPI app, routes, static file serving
│   ├── analyzer.py           # Gemini integration, prompt engineering, normalization
│   ├── heuristics.py         # Offline rule-based analyzer (fallback)
│   ├── prompts.py            # System prompts, JSON schemas, templates
│   ├── helplines.py          # Verified helpline database (per country)
│   ├── emergency.py          # Emergency mode logic + translations
│   ├── emergency_i18n.json   # 20-language emergency steps
│   └── ratelimit.py          # Per-IP sliding window rate limiter
├── static/
│   ├── index.html            # Main PWA shell
│   ├── app.js                # All frontend logic (checker, quiz, library, chat)
│   ├── styles.css            # Light/dark theme, responsive, accessible
│   ├── sw.js                 # Service worker (offline caching)
│   ├── manifest.webmanifest  # PWA manifest (installable, share target)
│   └── icons/                # PWA icons (192, 512, maskable)
├── samples/                  # Demo files for testing
├── tests/
│   └── test_app.py           # Basic endpoint tests
├── docs/                     # Additional documentation
├── .env.example              # Template for environment variables
├── .vercelignore             # Files excluded from Vercel deployment
├── vercel.json               # Vercel configuration
├── render.yaml               # Render Blueprint config
├── Dockerfile                # Container image
├── requirements.txt          # Python dependencies
└── PROJECT_EVALUATION.md     # Comprehensive project assessment
```

---

## 🧪 Testing the Demo

Use the `samples/` folder for quick testing:

| File | Tab to Use | Expected Result |
|------|------------|-----------------|
| `electricity_scam.png` | 🖼️ Screenshot | 🔴 Dangerous — Utility disconnection scam |
| `fake_bank_call.wav` | 🎙️ Voice | 🔴 Dangerous — Fake bank OTP request |
| `task_scam_conversation.png` | 🖼️ Screenshot | 🔴 Dangerous — Task scam conversation |

---

## 🔒 Privacy & Security

| Aspect | Implementation |
|--------|----------------|
| **Data Storage** | ❌ None — messages analyzed in-memory, immediately discarded |
| **User Accounts** | ❌ None — no authentication, no tracking |
| **Analytics** | ❌ None — no Google Analytics, no third-party scripts |
| **Helplines** | ✅ Curated static data — never AI-generated |
| **Rate Limiting** | ✅ Per-IP, in-memory, auto-cleanup |
| **AI Budget** | ✅ Daily limit — prevents quota exhaustion |
| **Input Validation** | ✅ MIME allowlist, 8MB max, length limits |
| **Prompt Injection** | ✅ Fenced delimiters, system instruction to ignore instructions in data |

---

## ♿ Accessibility (WCAG 2.1 AA)

| Criterion | Status | Notes |
|-----------|--------|-------|
| **Color Contrast** | ✅ | 12.8:1–16.2:1 (text), 5.2:1–9.1:1 (UI) — both light/dark |
| **Keyboard Navigation** | ✅ | All interactive elements focusable, visible focus rings |
| **Screen Readers** | ✅ | Semantic HTML, `aria-live` on results, `aria-label` on icon buttons |
| **Text Resize** | ✅ | `rem`/`clamp()` units, works at 200% zoom |
| **Language Declaration** | ⚠️ | Page `lang="en"` — dynamic update on language select (planned) |
| **Reduced Motion** | ✅ | Respects `prefers-reduced-motion` |

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Quick Contribution Ideas
- 🌐 Add new language translations (`emergency_i18n.json`, helplines)
- 🎯 Add quiz questions (`static/app.js` → `QUIZ` array)
- 📚 Add scam types to library (`static/app.js` → `SCAM_LIBRARY`)
- 🐛 Fix bugs / improve heuristics (`app/heuristics.py`)
- ♿ Improve accessibility
- 📝 Improve documentation

### Development Workflow
```bash
# 1. Fork & clone your fork
git clone https://github.com/YOUR_USERNAME/Scam-Shield-Ai.git

# 2. Create feature branch
git checkout -b feat/amazing-feature

# 3. Make changes, test locally
uvicorn app.main:app --reload

# 4. Run tests
pytest -q

# 5. Commit & push
git commit -m "feat: add amazing feature"
git push origin feat/amazing-feature

# 6. Open Pull Request
```

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- **Google Gemini** — Multimodal AI that makes this possible
- **FastAPI** — Modern, fast web framework
- **Vercel** — Seamless serverless deployment
- **Inter font** — Beautiful, readable typography
- **Open source community** — For inspiration and tools

---

## 📞 Support & Feedback

- **Issues**: [GitHub Issues](https://github.com/kishan2028/Scam-Shield-Ai/issues)
- **Discussions**: [GitHub Discussions](https://github.com/kishan2028/Scam-Shield-Ai/discussions)
- **Security**: Email security concerns privately (see SECURITY.md)

---

## 🌟 Star History

If ScamShield helps you or someone you know, please consider giving it a ⭐ — it helps others discover the project!

[![Star History Chart](https://api.star-history.com/svg?repos=kishan2028/Scam-Shield-Ai&type=Date)](https://star-history.com/#kishan2028/Scam-Shield-Ai&Date)

---

<div align="center">

**Made with ❤️ to help everyone stay safe from scams**

*ScamShield is a helper, not a guarantee. When in doubt, contact the organization through its official channel.*

</div>
