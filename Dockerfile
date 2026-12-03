# python:3.12-slim is a multi-platform image: --platform picks the amd64 or arm64 variant.
FROM python:3.12-slim
WORKDIR /app
COPY monitor.py ./
COPY samples/ ./samples/
USER nobody
ENTRYPOINT ["python", "monitor.py"]
CMD ["--require-arm64", "samples/telemetry.csv"]
