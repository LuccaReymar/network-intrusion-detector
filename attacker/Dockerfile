FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends \
    nmap hping3 hydra dsniff iputils-ping iproute2 netcat-openbsd openssh-client \
    && rm -rf /var/lib/apt/lists/*
CMD ["sleep", "infinity"]