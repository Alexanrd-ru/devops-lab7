FROM python:3.12-slim
RUN pip install --no-cache-dir pdm
WORKDIR /app
COPY pyproject.toml pdm.lock README.md ./
COPY src ./src
RUN pdm install --prod --no-editable
ENV PATH="/app/.venv/bin:$PATH"
CMD ["python", "-m", "user_backend"]