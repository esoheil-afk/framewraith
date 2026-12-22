# Which Bazzite image to build on. The workflow builds one image per value:
#   bazzite              AMD and Intel graphics
#   bazzite-nvidia-open  Nvidia RTX and GTX 16-series
ARG BASE_IMAGE="ghcr.io/ublue-os/bazzite:stable"

FROM scratch AS ctx
COPY build_files /build_files
COPY system_files /system_files
COPY distro.env /distro.env

FROM ${BASE_IMAGE}
ARG IMAGE_NAME="paddock-os"
ARG IMAGE_VENDOR="local"

RUN --mount=type=bind,from=ctx,source=/,target=/ctx \
    --mount=type=cache,dst=/var/cache \
    --mount=type=cache,dst=/var/log \
    --mount=type=tmpfs,dst=/tmp \
    IMAGE_NAME="${IMAGE_NAME}" IMAGE_VENDOR="${IMAGE_VENDOR}" \
    bash /ctx/build_files/build.sh

RUN bootc container lint
