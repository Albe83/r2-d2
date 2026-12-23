FROM docker.io/library/rust:1.100.1-alpine@sha256:1906bb6dd3d6de828a5b0707f06fb35c1f1de4e79c3bceb0193df54e7caa6d32 AS builder
WORKDIR /build
COPY Cargo.toml Cargo.lock config.schema.json ./
COPY src/ ./src/
RUN CARGO_PROFILE_RELEASE_STRIP=symbols cargo build --locked --release --bin r2d2

FROM scratch
WORKDIR /etc/r2d2
COPY --from=builder /build/target/release/r2d2 /r2d2
COPY container/r2d2.yaml ./r2d2.yaml
USER 65532:65532
EXPOSE 8082/tcp
ENTRYPOINT ["/r2d2"]
