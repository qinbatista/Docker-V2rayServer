FROM python:3.8.13-alpine3.16

ARG TARGETARCH
COPY requirements.txt /requirements.txt
RUN apk add --no-cache wget ca-certificates unzip && pip install --no-cache-dir -r /requirements.txt

RUN set -eu; \
    case "${TARGETARCH:-$(uname -m)}" in \
      amd64|x86_64) asset=v2ray-linux-64.zip; digest=f2cd71d805e3d4d1581d1d4ce6608f8c06c52b05a2cd9e556b39cf122a2cd4c5 ;; \
      arm64|aarch64) asset=v2ray-linux-arm64-v8a.zip; digest=9fb80d8861ddcc1bec5881455edd7a94c36c05a90a5dac19476de9b441bc4c62 ;; \
      *) echo "Unsupported V2Ray architecture: ${TARGETARCH:-$(uname -m)}" >&2; exit 1 ;; \
    esac; \
    wget -O /tmp/core.zip "https://github.com/v2fly/v2ray-core/releases/download/v5.42.0/$asset"; \
    echo "$digest  /tmp/core.zip" | sha256sum -c -; \
    unzip -q /tmp/core.zip -d /tmp/core; \
    mkdir -p /etc/v2ray /usr/local/share/v2ray /var/log/v2ray; \
    install -d -m 700 /var/lib/v2ray; \
    install -m 755 /tmp/core/v2ray /usr/local/bin/v2ray; \
    install -m 644 /tmp/core/geosite.dat /tmp/core/geoip.dat /usr/local/share/v2ray/; \
    ln -sf /dev/stdout /var/log/v2ray/access.log; \
    ln -sf /dev/stderr /var/log/v2ray/error.log; \
    rm -rf /tmp/core /tmp/core.zip

ENV V2RAY_LOCATION_ASSET=/usr/local/share/v2ray
COPY bootstrap.py /usr/local/lib/v2ray/bootstrap.py
VOLUME ["/var/lib/v2ray"]
EXPOSE 7000/tcp 7001/udp 7002/udp
CMD ["python3", "/usr/local/lib/v2ray/bootstrap.py"]
