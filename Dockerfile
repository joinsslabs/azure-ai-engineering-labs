FROM python:3.13-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir .
COPY data ./data
RUN useradd --create-home --uid 10001 app
USER 10001
EXPOSE 8000
CMD ["uvicorn", "azure_ai_labs.api:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
