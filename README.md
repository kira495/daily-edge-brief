# Daily Edge Brief

A perpetual research agent that discovers and summarizes cutting-edge developments in AI, Crypto/Web3, and Markets/Finance. Designed to surface high-signal, technical content — not mainstream news.

## How It Works

```
RSS Feeds ──┐
arXiv API ──┤                                          ┌─ reports/YYYY-MM-DD.md
DuckDuckGo ─┼─→ Rank & Dedup ─→ Summarize ─→ Render ─┼─ LATEST.md
GitHub ─────┘                                          ├─ Email (optional)
                                                       └─ Telegram (optional)
```

**Zero API keys required** for basic operation. LLM keys (OpenAI/Anthropic) upgrade summary quality but aren't needed.

## Quick Start (Local)

```bash
# Clone and install
git clone <your-repo-url> && cd research
pip install -r requirements.txt

# Run
python -m edgebrief run --daily

# Run with verbose logging
python -m edgebrief run --daily -v
```

The report appears in `reports/YYYY-MM-DD.md` and `LATEST.md`.

## GitHub Actions (Automated Daily Runs)

The included workflow runs every day at **08:00 Dubai time (04:00 UTC)**.

### Setup

1. Push this repo to GitHub.
2. Go to **Settings → Actions → General** and ensure "Read and write permissions" is enabled under "Workflow permissions".
3. (Optional) Add secrets for enhanced features:

| Secret | Purpose |
|---|---|
| `OPENAI_API_KEY` | LLM-powered summaries (uses gpt-4o-mini) |
| `ANTHROPIC_API_KEY` | Alternative LLM (uses claude-haiku-4) |
| `TELEGRAM_BOT_TOKEN` | Telegram push notifications |
| `TELEGRAM_CHAT_ID` | Telegram chat to send to |
| `SMTP_HOST` | Email delivery |
| `SMTP_PORT` | Email port (default 587) |
| `SMTP_USER` | Email username |
| `SMTP_PASS` | Email password |
| `EMAIL_TO` | Recipient address |

4. The workflow also supports **manual dispatch** — click "Run workflow" in the Actions tab anytime.

### Cron Explanation

```
0 4 * * *
│ │ │ │ │
│ │ │ │ └─ every day of week
│ │ │ └─── every month
│ │ └───── every day of month
│ └─────── 04:00 UTC
└───────── minute 0

04:00 UTC = 08:00 Dubai (UTC+4, no DST)
```

## Configuration

Edit `config.yaml` to customize:

- **Topics & keywords** — what to search for (and what to exclude)
- **Watchlist** — specific tickers, coins, and themes to track
- **Intensity** — `light` (3 items/section), `standard` (5), `deep` (8)
- **Output format** — `markdown`, `html`, or `both`
- **Source allow/deny lists** — control which domains are included

## Telegram Setup

1. Message [@BotFather](https://t.me/BotFather) on Telegram → `/newbot` → get your token
2. Send a message to your bot, then visit `https://api.telegram.org/bot<TOKEN>/getUpdates` to find your `chat_id`
3. Set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` as GitHub secrets
4. Set `telegram.enabled: true` in `config.yaml`

The bot sends the TL;DR section each morning.

## Email Setup (Optional)

Works with any SMTP provider (Gmail, Fastmail, Amazon SES, etc.).

Set the five SMTP secrets listed above and set `email.enabled: true` in `config.yaml`.

## Architecture

```
edgebrief/
├── __main__.py          # CLI entry point
├── config.py            # Config loading
├── state.py             # SQLite dedup state
├── discovery/
│   ├── rss.py           # RSS feed fetcher
│   ├── search.py        # DuckDuckGo web search
│   ├── arxiv.py         # arXiv API client
│   └── github_trending.py  # GitHub trending scraper
├── ranking.py           # Scoring, classification, dedup
├── summarize.py         # Extractive or LLM summarization
├── render.py            # Markdown & HTML output
└── notify.py            # Email & Telegram delivery
```

## Sample Output

See [`reports/2026-01-31-sample.md`](reports/2026-01-31-sample.md) for an example of the output format.

## Graceful Degradation

| Condition | Behavior |
|---|---|
| No LLM key | Uses extractive summaries (first sentence of snippet) |
| RSS feed down | Logs warning, continues with other sources |
| DuckDuckGo blocked | Logs warning, relies on RSS + arXiv |
| No SMTP creds | Skips email silently |
| No Telegram creds | Skips Telegram silently |
