FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends tcpdump iproute2 \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir scapy
WORKDIR /app
CMD ["sleep", "infinity"]