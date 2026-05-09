# REST API 设计最佳实践

## 1. 命名规范

### 端点命名
- ✅ 使用复数名词: `/users` 而非 `/user`
- ✅ 使用小写字母和连字符: `/api/v1/user-profiles`
- ❌ 避免动词: `/api/v1/getUsers` → `/api/v1/users`

### HTTP 方法语义
- `GET` - 获取资源（幂等）
- `POST` - 创建资源
- `PUT` - 完整更新资源（幂等）
- `PATCH` - 部分更新资源
- `DELETE` - 删除资源（幂等）

## 2. 响应格式

### 成功响应
```json
{
  "data": { "id": 1, "name": "John" },
  "message": "Success"
}
```

### 列表响应
```json
{
  "data": [
    { "id": 1, "name": "John" },
    { "id": 2, "name": "Jane" }
  ],
  "total": 2,
  "page": 1,
  "limit": 10
}
```

### 错误响应
```json
{
  "error": {
    "code": "USER_NOT_FOUND",
    "message": "User with ID 123 not found",
    "details": { "field": "id", "value": 123 }
  }
}
```

## 3. HTTP 状态码

| 状态码 | 含义 | 使用场景 |
|--------|------|----------|
| 200 | OK | 请求成功 |
| 201 | Created | 资源创建成功 |
| 204 | No Content | 删除成功，无返回内容 |
| 400 | Bad Request | 请求参数错误 |
| 401 | Unauthorized | 未认证 |
| 403 | Forbidden | 无权限 |
| 404 | Not Found | 资源不存在 |
| 409 | Conflict | 资源冲突（如重复创建）|
| 422 | Unprocessable Entity | 参数校验失败 |
| 429 | Too Many Requests | 请求频率限制 |
| 500 | Internal Server Error | 服务器内部错误 |

## 4. 版本控制

### URL 路径版本控制（推荐）
```
<ADDRESS_REMOVED>
<ADDRESS_REMOVED>
```

### 请求头版本控制
```
<ADDRESS_REMOVED>
```

## 5. 分页、过滤、排序

### 分页参数
```
<ADDRESS_REMOVED>
```

### 过滤参数
```
<ADDRESS_REMOVED>
```

### 排序参数
```
<ADDRESS_REMOVED>
<ADDRESS_REMOVED>
```

## 6. 认证与授权

### JWT Token 认证
```http
<SECRET_REMOVED>
```

### API Key 认证
```http
X-<SECRET_REMOVED>
```

## 7. 安全最佳实践

1. **HTTPS Only** - 生产环境必须使用 HTTPS
2. **输入验证** - 对所有输入进行严格校验
3. **SQL 注入防护** - 使用参数化查询
4. **XSS 防护** - 输出编码，CSP 策略
5. **CORS 配置** - 明确允许的源
6. **Rate Limiting** - 防止滥用
7. **日志记录** - 记录关键操作，但不记录敏感信息
8. **错误处理** - 不暴露内部错误信息给用户

## 8. 性能优化

1. **数据库索引** - 为常用查询字段添加索引
2. **缓存策略** - 使用 Redis 等缓存热点数据
3. **分页限制** - 限制单次请求返回的数据量
4. **异步处理** - 耗时操作使用异步任务队列
5. **压缩响应** - 启用 Gzip 压缩
6. **CDN** - 静态资源和公开 API 使用 CDN

## 9. 文档与测试

### API 文档
- 使用 OpenAPI (Swagger) 规范
- 提供在线可交互的文档
- 包含请求/响应示例

### 测试
- 单元测试：测试单个函数/方法
- 集成测试：测试 API 端点
- 性能测试：测试并发和响应时间
- 安全测试：渗透测试和漏洞扫描

## 10. 部署清单

- [ ] 环境变量配置（数据库、密钥等）
- [ ] 日志配置（级别、输出、轮转）
- [ ] 监控和告警（APM、错误追踪）
- [ ] 健康检查端点 (`/health`)
- [ ] 优雅关闭支持
- [ ] 数据库迁移脚本
- [ ] 备份策略
- [ ] 回滚计划

## 常见问题

### Q: 如何处理长耗时请求？
A: 使用异步任务队列（如 Celery、RabbitMQ），立即返回任务 ID，客户端轮询或使用 WebSocket 获取结果。

### Q: 如何设计文件上传 API？
A: 使用 `multipart/form-data`，限制文件大小和类型，先上传到对象存储（如 S3），再返回文件 URL。

### Q: 如何实现软删除？
A: 添加 `deleted_at` 字段，查询时过滤掉已删除的记录，提供永久删除接口。

### Q: 如何处理 API 废弃？
A: 在响应头中添加 `Deprecation: true` 和 `Sunset: <DATE>`，提前通知用户迁移到新版本。
