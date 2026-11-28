# Docker-V2rayServer

This repository builds the V2Ray server image for Linux amd64 and arm64. Use the [project AI index](skills/ai-index/SKILL.md) for runtime and release entry points.

- For Docker host-loss recovery, follow `skills/docker-disaster-recovery/SKILL.md`; stage and verify Drive bundles before restoring runtime paths.
- An image check covers the direct V2Ray process and the intended port mapping. A deployed service check uses an authenticated client on the target protocol.
