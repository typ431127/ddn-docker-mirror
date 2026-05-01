# 渡渡鸟 Docker 镜像同步站 API 参考

> 站点: https://docker.aityp.com
> 基础路径: `/api/v1`

## 端点列表

### 网站信息

```
GET /api/v1/website
```

返回镜像源列表、总量、支持架构等统计信息。

**示例响应字段**: `mirror_site`, `total_image_count`, `total_image_size`, `supported_arch`, `supported_site`, `today_sync_count`

---

### 健康检查

```
GET /api/v1/health
```

返回服务运行状态。

---

### 最新同步

```
GET /api/v1/latest
```

返回最近同步的镜像列表。

---

### 今日同步

```
GET /api/v1/today
```

返回今日已同步的镜像列表及数量 (字段 `today_sync_count`)。

---

### 等待队列

```
GET /api/v1/wait
```

返回等待同步的镜像队列。

---

### 同步错误

```
GET /api/v1/error
```

返回同步失败的镜像及错误信息。

---

### 外网 IP

```
GET /api/v1/ip
```

返回请求来源的外网 IP 地址。

---

### 按邮箱查询

```
GET /api/v1/email/{邮箱地址}
```

通过邮箱地址查询已同步的记录。

---

### 查询镜像

```
GET /api/v1/image?search={关键词}[&site={站点}][&platform={平台}]
```

**参数**:

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `search` | 是 | 镜像名称/关键词 | `python:3.12`, `nginx` |
| `site` | 否 | 镜像源，默认全部 | `docker.io`, `gcr.io`, `All` |
| `platform` | 否 | 架构过滤 | `linux/amd64`, `linux/arm64`, `All` |

**注意**: 最大返回 50 条数据。

**站点可选值**: `All`, `gcr.io`, `ghcr.io`, `quay.io`, `k8s.gcr.io`, `docker.io`, `registry.k8s.io`, `docker.elastic.co`, `skywalking.docker.scarf.sh`, `mcr.microsoft.com`, `docker.n8n.io`

**平台可选值**: `All`, `linux/386`, `linux/amd64`, `linux/arm64`, `linux/arm`, `linux/ppc64le`, `linux/s390x`, `linux/mips64le`, `linux/riscv64`, `linux/loong64`

---

## 限制

- 无调用次数限制
- 无需身份验证
- 禁止商业化盈利使用
- 仅供开发、运维测试、技术/内部系统集成
