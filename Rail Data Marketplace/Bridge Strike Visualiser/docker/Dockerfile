FROM ubuntu:24.04

# Set environment variable to avoid interactive prompts during package installation
ENV DEBIAN_FRONTEND=noninteractive

# Install osmium-tool and build dependencies for tippecanoe
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    curl \
    git \
    build-essential \
    libsqlite3-dev \
    zlib1g-dev \
    osmium-tool \
    && rm -rf /var/lib/apt/lists/*
 
# build tippecanoe (Felt fork, supports direct .pmtiles output)
RUN git clone --depth 1 https://github.com/felt/tippecanoe.git /tmp/tippecanoe \
    && make -C /tmp/tippecanoe -j"$(nproc)" \
    && make -C /tmp/tippecanoe install \
    && rm -rf /tmp/tippecanoe

# Install go-pmtiles CLI (for inspecting/serving .pmtiles)
ARG PMTILES_VERSION=1.22.1
RUN curl -fsSL "https://github.com/protomaps/go-pmtiles/releases/download/v${PMTILES_VERSION}/go-pmtiles_${PMTILES_VERSION}_Linux_x86_64.tar.gz" \
    | tar -xz -C /usr/local/bin pmtiles


# Set the working directory
WORKDIR /work
