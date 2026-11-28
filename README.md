# Docker-V2rayServer
## Run Command

```
docker pull qinbatista/v2rayserver && docker run -itd --restart=always --platform linux/arm64 -p 7000:7000/tcp -p 7001:7001/udp -p 7002:7002/udp qinbatista/v2rayserver
```

The container starts V2Ray directly, so the container exits when V2Ray exits. Check the container logs for startup errors and use a V2Ray client configured for the corresponding transport to verify a real connection.

For bridge networking, publish `7000/tcp`, `7001/udp`, and `7002/udp` as shown above. Verify the router forwards the enabled ports to the Docker host when clients connect from outside the LAN. A host-network deployment uses the host's listeners directly.
