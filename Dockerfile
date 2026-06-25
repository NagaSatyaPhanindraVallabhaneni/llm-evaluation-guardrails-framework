FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

CMD ["python", "-m", "src.eval_runner", "--dataset", "datasets/sample_eval_cases.jsonl", "--output", "reports/evaluation_report.json"]

