# 🛡️ SiteBlocker — AI-Powered Focus & Productivity Tool

A Python productivity tool that blocks distracting websites on a custom schedule, sends SMS accountability alerts via Twilio, and will soon let you control everything by just talking to an AI.

> 🚧 **Active Development** — Core blocking + Twilio SMS working. AI voice interface and React dashboard coming soon.

---

## 💡 The Idea

Most site blockers are dumb and rigid. SiteBlocker is being built to be conversational:

> *"Block YouTube and Reddit from 9am to 6pm on weekdays and text me if I try to visit them"*

Just say it. The AI figures out the schedule, updates the block list, and keeps you accountable.

---

## ✨ Features

### ✅ Working Now
- **Scheduled site blocking** — blocks domains during focus hours via hosts file manipulation
- **Twilio SMS alerts** — sends accountability texts when blocked sites are attempted
- **Config-driven setup** — customize blocked sites and schedules easily
- **OS-level blocking** — works across all browsers, no extension needed

### 🔄 In Progress
- **AI natural language interface** — chat with GPT to set schedules conversationally
- **React frontend dashboard** — visual block list manager and schedule builder

### 📋 Planned
- Focus session analytics and stats
- Browser extension
- Cross-platform packaging (Windows, macOS, Linux)
- Mobile push notifications

---

## 🗺️ Roadmap

| Phase | Feature | Status |
|-------|---------|--------|
| 1 | Core site blocking engine | ✅ Done |
| 1 | Twilio SMS accountability alerts | ✅ Done |
| 2 | OpenAI natural language commands | 🔄 In Progress |
| 2 | Conversational schedule setup | 🔄 In Progress |
| 3 | React frontend dashboard | 📋 Planned |
| 3 | Focus analytics + session history | 📋 Planned |
| 4 | Browser extension | 📋 Planned |

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Core blocking | Python (hosts file) |
| Scheduling | Python scheduler |
| SMS alerts | Twilio API |
| AI interface *(coming)* | OpenAI GPT API |
| Frontend *(coming)* | React, TailwindCSS |
| Backend API *(coming)* | FastAPI |

---

## 📁 Project Structure

```
SiteBlocker/
├── app/
│   └── Backend/
│       ├── blocker/
│       │   ├── main.py        # Entry point
│       │   ├── block.py       # Hosts file manipulation
│       │   ├── config.py      # Site list + schedule config
│       │   ├── state.py       # Blocking state management
│       │   └── notifier.py    # SMS notification logic
│       └── Twilio/
│           └── notifier.py    # Twilio integration
├── requirements.txt
└── .env.example
```

---

## ⚙️ Getting Started

### Prerequisites
- Python 3.9+
- Twilio account (free trial works)
- Admin/root privileges (required for hosts file editing)

### Installation

```bash
git clone https://github.com/venom11-coder/SiteBlocker.git
cd SiteBlocker
pip install -r requirements.txt
cp .env.example .env   # Add your Twilio credentials
```

### Environment Variables

Create a `.env` file:

```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1xxxxxxxxxx
YOUR_PHONE_NUMBER=+1xxxxxxxxxx
```

### Run

```bash
# Must run as administrator (Windows) or sudo (Mac/Linux)
python app/Backend/blocker/main.py
```

---

## 🤖 Coming Soon — AI Interface

The next major feature will let you control SiteBlocker entirely through natural language:

```
You: "Block social media every weekday from 9am to 5pm"
AI:  "Done — blocked Twitter, Instagram, Reddit, TikTok, YouTube Mon-Fri 9am-5pm.
      I'll text you if you try to access them."

You: "Add Netflix to the list"
AI:  "Added Netflix to your focus block."

You: "Take a 30 minute break"
AI:  "Unblocking everything for 30 minutes. I'll re-enable at 2:30pm."
```

---

## 👨‍💻 Developer

**Aman Sharma** — CS Student @ Western University
[LinkedIn](https://www.linkedin.com/in/aman-software-dev/) · [Portfolio](https://aman-portfolio-three-xi.vercel.app/) · [GitHub](https://github.com/venom11-coder)
