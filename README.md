# NoiseBlocker - Zoho Cliq Smart Notification Filter Bot

This project is a starter implementation of the **NoiseBlocker** bot: it collects messages from Zoho Cliq channels, prioritizes and summarizes them, and posts periodic digests.

## Features
- Collects messages from Cliq via webhook (`/cliq`)
- Hourly digest (scheduler) with optional OpenAI summarization
- Focus mode per channel (pause digests)
- Set custom keywords per channel
- Manual digest trigger (`/digest`)
- Simple local persistence to `messages_store.json`

## Prerequisites
- Python 3.10+
- A Zoho Cliq bot with webhook URL and bot token
- (Optional) OpenAI API key for improved summaries

## Quick start
1. Clone or copy project files into `noiseblocker-bot/`.
2. Create a `.env` file with keys (see sample `.env`).
3. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   .venv\Scripts\activate      # Windows
