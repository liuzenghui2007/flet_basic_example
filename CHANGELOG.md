# 更新日志

所有重要的项目变更都会记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
并且本项目遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.1.0] - 2025-01-XX

### 新增
- ✨ 完整的 Flet 综合功能演示应用
- 📊 集成 matplotlib 和 flet-charts 图表功能
- 🎨 10 个功能模块展示：
  - 基础控件演示
  - 布局系统演示
  - 表单控件演示
  - 对话框和提示演示
  - 数据展示演示
  - 文件操作演示
  - 图表绘制演示
  - 图标和图片演示
  - 主题和动画演示
  - 导航系统演示
- 📝 完整的项目文档（README.md）
- 🔧 异常处理和错误抑制机制
- 🌏 中文字体支持配置

### 修复
- 🐛 修复 MatplotlibChart 参数错误（使用 `figure` 而非 `content`）
- 🐛 修复图表尺寸溢出问题（设置固定 width 和 height）
- 🐛 修复事件循环弃用警告
- 🐛 修复中文字体缺失警告
- 🐛 修复应用关闭时的后台任务错误

### 改进
- ⚡ 优化图表加载和显示性能
- 📦 更新依赖版本要求
- 🎯 改进错误处理和用户提示
- 📚 完善代码注释和文档

### 技术细节
- 使用 Flet 0.80.2+ API
- 集成 flet-charts 0.1.0+ 用于图表嵌入
- 使用 matplotlib 3.7.0+ 绘制图表
- 支持 Python 3.12+

[0.1.0]: https://github.com/yourusername/play/releases/tag/v0.1.0
