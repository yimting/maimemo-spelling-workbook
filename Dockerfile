# 采用官方超轻量 Python Alpine 基础镜像（镜像仅约 50MB）
FROM python:3.12-alpine

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    PORT=18736 \
    NO_BROWSER=1

# 复制必要文件
COPY maimemo_spelling_check.html ./
COPY server.py ./

# 以非 root 用户运行，遵循安全最小权限原则
RUN adduser -D -u 10001 appuser && \
    chown -R appuser:appuser /app
USER appuser

EXPOSE 18736

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:18736/')" || exit 1

CMD ["python", "server.py"]
