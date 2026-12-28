FROM python:3.13-slim
WORKDIR /lab
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY evaluate.py cases.json monitor.py ./
USER 10001:10001
CMD ["python","-B","monitor.py","--container"]
