# bazzite-nvidia-open carries Nvidia's driver next to the normal AMD and Intel
# ones, so one image fits all three. Nvidia support starts at RTX and GTX 16.
ARG BASE_IMAGE="ghcr.io/ublue-os/bazzite-nvidia-open:stable"

FROM scratch AS ctx
COPY build_files /build_files
COPY system_files /system_files
COPY distro.env /distro.env

FROM ${BASE_IMAGE}
ARG IMAGE_NAME="framewraith"
ARG IMAGE_VENDOR="local"
ARG IMAGE_TAG="latest"
ARG PROJECT_URL=""
ARG BOTH_DRIVERS="yes"

RUN --mount=type=bind,from=ctx,source=/,target=/ctx \
    --mount=type=cache,dst=/var/cache \
    --mount=type=cache,dst=/var/log \
    --mount=type=tmpfs,dst=/tmp \
    IMAGE_NAME="${IMAGE_NAME}" IMAGE_VENDOR="${IMAGE_VENDOR}" IMAGE_TAG="${IMAGE_TAG}" \
    PROJECT_URL="${PROJECT_URL}" BOTH_DRIVERS="${BOTH_DRIVERS}" \
    bash /ctx/build_files/build.sh

RUN bootc container lint
