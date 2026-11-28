# Repository ownership

`dockerfile` and `requirements.txt` own the image. `.github/workflows/docker-image-build.yml` builds and publishes the amd64 and arm64 images. Deployment settings and recovery data belong with their private owners. Keep raw configuration out of build output, tests, and committed files.
