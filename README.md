# 🔎 sp

> A lightweight terminal search tool powered by Wikipedia — with optional inline image rendering in Kitty.

`sp` lets you search directly from your terminal without opening a browser.

    sp tom hardy
    sp capital of japan
    sp how many wars between india and pakistan

Clean. Fast. Zero AI. Zero tracking.

---

## ✨ Features

- ⚡ Fast Wikipedia-powered search
- 🧠 Smart result ranking (aggregation-aware for count queries)
- 🖼️ Inline image rendering in Kitty terminal
- 🖥️ Works in any terminal (text-only outside Kitty)
- 📦 Standalone binary (no Python required for users)
- 🔒 No telemetry, no accounts, no API keys

---

## 📦 Installation (Recommended)

Install using the official install script:

    curl -fsSL https://raw.githubusercontent.com/RHroot/sp/main/install.sh | bash

This will:

- Download the latest binary
- Install it to ~/.local/bin/sp
- Make it executable

Then run:

    sp tom hardy

---

## 🛠 Manual Installation (Binary)

1. Go to:
   https://github.com/RHroot/sp/releases

2. Download the latest `sp` binary.

3. Move it into your PATH:

   chmod +x sp
   mv sp ~/.local/bin/sp

Ensure ~/.local/bin is in your PATH:

    echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc

Restart your terminal.

---

## 🧪 Build From Source (Developer Mode)

If you want to build it yourself:

### 1️⃣ Clone the repository

    git clone https://github.com/RHroot/sp.git
    cd sp

### 2️⃣ Create virtual environment

    python -m venv .venv
    source .venv/bin/activate

### 3️⃣ Install dependency

    pip install requests

### 4️⃣ Run directly

    python search.py "tom hardy"

---

## 📦 Build Standalone Binary

To generate the distributable executable:

    pip install pyinstaller
    pyinstaller --onefile --name sp --strip --clean search.py

Output binary will be in:

    dist/sp

This binary contains:

- Python runtime
- requests
- All required dependencies bundled
- No external runtime requirements

---

## 🖥 Terminal Compatibility

| Terminal       | Text Output | Image Rendering |
| -------------- | ----------- | --------------- |
| Kitty          | ✅          | ✅              |
| Kitty + tmux   | ✅          | ✅              |
| Alacritty      | ✅          | ❌              |
| GNOME Terminal | ✅          | ❌              |
| SSH sessions   | ✅          | ❌              |

Image rendering works only in Kitty via `kitty +kitten icat`.

---

## ⚙ How It Works

1. Query may be rewritten for special cases (e.g. count-type questions).
2. Wikipedia Search API is queried.
3. Top results are ranked:
   - Prefers aggregation pages like “Wars and conflicts”
   - Boosts pages containing numerical data when relevant
4. Wikipedia REST Summary API fetches the best match.
5. If running inside Kitty:
   - Attempts to render thumbnail
   - Falls back to media API if needed

No scraping.  
No headless browser.  
Pure API usage.

---

## 🔍 Example

    sp how many wars between india and pakistan

Output:

    ============================================================
    India–Pakistan wars and conflicts
    ============================================================
    Since the partition of British India in 1947...
    ============================================================

---

## 📁 Project Structure

    sp/
    ├── search.py
    ├── install.sh
    ├── README.md
    └── .gitignore

Build artifacts (dist/, build/, .venv/) are ignored.

---

## 🧱 Dependencies

For source usage:

- Python ≥ 3.8
- requests

For binary usage:

- Linux x86_64
- No dependencies required

---

## 🤝 Contributing

Contributions are welcome.

If you’d like to improve `sp`, you can:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Open a Pull Request

If you discover an issue:

- Open a GitHub Issue describing the problem clearly
- Include terminal type, architecture, and reproduction steps

If you experiment with improvements on your fork and develop a better solution, feel free to submit a PR or discuss it in Issues.

---

## 🛠 Troubleshooting

If something does not work:

- Confirm you are using the latest release
- Verify your architecture is Linux x86_64
- Try rebuilding locally from source

If you still encounter problems:

- Open a GitHub Issue for tracking and discussion.

For other matters, you may reach out via the public email listed on my GitHub profile.

---

## 💡 Development Philosophy

`sp` is designed to remain:

- Lightweight
- Minimal dependency
- Fast
- Terminal-first
- AI-free

Improvements that preserve these principles are especially encouraged.

---

## 📜 License

MIT License  
Free to use, modify, and distribute.

---

## 👤 Author

Built by RHroot  
https://github.com/RHroot

---

If you like this project, consider giving it a star.
