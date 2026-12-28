FROM python:3.14-slim
WORKDIR /app
COPY release.py controls.py test_ops.py ./
ENV PYTHONDONTWRITEBYTECODE=1
USER 10001:10001
RUN python test_ops.py
ENTRYPOINT ["python","release.py"]
CMD ["healthy","--gate"]
