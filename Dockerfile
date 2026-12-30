FROM python:3.13-slim

WORKDIR /app
COPY pyproject.toml README.md pomo.py ./
RUN pip install --no-cache-dir --root-user-action=ignore ".[figlet]"

# Historique, état et config vivent dans $HOME : /data est à monter en volume.
RUN useradd --uid 1000 --home-dir /data --create-home pomo
USER pomo
WORKDIR /data
VOLUME /data

# TERM : docker impose sinon « xterm » (8 couleurs), les thèmes seraient dégradés.
ENV HOME=/data TERM=xterm-256color PYTHONUNBUFFERED=1

# pomo quitte proprement sur Ctrl+C ; SIGTERM serait ignoré en PID 1.
STOPSIGNAL SIGINT
ENTRYPOINT ["pomo"]
