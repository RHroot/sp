#!/usr/bin/env bash

set -e

REPO="RHroot/sp"
BINARY_NAME="sp"
INSTALL_DIR="$HOME/.local/bin"

echo "Installing sp..."

# Ensure install directory exists
mkdir -p "$INSTALL_DIR"

# Detect architecture
ARCH=$(uname -m)

if [[ "$ARCH" != "x86_64" ]]; then
  echo "Unsupported architecture: $ARCH"
  echo "Currently only Linux x86_64 is supported."
  exit 1
fi

DOWNLOAD_URL="https://github.com/$REPO/releases/latest/download/$BINARY_NAME"

echo "Downloading latest release..."
echo "$DOWNLOAD_URL"

curl -fsSL "$DOWNLOAD_URL" -o "$INSTALL_DIR/$BINARY_NAME"

chmod +x "$INSTALL_DIR/$BINARY_NAME"

echo ""
echo "sp installed successfully to:"
echo "  $INSTALL_DIR/$BINARY_NAME"

# Check PATH
if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
  echo ""
  echo "⚠️  ~/.local/bin is not in your PATH."
  echo "Add this line to your shell config (~/.bashrc or ~/.zshrc):"
  echo ''
  echo '    export PATH="$HOME/.local/bin:$PATH"'
  echo ''
fi

echo ""
echo "You can now run:"
echo "  sp \"your query\""
echo ""
echo "Done."
