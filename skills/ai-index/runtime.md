# V2Ray container

`dockerfile` installs the configured V2Ray JSON and both Linux cores. The architecture launcher chooses the correct binary and the container runs it directly. Its exit status reflects the core. The image exposes `7000/tcp`, `7001/udp`, and `7002/udp`. A bridge deployment publishes the required ports on the Docker host. Verify current protocol settings against the deployment's private configuration.

The [run command](../../README.md) owns the minimal container launch example.
