FROM python:3.13-slim AS build
WORKDIR /build
COPY requirements.txt .
RUN python -m pip wheel --no-cache-dir -w /wheels -r requirements.txt

FROM python:3.13-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,from=build,source=/wheels,target=/wheels python -m pip install --no-cache-dir --no-index --find-links=/wheels -r requirements.txt
COPY api.py worker.py model.py smoke.py ./
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn","api:app","--host","0.0.0.0","--port","8000","--timeout-graceful-shutdown","20"]
