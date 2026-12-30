eval "$(/opt/homebrew/bin/brew shellenv)"

# Local user binaries & Antigravity CLI
export PATH="$HOME/.local/bin:$PATH"

# LM Studio CLI (lms)
export PATH="$PATH:$HOME/.lmstudio/bin"

# Deduplicate PATH entries
typeset -U path
