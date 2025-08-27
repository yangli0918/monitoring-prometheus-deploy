# 使用官方 Python 镜像作为基础镜像
FROM python:3.9-slim

LABEL maintainer="Yang Li"
LABEL description="Prometheus Operator Client"
LABEL version="1.0"

# 设置工作目录
WORKDIR /app

# 安装系统依赖（Ansible 需要）
RUN apt-get update && apt-get install -y \
    openssh-client \
    sshpass \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 复制项目文件到容器中
COPY . .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 暴露 Flask 应用的端口
EXPOSE 5000

# 设置环境变量
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# 启动 FClask 应用
CMD ["flask", "run", "--host=0.0.0.0"]
