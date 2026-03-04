#!/usr/bin/env bash
# setup.sh — One-shot setup for gaze-pause (macOS native)
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# ── 1. Verify Python 3.9+ ─────────────────────────────────────────────────
PYTHON=$(command -v python3 || true)
if [[ -z "$PYTHON" ]]; then
  echo "❌  python3 not found. Install Python 3.9+ from https://python.org and try again."
  exit 1
fi

PY_MAJOR=$("$PYTHON" -c "import sys; print(sys.version_info.major)")
PY_MINOR=$("$PYTHON" -c "import sys; print(sys.version_info.minor)")
if [[ "$PY_MAJOR" -lt 3 ]] || { [[ "$PY_MAJOR" -eq 3 ]] && [[ "$PY_MINOR" -lt 9 ]]; }; then
  echo "❌  Python 3.9+ required (found $PY_MAJOR.$PY_MINOR). Please upgrade."
  exit 1
fi
echo "✅  Python $PY_MAJOR.$PY_MINOR found at $PYTHON"

# ── 2. Create virtual environment ─────────────────────────────────────────
VENV_DIR="$SCRIPT_DIR/.venv"
if [[ ! -d "$VENV_DIR" ]]; then
  echo "→  Creating virtual environment at .venv ..."
  "$PYTHON" -m venv "$VENV_DIR"
fi
source "$VENV_DIR/bin/activate"
echo "✅  Virtual environment active"

# ── 3. Install Python dependencies ────────────────────────────────────────
echo "→  Installing Python dependencies from requirements.txt ..."
pip install --upgrade pip --quiet
pip install -r requirements.txt
echo "✅  Dependencies installed"

# ── 4. Aviso sobre Acessibilidade ─────────────────────────────────────────
echo ""
echo "╔══════════════════════════════════════════════════════════════════╗"
echo "║  ⚠️  PERMISSAO DE ACESSIBILIDADE                                 ║"
echo "║                                                                  ║"
echo "║  O macOS precisa autorizar seu Terminal para enviar teclas.     ║"
echo "║  Caminho: Ajustes do Sistema → Privacidade e Seguranca →        ║"
echo "║  Acessibilidade → adicione o Terminal que voce usa.             ║"
echo "║                                                                  ║"
echo "║  Sem essa etapa o espaco nao sera disparado.                    ║"
echo "╚══════════════════════════════════════════════════════════════════╝"
echo ""

# ── 5. Final ─────────────────────────────────────────────────────────────
echo "✅  Ambiente pronto!"
echo "Altere o config.py para ajustar camera e tempos."
echo ""
echo "Para rodar:" 
echo "make run"

