# Repository ownership

`dockerfile`, `bootstrap.py`, and `requirements.txt` own the image and first startup. `.github/workflows/docker-image-build.yml` publishes the Linux AMD64 and ARM64 index and promotes the tested digest to `latest`. Private configuration resides in the runtime mount or data volume.
