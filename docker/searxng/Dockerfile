ARG SEARXNG_VERSION=latest

FROM searxng/searxng:${SEARXNG_VERSION}

COPY settings.yml settings.dev.yml configure.py /usr/local/searxng/config/
COPY image_proxy_rewrite.py query_guard.py /usr/local/searxng/searx/plugins/
COPY query_guard /usr/local/searxng/config/query_guard

ENV SEARXNG_BASE_SETTINGS=/usr/local/searxng/config/settings.yml
ENV SEARXNG_SETTINGS_PATH=/tmp/settings.yml
ENV GRANIAN_WORKERS=2
ENV GRANIAN_BLOCKING_THREADS=32

ENTRYPOINT ["/bin/sh", "-c", "/usr/local/searxng/.venv/bin/python /usr/local/searxng/config/configure.py && exec /usr/local/searxng/entrypoint.sh"]
