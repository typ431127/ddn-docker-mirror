---
name: ddn-docker-mirror
description: |
  渡渡鸟 Docker 镜像同步站 (docker.aityp.com) 的跨平台 CLI 工具和知识库。
  支持查询镜像同步状态、健康检查、队列管理。
  触发词：「docker镜像」「镜像站」「渡渡鸟」「docker mirror」「查镜像」。
  适用于：Docker pull 失败时找替代地址、查询镜像是否已同步。
---

# 渡渡鸟 Docker 镜像同步站 · 技能

> 一个跨平台 (Windows / macOS / Linux) 的 Docker 镜像查询工具，基于 [docker.aityp.com](https://docker.aityp.com) 公共 API。

## 适用场景

| 场景 | 用户问题 | 行动 |
|------|---------|------|
| Docker pull 失败 | 「拉不了 `python:3.12`」「gcr.io 连不上」 | 查询镜像是否已同步，给出镜像站地址 |
| 选择镜像平台 | 「我要 arm64 的 nginx」「找 amd64 的 redis」 | 按平台过滤搜索 |
| 同步状态查询 | 「这个镜像同步了吗」「等了多久了」 | 检查等待队列和错误记录 |
| 批量查询 | 「我邮箱下的所有同步记录」 | 按邮箱查询 |

## 核心命令

所有命令通过 `python scripts/docker_mirror.py <命令>` 执行：

### 查询类

```bash
python scripts/docker_mirror.py website           # 网站统计：镜像源、总量、架构
python scripts/docker_mirror.py image <搜索词> [站点] [平台]  # 查询镜像
python scripts/docker_mirror.py latest            # 最新同步列表
python scripts/docker_mirror.py today             # 今日同步
python scripts/docker_mirror.py email <邮箱>       # 按邮箱查询同步记录
```

### 诊断类

```bash
python scripts/docker_mirror.py health            # 健康检查
python scripts/docker_mirror.py ip                # 获取外网 IP
python scripts/docker_mirror.py wait              # 查看等待队列
python scripts/docker_mirror.py error             # 查看同步错误
```

### 示例

```bash
# 查询 python:3.12 是否已同步
python scripts/docker_mirror.py image python:3.12

# 查 arm64 架构的 nginx
python scripts/docker_mirror.py image nginx docker.io linux/arm64

# 覆盖默认站点
DOCKER_MIRROR_BASE_URL=https://mirror.example.com python scripts/docker_mirror.py website
```

## 支持的站点和平台

**站点**: docker.io, gcr.io, ghcr.io, quay.io, k8s.gcr.io, registry.k8s.io, mcr.microsoft.com, docker.elastic.co, docker.n8n.io (也支持 `All`)

**平台**: linux/amd64, linux/arm64, linux/arm, linux/386, linux/ppc64le, linux/s390x, linux/mips64le, linux/riscv64, linux/loong64 (也支持 `All`)

## 拉取方式

该站点**不**支持配置为 Docker `registry-mirrors`，需使用镜像站返回的完整地址直接拉取：

```bash
# 直接使用镜像站地址拉取
docker pull swr.cn-north-4.myhuaweicloud.com/ddn-k8s/docker.io/python:3.12-slim
```

## 注意事项

- **版本滞后**：查询到的 `latest` 标签镜像可能不是 Docker Hub 上的最新版，这是镜像站的同步快照，版本可能滞后于官方源。建议尽量使用具体版本号（如 `python:3.12.11`）而非 `latest` 标签。
- API 无调用次数限制
- 仅供开发、运维测试和技术/内部使用
- 禁止商业化盈利使用
- 信息时效性：查询结果为实时数据

## 相关文件

- 脚本: `scripts/docker_mirror.py`
- API 参考: `references/api-reference.md`
