FROM python:3.11-slim
RUN useradd -m sandboxuser
WORKDIR /workspace
RUN pip install --no-cache-dir pytest bandit
USER sandboxuser
CMD ["sleep", "infinity"]
