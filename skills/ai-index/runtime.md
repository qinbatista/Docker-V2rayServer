# V2Ray container

The Dockerfile installs the checksum-verified V2Fly core for the selected Linux platform. `bootstrap.py` chooses a mounted private configuration or initializes the runtime volume with deployment-specific credentials. The launcher replaces itself with the core and preserves its container exit behavior.

The generated configuration serves VMess over WebSocket on `7000/tcp` and VMess over mKCP on `7001/udp` and `7002/udp`. Export a matching private client profile with `client-config`. Publish the required port at deployment.

The [run command](../../README.md) owns the pull-and-start example and the path for existing custom configurations.
