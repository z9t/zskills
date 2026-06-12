# Macdaddy (Dr Tim's Mac mini) — Hardware & Setup Specs

## Hardware
- Apple M2, 24GB RAM, 8 cores
- 926GB SSD (~275GB free as of 31 May 2026)
- macOS 25.3
- Static IP: 192.168.4.45 (on 192.168.4.0/22 home network)
- User: timoshaughnessy
- SSH key: minidad_id_ed25519

## Installed Tools
- Hermes v0.2.0 (at ~/.hermes/hermes-agent/venv/bin/hermes)
- Python 3.9 (system) + 3.11 (Hermes venv)
- Ollama 0.24.0 (at /Applications/Ollama.app/Contents/Resources/ollama)
  - Must start manually: `nohup ollama serve &`
  - Model: llama3.2:3b (2GB) — good for concept grouping
- Node.js v22 via nvm (not homebrew)
  - `export NVM_DIR="$HOME/.nvm" && [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"`
- qmd 2.5.3 via `npm install -g @tobilu/qmd`
  - Collections at ~/know/qmd-index/

## Profiles (8 as of 31 May)
- deepseek, gpt55, grok, minimax27, scout (original)
- clim, eva, cass (deployed 31 May)

## Key Services
- 1Password (running, Helper process active)
- Pi at 192.168.4.75 (Home Assistant, InfluxDB, Docker)
- Yahoo email: timoos2@yahoo.com (SMTP + IMAP)

## Knowledge Store
- ~/know/tim-knowledge-store/ — 14 topic files for lmbook import
- ~/know/reference-books/ — 28 practical guides + books
- ~/know/reference-papers/ — academic papers
- ~/.hermes/tim-context.db — 16,060 indexed messages + 2,934 emails
