# 中文字体配置指南

## 问题说明

在 Ubuntu 等 Linux 发行版上，matplotlib 默认找不到中文字体，这是因为：

1. **Ubuntu 默认不包含中文字体**：为了减小系统体积，Ubuntu 默认只安装基本字体
2. **matplotlib 需要系统字体**：matplotlib 依赖系统安装的字体，不会自带字体文件
3. **字体路径问题**：即使安装了字体，matplotlib 也需要正确配置才能找到

## 为什么多个 Ubuntu 发行版都是这样？

这是 **Linux 发行版的通用设计原则**：

- **按需安装**：系统不预装所有语言字体，用户按需安装
- **减小体积**：中文字体文件通常较大（几十到几百 MB）
- **国际化**：支持多语言，但不强制安装所有语言字体

## 解决方案

### Ubuntu/Debian 系统

#### 方法 1：安装 Noto 字体（推荐，最完整）

```bash
sudo apt-get update
sudo apt-get install fonts-noto-cjk
```

**优点**：
- 支持简体中文、繁体中文、日文、韩文
- 字体质量高，由 Google 维护
- 覆盖范围广

#### 方法 2：安装文泉驿字体（轻量级）

```bash
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei
```

**优点**：
- 体积较小
- 专门为中文优化
- 开源免费

#### 方法 3：安装思源黑体（Adobe）

```bash
sudo apt-get install fonts-adobe-source-han-sans-cn
```

**优点**：
- 字体质量高
- 支持多种字重
- Adobe 官方维护

### 验证安装

安装后，验证字体是否可用：

```bash
# 方法 1：使用 fc-list 命令
fc-list :lang=zh | head -5

# 方法 2：使用 Python 检查
python3 << 'EOF'
import matplotlib.font_manager as fm
fonts = [f.name for f in fm.fontManager.ttflist]
chinese_fonts = [f for f in fonts if any(kw in f.lower() for kw in ['noto', 'wenquanyi', 'source han', 'simhei'])]
if chinese_fonts:
    print("找到中文字体:")
    for font in sorted(set(chinese_fonts))[:10]:
        print(f"  - {font}")
else:
    print("未找到中文字体")
EOF
```

### 清除 matplotlib 字体缓存

如果安装字体后仍然无法显示，可能需要清除 matplotlib 的字体缓存：

```bash
# 查找缓存目录
python3 -c "import matplotlib; print(matplotlib.get_cachedir())"

# 删除缓存（通常是 ~/.cache/matplotlib）
rm -rf ~/.cache/matplotlib
```

然后重启应用，matplotlib 会重新扫描系统字体。

## 应用中的自动检测

本应用已实现自动字体检测功能：

1. **自动扫描**：启动时自动扫描系统中可用的中文字体
2. **智能选择**：按优先级自动选择最合适的中文字体
3. **友好提示**：如果未找到中文字体，会在界面显示安装提示

## 常见问题

### Q: 安装字体后仍然显示警告？

A: 尝试以下步骤：
1. 清除 matplotlib 字体缓存：`rm -rf ~/.cache/matplotlib`
2. 重启应用
3. 如果使用虚拟环境，确保在虚拟环境中也能访问系统字体

### Q: 如何查看 matplotlib 当前使用的字体？

A: 在 Python 中运行：
```python
import matplotlib.pyplot as plt
print(plt.rcParams['font.sans-serif'])
```

### Q: 可以手动指定字体吗？

A: 可以，修改 `main.py` 中的字体配置：
```python
plt.rcParams['font.sans-serif'] = ['你的字体名称', 'DejaVu Sans', 'sans-serif']
```

### Q: 为什么 Windows 和 macOS 没有这个问题？

A: 
- **Windows**：系统预装了中文字体（如 SimHei、Microsoft YaHei）
- **macOS**：系统预装了多语言字体支持
- **Linux**：遵循"按需安装"原则，不预装所有语言字体

## 参考资源

- [matplotlib 字体配置文档](https://matplotlib.org/stable/users/explain/text/fonts.html)
- [Ubuntu 字体管理](https://help.ubuntu.com/community/Fonts)
- [Noto 字体项目](https://www.google.com/get/noto/)
- [文泉驿字体项目](http://wenq.org/wqy2/)
