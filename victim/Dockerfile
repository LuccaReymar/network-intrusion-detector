FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-server nginx iproute2 iputils-ping \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /run/sshd \
    && useradd -m -s /bin/bash labuser \
    && echo "labuser:password123" | chpasswd
CMD ["sh", "-c", "/usr/sbin/sshd && nginx -g 'daemon off;'"]