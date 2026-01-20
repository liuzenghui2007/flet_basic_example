# Flet 综合功能演示

一个全面的 Flet 应用演示项目，展示了 Flet 框架的各种核心功能和最佳实践。

## 📋 项目简介

本项目是一个功能完整的 Flet 应用演示，通过 10 个不同的功能模块，全面展示 Flet 框架的能力，包括：

- 基础控件使用
- 布局系统
- 表单控件
- 对话框和提示
- 数据展示
- 文件操作
- 图表绘制（集成 matplotlib 和 flet-charts）
- 图标和图片
- 主题和动画
- 导航系统

## ✨ 功能特性

### 1. 基础控件
- TextField 文本输入
- Button 按钮（多种样式）
- 事件处理示例

### 2. 布局系统
- Row 和 Column 布局
- Container 容器
- 响应式布局示例

### 3. 表单控件
- Checkbox 复选框
- RadioGroup 单选按钮组
- Slider 滑块
- Switch 开关
- Dropdown 下拉选择

### 4. 对话框和提示
- AlertDialog 警告对话框
- SnackBar 消息提示
- Banner 横幅提示

### 5. 数据展示
- DataTable 数据表格
- ListView 列表视图

### 6. 文件操作
- FilePicker 文件选择
- 文件保存功能
- 异步文件操作示例

### 7. 图表绘制
- **matplotlib** 绘制图表内容
- **flet-charts** 嵌入图表到 Flet 界面
- 支持折线图、柱状图、饼图
- 自动回退机制（当图表库不可用时）

### 8. 图标和图片
- Icon 图标使用
- IconButton 图标按钮
- CircleAvatar 圆形头像

### 9. 主题和动画
- 主题切换（亮色/暗色）
- 动画效果演示
- Animation 动画配置

### 10. 导航系统
- NavigationBar 底部导航栏
- Tabs 标签页导航

## 🚀 快速开始

### 环境要求

- Python >= 3.12
- uv 包管理器（推荐）或 pip

### 安装依赖

使用 uv（推荐）：
```bash
uv sync
```

或使用 pip：
```bash
pip install -r requirements.txt
```

### 运行应用

使用 uv：
```bash
uv run main.py
```

或使用 Python：
```bash
python main.py
```

## 📦 项目结构

```
play/
├── main.py              # 主应用文件
├── pyproject.toml       # 项目配置和依赖
├── README.md            # 项目文档
└── .gitignore          # Git 忽略文件
```

## 🔧 技术栈

- **Flet 0.80.2+**: 跨平台 UI 框架
- **flet-charts 0.1.0+**: Flet 图表扩展库
- **matplotlib 3.7.0+**: 数据可视化库
- **numpy**: 数值计算库（matplotlib 依赖）

## 📖 使用说明

### 图表功能

图表功能使用了两个库的协作：

1. **matplotlib** 📊: 负责绘制图表内容（折线图、柱状图、饼图）
2. **flet-charts** 🔗: 负责将 matplotlib 图表嵌入到 Flet 界面中

如果图表库未安装，应用会自动回退到基础视觉表示。

### 中文字体支持

#### 为什么 Ubuntu 找不到中文字体？

**Ubuntu 等 Linux 发行版默认不包含中文字体**，这是正常的设计选择，因为：

1. **减小系统体积**：中文字体文件较大，默认不安装可以减小系统镜像大小
2. **按需安装**：用户可以根据需要安装特定语言的字体
3. **国际化考虑**：系统支持多语言，但不会预装所有语言字体

#### 解决方案

**方法 1：安装 Noto 字体（推荐）**
```bash
sudo apt-get update
sudo apt-get install fonts-noto-cjk
```

**方法 2：安装文泉驿字体**
```bash
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei
```

**方法 3：安装思源黑体（Adobe）**
```bash
sudo apt-get install fonts-adobe-source-han-sans-cn
```

安装后，**重启应用**即可看到中文正常显示。

#### 自动检测

应用会自动检测系统中可用的中文字体，按以下优先级使用：

1. Windows 字体：SimHei、Microsoft YaHei、SimSun
2. Linux 字体：WenQuanYi Micro Hei、WenQuanYi Zen Hei
3. Noto 字体：Noto Sans CJK SC/TC
4. 思源黑体：Source Han Sans SC/CN
5. 其他：Droid Sans Fallback、AR PL UMing CN 等

如果没有检测到中文字体，应用会在图表页面显示安装提示。

### 错误处理

应用已配置异常处理器，会自动抑制以下正常错误：

- MatplotlibChart 关闭时的后台任务清理错误
- 应用关闭时的会话关闭错误

这些错误不影响功能，可以安全忽略。

## 🛠️ 开发指南

### 添加新功能模块

1. 在 `main.py` 中创建新的 `build_xxx()` 函数
2. 在 `all_contents` 列表中添加新模块
3. 在 `tab_bar` 中添加对应的标签页

### 代码结构

- 每个功能模块都是独立的函数
- 使用 `ft.Container` 包装内容，设置 `expand=True` 和 `scroll=ft.ScrollMode.AUTO`
- 使用 `ft.Tabs` 和 `ft.TabBarView` 实现标签页导航

## 📝 已知问题

1. **中文字体警告**: 如果系统没有中文字体，matplotlib 会显示字体缺失警告，但不影响功能
   - **原因**: Ubuntu 等 Linux 发行版默认不包含中文字体（这是正常的设计选择）
   - **解决**: 安装中文字体，详见 [FONT_SETUP.md](FONT_SETUP.md)
2. **关闭时的错误**: 应用关闭时可能显示一些后台任务错误，这是正常的清理行为

详细的中文字体配置说明请参考 [FONT_SETUP.md](FONT_SETUP.md)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

- [Flet](https://flet.dev/) - 跨平台 UI 框架
- [flet-charts](https://github.com/flet-dev/flet-charts) - Flet 图表扩展
- [matplotlib](https://matplotlib.org/) - 数据可视化库

## 📚 相关资源

- [Flet 官方文档](https://flet.dev/docs/)
- [flet-charts 文档](https://flet-charts.docs.flet.dev/)
- [matplotlib 文档](https://matplotlib.org/stable/contents.html)
