# Docker-V2rayServer

## Start a new server

The public image supports Linux AMD64 and ARM64. Docker selects the matching image.

```sh
docker pull qinbatista/v2rayserver:latest
docker run -d --name v2rayserver --restart unless-stopped --volume v2ray-state:/var/lib/v2ray --publish 7001:7001/udp qinbatista/v2rayserver:latest
```

The first start creates a private VMess UUID and mKCP seed in the `v2ray-state` volume. Reuse that volume when recreating or upgrading the container. V2Ray runs as the container process, so startup errors are available through `docker logs v2rayserver`.

Run this on the Docker host to print the matching V2Ray client JSON. Substitute the server's public hostname or IP and save the result as a private client configuration.

```sh
docker exec v2rayserver python3 /usr/local/lib/v2ray/bootstrap.py client-config vpn.example.net
```

The exported client opens a local SOCKS listener on `127.0.0.1:10808`. The default server transport is VMess over mKCP with a DTLS packet header on `7001/udp`. Allow and forward that UDP port on the host and router for clients outside the LAN.

The generated configuration also supports VMess over WebSocket on `7000/tcp` and VMess over mKCP on `7002/udp`. Publish each additional port when you need it, and pass `--port` to `client-config` to export a profile for that listener.

## Use an existing server configuration

Bind mount your private V2Ray JSON at `/etc/v2ray/config.json` with `--mount type=bind,source=/absolute/path/server.json,target=/etc/v2ray/config.json,readonly`. Publish the listeners in that configuration and use the matching client credentials. The mounted file takes precedence over the generated volume configuration.

Move legacy clients that used the public image's former shared settings to the credentials from the new server. Keep exported client JSON with the authorized client.

## Image releases

The GitHub workflow publishes an image tagged with the source commit, then anonymously pulls and tests its AMD64 and ARM64 images. It advances `latest` after authenticated VMess/mKCP traffic passes on both platforms.
