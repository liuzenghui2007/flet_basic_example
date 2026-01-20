# 贡献指南

感谢您对项目的兴趣！我们欢迎所有形式的贡献。

## 如何贡献

### 报告问题

如果您发现了 bug 或有功能建议，请：

1. 检查 [Issues](https://github.com/yourusername/play/issues) 中是否已有相关问题
2. 如果没有，请创建新的 Issue，包含：
   - 清晰的问题描述
   - 复现步骤
   - 预期行为 vs 实际行为
   - 环境信息（Python 版本、操作系统等）

### 提交代码

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 代码规范

- 遵循 PEP 8 Python 代码风格
- 添加适当的注释和文档字符串
- 确保代码通过 lint 检查
- 为新功能添加测试（如果适用）

### Commit 信息规范

我们使用约定式提交（Conventional Commits）格式：

- `feat`: 新功能
- `fix`: 修复 bug
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具链相关

示例：
```
feat: 添加图表功能模块
fix: 修复 MatplotlibChart 参数错误
docs: 更新 README 使用说明
```

## 开发环境设置

1. 克隆仓库
```bash
git clone https://github.com/yourusername/play.git
cd play
```

2. 安装依赖
```bash
uv sync
# 或
pip install -r requirements.txt
```

3. 运行应用
```bash
uv run main.py
```

## 问题反馈

如有任何问题，请通过 Issue 或邮件联系我们。
