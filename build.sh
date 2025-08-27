#!/bin/bash

# 设置变量
HARBOR_REGISTRY="xxx"	 #镜像前缀
IMAGE_NAME="monitoring/prometheus-deploy"
TAG_PREFIX="v1"
TIMESTAMP=$(date +"%Y%m%d%H")  # 生成时间戳，格式为年月日时
IMAGE_TAG="${TAG_PREFIX}_${TIMESTAMP}"  # 镜像标签，例如 v1_2023102515
FULL_IMAGE_NAME="${HARBOR_REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}"

# 构建 Docker 镜像
echo "Building Docker image: ${FULL_IMAGE_NAME}"
docker build -t "${FULL_IMAGE_NAME}" Dockerfile/

# 检查构建是否成功
if [ $? -eq 0 ]; then
    echo "Docker image built successfully."
else
    echo "Docker image build failed."
    exit 1
fi
