# Commit 信息指南

本项目使用约定式提交（Conventional Commits）格式。

## Commit 格式

```
<类型>: <简短描述>

<详细描述（可选）>

<相关 Issue（可选）>
```

## 类型说明

- **feat**: 新功能
- **fix**: 修复 bug
- **docs**: 文档更新
- **style**: 代码格式调整（不影响代码运行）
- **refactor**: 代码重构
- **test**: 测试相关
- **chore**: 构建/工具链相关
- **perf**: 性能优化

## 示例

### 初始提交
```
feat: 初始提交 - Flet 综合功能演示应用

- 添加完整的 Flet 应用演示，包含 10 个功能模块
- 集成 matplotlib 和 flet-charts 图表功能
- 实现基础控件、布局、表单、对话框等核心功能
- 添加文件操作、数据展示、图标图片等功能模块
- 实现主题切换和动画效果
- 添加导航系统（Tabs 和 NavigationBar）
- 配置异常处理和错误抑制机制
- 添加中文字体支持配置
- 完善项目文档（README、CHANGELOG、CONTRIBUTING）
- 更新项目配置和依赖管理
```

### 功能添加
```
feat: 添加新的图表类型支持

添加散点图和热力图支持，扩展图表功能模块
```

### Bug 修复
```
fix: 修复 MatplotlibChart 参数错误

使用 figure 参数替代 content 参数，修复图表显示问题
```

### 文档更新
```
docs: 更新 README 使用说明

添加图表功能的详细使用说明和故障排除指南
```

## 提交命令

```bash
# 查看更改
git status

# 添加所有更改
git add -A

# 提交（使用上面的格式）
git commit -m "feat: 初始提交 - Flet 综合功能演示应用" -m "详细描述..."

# 或使用编辑器
git commit
```

## 当前建议的提交信息

对于当前的项目状态，建议使用：

```bash
git commit -m "feat: 初始提交 - Flet 综合功能演示应用" \
  -m "- 添加完整的 Flet 应用演示，包含 10 个功能模块
- 集成 matplotlib 和 flet-charts 图表功能
- 实现基础控件、布局、表单、对话框等核心功能
- 添加文件操作、数据展示、图标图片等功能模块
- 实现主题切换和动画效果
- 添加导航系统（Tabs 和 NavigationBar）
- 配置异常处理和错误抑制机制
- 添加中文字体支持配置
- 完善项目文档（README、CHANGELOG、CONTRIBUTING）
- 更新项目配置和依赖管理"
```
