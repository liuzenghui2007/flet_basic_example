import flet as ft
from datetime import datetime
import asyncio
import sys

# 抑制 MatplotlibChart 关闭时的后台任务错误（这些是正常的清理错误，不影响功能）
def handle_task_exception(task):
    """处理后台任务的异常，避免关闭时的错误信息"""
    try:
        task.result()
    except RuntimeError as e:
        if "Session closed" in str(e):
            # 这是正常的关闭行为，忽略
            pass
        else:
            # 其他错误才打印
            print(f"Task error: {e}", file=sys.stderr)
    except Exception as e:
        print(f"Task error: {e}", file=sys.stderr)

try:
    import flet_charts as fch
    import matplotlib.pyplot as plt
    import numpy as np
    CHARTS_AVAILABLE = True
except ImportError:
    CHARTS_AVAILABLE = False

def main(page: ft.Page):
    page.title = "Flet 综合功能演示"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # ========== 1. 基础控件 ==========
    def build_basic_controls():
        name_input = ft.TextField(label="姓名", hint_text="请输入姓名")
        result_text = ft.Text("", size=20, weight=ft.FontWeight.BOLD)
        
        def greet_click(e):
            if name_input.value:
                result_text.value = f"你好, {name_input.value}!"
            else:
                result_text.value = "请输入姓名"
            page.update()
        
        return ft.Container(
            content=ft.Column([
                ft.Text("基础控件演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                name_input,
                ft.Button("打招呼", on_click=greet_click, icon=ft.Icons.WAVING_HAND),
                result_text,
                ft.Text("按钮类型:", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.Button("Button", icon=ft.Icons.ARROW_UPWARD),
                    ft.FilledButton("Filled", icon=ft.Icons.CHECK),
                    ft.OutlinedButton("Outlined", icon=ft.Icons.INFO),
                    ft.TextButton("Text", icon=ft.Icons.MORE_HORIZ),
                ]),
            ], spacing=10, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 2. 布局系统 ==========
    def build_layouts():
        return ft.Container(
            content=ft.Column([
                ft.Text("布局系统演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("Row 水平布局:", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.Container(ft.Text("1"), bgcolor=ft.Colors.BLUE, padding=20, width=100, alignment=ft.alignment.Alignment.CENTER),
                    ft.Container(ft.Text("2"), bgcolor=ft.Colors.GREEN, padding=20, width=100, alignment=ft.alignment.Alignment.CENTER),
                    ft.Container(ft.Text("3"), bgcolor=ft.Colors.RED, padding=20, width=100, alignment=ft.alignment.Alignment.CENTER),
                ], spacing=10),
                ft.Text("Column 垂直布局:", size=16, weight=ft.FontWeight.BOLD),
                ft.Column([
                    ft.Container(ft.Text("A"), bgcolor=ft.Colors.AMBER, padding=15, alignment=ft.alignment.Alignment.CENTER),
                    ft.Container(ft.Text("B"), bgcolor=ft.Colors.CYAN, padding=15, alignment=ft.alignment.Alignment.CENTER),
                    ft.Container(ft.Text("C"), bgcolor=ft.Colors.PURPLE, padding=15, alignment=ft.alignment.Alignment.CENTER),
                ], spacing=5),
                ft.Text("Container 容器:", size=16, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Text("带边框和圆角的容器", size=16),
                    padding=20,
                    bgcolor=ft.Colors.BLUE_GREY_100,
                    border_radius=10,
                    border=ft.border.Border.all(2, ft.Colors.PRIMARY),
                ),
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 3. 表单控件 ==========
    def build_form_controls():
        checkbox_value = ft.Text("未选中")
        radio_value = ft.Text("未选择")
        slider_value = ft.Text("值: 50")
        switch_value = ft.Text("关闭")
        dropdown_value = ft.Text("未选择")
        
        def checkbox_changed(e):
            checkbox_value.value = "已选中" if e.control.value else "未选中"
            page.update()
        
        def radio_changed(e):
            radio_value.value = f"选择了: {e.control.value}"
            page.update()
        
        def slider_changed(e):
            slider_value.value = f"值: {int(e.control.value)}"
            page.update()
        
        def switch_changed(e):
            switch_value.value = "开启" if e.control.value else "关闭"
            page.update()
        
        def dropdown_changed(e):
            dropdown_value.value = f"选择了: {e.control.data}"
            page.update()
        
        return ft.Container(
            content=ft.Column([
                ft.Text("表单控件演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Checkbox(label="同意条款", on_change=checkbox_changed),
                checkbox_value,
                ft.Divider(height=1),
                ft.RadioGroup(
                    content=ft.Column([
                        ft.Radio(value="选项1", label="选项 1"),
                        ft.Radio(value="选项2", label="选项 2"),
                        ft.Radio(value="选项3", label="选项 3"),
                    ]),
                    on_change=radio_changed
                ),
                radio_value,
                ft.Divider(height=1),
                ft.Slider(min=0, max=100, value=50, divisions=10, label="{value}%", on_change=slider_changed),
                slider_value,
                ft.Divider(height=1),
                ft.Switch(label="启用功能", on_change=switch_changed),
                switch_value,
                ft.Divider(height=1),
                ft.Dropdown(
                    label="选择城市",
                    options=[
                        ft.dropdown.Option("北京"),
                        ft.dropdown.Option("上海"),
                        ft.dropdown.Option("广州"),
                        ft.dropdown.Option("深圳"),
                    ],
                    on_select=dropdown_changed
                ),
                dropdown_value,
            ], spacing=10, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 4. 对话框和提示 ==========
    def build_dialogs():
        # 创建对话框实例（在函数外部创建，避免每次点击都创建新实例）
        dlg = ft.AlertDialog(
            title=ft.Text("提示"),
            content=ft.Text("这是一个警告对话框"),
            modal=True,
            open=False,
        )
        
        def close_dlg(e):
            dlg.open = False
            page.update()
        
        dlg.actions = [
            ft.TextButton("确定", on_click=close_dlg),
        ]
        
        def show_alert(e):
            page.show_dialog(dlg)
        
        # 创建 SnackBar
        def show_snackbar(e):
            snack_bar = ft.SnackBar(
                content=ft.Text("这是一个提示消息"),
                action="关闭",
            )
            page.show_dialog(snack_bar)
        
        # 创建 Banner
        def show_banner(e):
            def close_banner(e):
                page.pop_dialog()
            
            banner = ft.Banner(
                bgcolor=ft.Colors.AMBER_100,
                leading=ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, color=ft.Colors.AMBER, size=40),
                content=ft.Text("这是一个横幅提示消息"),
                open=True,
                actions=[
                    ft.TextButton("确定", on_click=close_banner),
                    ft.TextButton("取消", on_click=close_banner),
                ],
            )
            page.show_dialog(banner)
        
        return ft.Container(
            content=ft.Column([
                ft.Text("对话框和提示演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Button("显示警告对话框", on_click=show_alert, icon=ft.Icons.WARNING),
                ft.Button("显示提示消息", on_click=show_snackbar, icon=ft.Icons.NOTIFICATIONS),
                ft.Button("显示横幅", on_click=show_banner, icon=ft.Icons.CAMPAIGN),
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 5. 数据展示 ==========
    def build_data_display():
        # DataTable
        data_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("姓名")),
                ft.DataColumn(ft.Text("年龄")),
                ft.DataColumn(ft.Text("城市")),
            ],
            rows=[
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("张三")),
                    ft.DataCell(ft.Text("25")),
                    ft.DataCell(ft.Text("北京")),
                ]),
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("李四")),
                    ft.DataCell(ft.Text("30")),
                    ft.DataCell(ft.Text("上海")),
                ]),
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("王五")),
                    ft.DataCell(ft.Text("28")),
                    ft.DataCell(ft.Text("广州")),
                ]),
            ],
        )
        
        # ListView
        list_view = ft.ListView(
            height=200,
            controls=[
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.PERSON),
                    title=ft.Text(f"用户 {i}"),
                    subtitle=ft.Text(f"这是用户 {i} 的描述"),
                ) for i in range(1, 6)
            ],
        )
        
        return ft.Container(
            content=ft.Column([
                ft.Text("数据展示演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("数据表格:", size=16, weight=ft.FontWeight.BOLD),
                ft.Container(data_table, border=ft.border.Border.all(1)),
                ft.Text("列表视图:", size=16, weight=ft.FontWeight.BOLD),
                list_view,
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 6. 文件操作 ==========
    def build_file_operations():
        file_path_text = ft.Text("未选择文件", size=14, selectable=True)
        
        # 创建 FilePicker（不添加到 overlay，避免错误）
        file_picker = ft.FilePicker()
        save_file_picker = ft.FilePicker()
        
        async def pick_files(e):
            try:
                # pick_files 是异步方法，直接返回文件列表
                files = await file_picker.pick_files(allow_multiple=True)
                if files:
                    file_names = [f.name for f in files]
                    file_path_text.value = f"选择了 {len(files)} 个文件:\n" + "\n".join(file_names)
                else:
                    file_path_text.value = "未选择文件（用户取消）"
            except Exception as ex:
                file_path_text.value = f"文件选择出错: {str(ex)}\n\n提示：FilePicker 在某些平台可能需要特殊配置"
            page.update()
        
        async def save_file(e):
            try:
                # save_file 是异步方法，返回保存路径
                path = await save_file_picker.save_file(
                    dialog_title="保存文件",
                    file_name="example.txt",
                )
                if path:
                    file_path_text.value = f"保存到: {path}"
                else:
                    file_path_text.value = "未保存文件（用户取消）"
            except Exception as ex:
                file_path_text.value = f"文件保存出错: {str(ex)}\n\n提示：FilePicker 在某些平台可能需要特殊配置"
            page.update()
        
        return ft.Container(
            content=ft.Column([
                ft.Text("文件操作演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("使用说明:", size=16, weight=ft.FontWeight.BOLD),
                ft.Text("• 点击'选择文件'按钮会打开系统文件选择对话框\n• 可以选择单个或多个文件\n• 选择后会在下方显示文件名\n• 点击'保存文件'按钮会打开系统保存对话框", 
                       size=14, color=ft.Colors.GREY_700),
                ft.Divider(height=1),
                ft.Row([
                    ft.Button("选择文件", on_click=pick_files, icon=ft.Icons.FOLDER_OPEN, tooltip="打开文件选择对话框"),
                    ft.Button("保存文件", on_click=save_file, icon=ft.Icons.SAVE, tooltip="打开文件保存对话框"),
                ], spacing=10),
                ft.Divider(height=1),
                ft.Text("文件信息:", size=16, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=file_path_text,
                    padding=15,
                    bgcolor=ft.Colors.GREY_100,
                    border_radius=5,
                    border=ft.border.Border.all(1, ft.Colors.GREY_300),
                ),
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            padding=20,
            expand=True,
        )

    # ========== 7. 图表 ==========
    def build_charts():
        charts_content = []
        
        charts_content.append(ft.Text("图表演示", size=24, weight=ft.FontWeight.BOLD))
        charts_content.append(ft.Divider())
        
        if CHARTS_AVAILABLE:
            # 自动检测和配置 matplotlib 中文字体支持
            # Ubuntu 等 Linux 发行版默认不包含中文字体，需要手动安装
            import matplotlib.font_manager as fm
            
            # 常见的中文字体名称（按优先级排序）
            chinese_font_candidates = [
                'SimHei', 'Microsoft YaHei', 'SimSun',  # Windows 常见字体
                'WenQuanYi Micro Hei', 'WenQuanYi Zen Hei',  # Linux 常见字体
                'Noto Sans CJK SC', 'Noto Sans CJK TC',  # Google Noto 字体
                'Source Han Sans SC', 'Source Han Sans CN',  # Adobe 思源黑体
                'Droid Sans Fallback',  # Android 字体
                'AR PL UMing CN', 'AR PL UKai CN',  # 文鼎字体
            ]
            
            # 检测系统中可用的中文字体
            available_fonts = [f.name for f in fm.fontManager.ttflist]
            detected_chinese_font = None
            
            for candidate in chinese_font_candidates:
                if candidate in available_fonts:
                    detected_chinese_font = candidate
                    break
            
            # 配置字体：优先使用检测到的中文字体，否则使用回退方案
            if detected_chinese_font:
                plt.rcParams['font.sans-serif'] = [detected_chinese_font] + ['DejaVu Sans', 'sans-serif']
            else:
                # 如果没有找到中文字体，使用默认字体（会显示警告但不影响功能）
                plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial Unicode MS', 'sans-serif']
                # 添加提示信息到图表内容中
                charts_content.append(ft.Container(
                    content=ft.Column([
                        ft.Text("⚠️ 中文字体提示", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.ORANGE_700),
                        ft.Text("系统未检测到中文字体，图表中的中文标签可能无法正确显示。", size=12),
                        ft.Text("解决方案：", size=12, weight=ft.FontWeight.BOLD),
                        ft.Text("Ubuntu/Debian: sudo apt-get install fonts-noto-cjk", size=11, color=ft.Colors.GREY_700),
                        ft.Text("或: sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei", size=11, color=ft.Colors.GREY_700),
                    ], spacing=5),
                    padding=15,
                    bgcolor=ft.Colors.ORANGE_50,
                    border_radius=5,
                    border=ft.border.Border.all(1, ft.Colors.ORANGE_200),
                ))
                charts_content.append(ft.Divider(height=1))
            
            plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
            
            # 使用第三方图表库
            try:
                # ========== 折线图 ==========
                # 📊 matplotlib 负责绘制图表内容
                fig1, ax1 = plt.subplots(figsize=(6, 4))
                x_data = [1, 2, 3, 4, 5]
                y_data = [2, 4, 3, 5, 4]
                ax1.plot(x_data, y_data, marker='o', linewidth=2, markersize=8)
                ax1.set_title("折线图示例", fontsize=12)
                ax1.set_xlabel("X 轴")
                ax1.set_ylabel("Y 轴")
                ax1.grid(True, alpha=0.3)
                # 🔗 flet-charts 负责将 matplotlib 图表嵌入到 Flet 界面
                # 使用固定宽度和高度，避免无限大尺寸问题
                matplotlib_chart = fch.MatplotlibChart(figure=fig1, width=600, height=400, expand=False)
                charts_content.append(ft.Text("折线图", size=18, weight=ft.FontWeight.BOLD))
                charts_content.append(ft.Row([
                    ft.Container(
                        content=ft.Text("📊 matplotlib 绘制", size=12, color=ft.Colors.BLUE_700),
                        padding=5,
                        bgcolor=ft.Colors.BLUE_50,
                        border_radius=5,
                    ),
                    ft.Container(
                        content=ft.Text("🔗 flet-charts 嵌入", size=12, color=ft.Colors.GREEN_700),
                        padding=5,
                        bgcolor=ft.Colors.GREEN_50,
                        border_radius=5,
                    ),
                ], spacing=10))
                charts_content.append(matplotlib_chart)
                charts_content.append(ft.Divider(height=1))
                
                # ========== 柱状图 ==========
                # 📊 matplotlib 负责绘制图表内容
                fig2, ax2 = plt.subplots(figsize=(6, 4))
                categories = ['A', 'B', 'C', 'D']
                values = [3, 5, 4, 6]
                colors = ['#2196F3', '#4CAF50', '#F44336', '#FF9800']
                ax2.bar(categories, values, color=colors)
                ax2.set_title("柱状图示例", fontsize=12)
                ax2.set_xlabel("类别")
                ax2.set_ylabel("数值")
                ax2.grid(True, alpha=0.3, axis='y')
                # 🔗 flet-charts 负责将 matplotlib 图表嵌入到 Flet 界面
                matplotlib_bar = fch.MatplotlibChart(figure=fig2, width=600, height=400, expand=False)
                charts_content.append(ft.Text("柱状图", size=18, weight=ft.FontWeight.BOLD))
                charts_content.append(ft.Row([
                    ft.Container(
                        content=ft.Text("📊 matplotlib 绘制", size=12, color=ft.Colors.BLUE_700),
                        padding=5,
                        bgcolor=ft.Colors.BLUE_50,
                        border_radius=5,
                    ),
                    ft.Container(
                        content=ft.Text("🔗 flet-charts 嵌入", size=12, color=ft.Colors.GREEN_700),
                        padding=5,
                        bgcolor=ft.Colors.GREEN_50,
                        border_radius=5,
                    ),
                ], spacing=10))
                charts_content.append(matplotlib_bar)
                charts_content.append(ft.Divider(height=1))
                
                # ========== 饼图 ==========
                # 📊 matplotlib 负责绘制图表内容
                fig3, ax3 = plt.subplots(figsize=(6, 4))
                sizes = [30, 40, 30]
                labels = ['蓝色', '绿色', '红色']
                colors_pie = ['#2196F3', '#4CAF50', '#F44336']
                ax3.pie(sizes, labels=labels, colors=colors_pie, autopct='%1.1f%%', startangle=90)
                ax3.set_title("饼图示例", fontsize=12)
                # 🔗 flet-charts 负责将 matplotlib 图表嵌入到 Flet 界面
                matplotlib_pie = fch.MatplotlibChart(figure=fig3, width=600, height=400, expand=False)
                charts_content.append(ft.Text("饼图", size=18, weight=ft.FontWeight.BOLD))
                charts_content.append(ft.Row([
                    ft.Container(
                        content=ft.Text("📊 matplotlib 绘制", size=12, color=ft.Colors.BLUE_700),
                        padding=5,
                        bgcolor=ft.Colors.BLUE_50,
                        border_radius=5,
                    ),
                    ft.Container(
                        content=ft.Text("🔗 flet-charts 嵌入", size=12, color=ft.Colors.GREEN_700),
                        padding=5,
                        bgcolor=ft.Colors.GREEN_50,
                        border_radius=5,
                    ),
                ], spacing=10))
                charts_content.append(matplotlib_pie)
                
            except Exception as e:
                import traceback
                error_msg = traceback.format_exc()
                charts_content.append(ft.Text("❌ 图表库加载出错", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.RED))
                charts_content.append(ft.Text(f"错误信息: {str(e)}", size=12, color=ft.Colors.RED))
                charts_content.append(ft.Text("请检查 flet-charts 和 matplotlib 是否正确安装", 
                                            size=12, color=ft.Colors.GREY_600))
                charts_content.append(ft.Text(f"详细错误:\n{error_msg}", size=10, color=ft.Colors.GREY_500, 
                                            selectable=True))
        else:
            charts_content.append(ft.Text("提示：可以安装 flet-charts 和 matplotlib 来使用专业图表", 
                                         size=12, color=ft.Colors.GREY_600, italic=True))
            charts_content.append(ft.Text("安装命令: uv add flet-charts matplotlib", 
                                         size=11, color=ft.Colors.GREY_500))
            charts_content.append(ft.Divider(height=1))
            # 使用基础表示
            return build_charts_fallback()
        
        return ft.Container(
            content=ft.Column(charts_content, spacing=20, scroll=ft.ScrollMode.AUTO),
            padding=20,
            expand=True,
        )
    
    def build_charts_fallback():
        # 基础视觉表示（当图表库不可用时）
        # ⚠️ 这是使用 Flet 基础控件模拟的图表，不是 matplotlib 或 flet-charts
        line_data = [(1, 2), (2, 4), (3, 3), (4, 5), (5, 4)]
        max_y = max(y for _, y in line_data)
        
        line_chart_container = ft.Container(
            content=ft.Stack([
                ft.Container(
                    width=400,
                    height=200,
                    bgcolor=ft.Colors.WHITE,
                    border=ft.border.Border.all(1, ft.Colors.GREY_300),
                ),
                *[
                    ft.Container(
                        content=ft.CircleAvatar(radius=5, bgcolor=ft.Colors.BLUE),
                        left=50 + i * 80,
                        top=180 - (y / max_y * 150),
                    ) for i, (x, y) in enumerate(line_data)
                ],
                *[
                    ft.Container(
                        content=ft.Text(f"({x},{y})", size=10),
                        left=40 + i * 80,
                        top=190,
                    ) for i, (x, y) in enumerate(line_data)
                ],
            ], width=400, height=200),
            padding=10,
        )
        
        bar_data = [("A", 3, ft.Colors.BLUE), ("B", 5, ft.Colors.GREEN), ("C", 4, ft.Colors.RED), ("D", 6, ft.Colors.AMBER)]
        max_bar = max(value for _, value, _ in bar_data)
        
        return ft.Container(
            content=ft.Column([
                ft.Text("图表演示（基础视觉表示）", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Text("⚠️ 这是使用 Flet 基础控件模拟的图表，不是 matplotlib 或 flet-charts", 
                                  size=12, color=ft.Colors.ORANGE_700),
                    padding=10,
                    bgcolor=ft.Colors.ORANGE_50,
                    border_radius=5,
                ),
                ft.Divider(),
                ft.Text("折线图示例", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("数据点: (1,2), (2,4), (3,3), (4,5), (5,4)", size=14, color=ft.Colors.GREY_700),
                line_chart_container,
                ft.Divider(height=1),
                ft.Text("柱状图示例", size=18, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.Column([
                        ft.Container(
                            content=ft.Text(str(value), size=14, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                            width=80,
                            height=int(value / max_bar * 150),
                            bgcolor=color,
                            alignment=ft.alignment.Alignment.CENTER,
                            border_radius=ft.BorderRadius.only(top_left=5, top_right=5),
                        ),
                        ft.Text(label, size=12, text_align=ft.TextAlign.CENTER),
                    ], spacing=5, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                    for label, value, color in bar_data
                ], spacing=15, alignment=ft.MainAxisAlignment.CENTER),
            ], spacing=20, scroll=ft.ScrollMode.AUTO),
            padding=20,
            expand=True,
        )

    # ========== 8. 图标和图片 ==========
    def build_icons_images():
        return ft.Container(
            content=ft.Column([
                ft.Text("图标和图片演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("图标:", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.Icon(ft.Icons.HOME, size=40, color=ft.Colors.BLUE),
                    ft.Icon(ft.Icons.FAVORITE, size=40, color=ft.Colors.RED),
                    ft.Icon(ft.Icons.SETTINGS, size=40, color=ft.Colors.GREY_400),
                    ft.Icon(ft.Icons.SEARCH, size=40, color=ft.Colors.GREEN),
                ], spacing=20),
                ft.Text("图标按钮:", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.IconButton(ft.Icons.THUMB_UP, tooltip="点赞"),
                    ft.IconButton(ft.Icons.SHARE, tooltip="分享"),
                    ft.IconButton(ft.Icons.DELETE, tooltip="删除", icon_color=ft.Colors.RED),
                ], spacing=10),
                ft.Text("头像:", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.CircleAvatar(content=ft.Icon(ft.Icons.PERSON), bgcolor=ft.Colors.BLUE),
                    ft.CircleAvatar(content=ft.Text("AB"), bgcolor=ft.Colors.GREEN),
                    ft.CircleAvatar(foreground_image_src="https://picsum.photos/100/100?random=1"),
                ], spacing=10),
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 9. 主题和动画 ==========
    def build_theme_animation():
        def toggle_theme(e):
            page.theme_mode = (
                ft.ThemeMode.DARK
                if page.theme_mode == ft.ThemeMode.LIGHT
                else ft.ThemeMode.LIGHT
            )
            page.update()
        
        animated_container = ft.Container(
            content=ft.Text("点击我", size=20),
            width=150,
            height=150,
            bgcolor=ft.Colors.BLUE,
            border_radius=10,
            alignment=ft.alignment.Alignment.CENTER,
            animate=ft.Animation(300, ft.AnimationCurve.BOUNCE_OUT),
        )
        
        def animate_container(e):
            animated_container.width = 200 if animated_container.width == 150 else 150
            animated_container.height = 200 if animated_container.height == 150 else 200
            animated_container.bgcolor = ft.Colors.GREEN if animated_container.bgcolor == ft.Colors.BLUE else ft.Colors.BLUE
            page.update()
        
        return ft.Container(
            content=ft.Column([
                ft.Text("主题和动画演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Button("切换主题", on_click=toggle_theme, icon=ft.Icons.BRIGHTNESS_4),
                ft.Text("动画容器:", size=16, weight=ft.FontWeight.BOLD),
                ft.GestureDetector(
                    content=animated_container,
                    on_tap=animate_container,
                ),
                ft.Text("点击上面的容器查看动画效果", style=ft.TextThemeStyle.BODY_SMALL),
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            expand=True,
        )

    # ========== 10. 导航 ==========
    def build_navigation():
        nav_index = 0
        nav_content = ft.Text("首页内容", size=20)
        
        def nav_changed(e):
            nonlocal nav_index
            nav_index = e.control.selected_index
            pages = ["首页", "搜索", "设置", "关于"]
            nav_content.value = f"{pages[nav_index]}内容"
            page.update()
        
        nav_bar = ft.NavigationBar(
            selected_index=0,
            on_change=nav_changed,
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.HOME, label="首页"),
                ft.NavigationBarDestination(icon=ft.Icons.SEARCH, label="搜索"),
                ft.NavigationBarDestination(icon=ft.Icons.SETTINGS, label="设置"),
                ft.NavigationBarDestination(icon=ft.Icons.INFO, label="关于"),
            ],
        )
        
        return ft.Container(
            content=ft.Column([
                ft.Text("导航演示", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                nav_content,
                ft.Container(height=400),  # 占位空间
            ], spacing=15, scroll=ft.ScrollMode.AUTO),
            expand=True,
        ), nav_bar

    # ========== 主界面 ==========
    # 内容容器
    content_container = ft.Container(padding=20, expand=True)
    
    # 构建所有内容
    nav_content, nav_bar = build_navigation()
    all_contents = [
        build_basic_controls(),
        build_layouts(),
        build_form_controls(),
        build_dialogs(),
        build_data_display(),
        build_file_operations(),
        build_charts(),
        build_icons_images(),
        build_theme_animation(),
        nav_content,
    ]
    
    # 创建 TabBar
    tab_bar = ft.TabBar(
        tabs=[
            ft.Tab(label="基础控件", icon=ft.Icons.WIDGETS),
            ft.Tab(label="布局系统", icon=ft.Icons.GRID_VIEW),
            ft.Tab(label="表单控件", icon=ft.Icons.CHECK_BOX),
            ft.Tab(label="对话框", icon=ft.Icons.MESSAGE),
            ft.Tab(label="数据展示", icon=ft.Icons.TABLE_CHART),
            ft.Tab(label="文件操作", icon=ft.Icons.FOLDER),
            ft.Tab(label="图表", icon=ft.Icons.BAR_CHART),
            ft.Tab(label="图标图片", icon=ft.Icons.IMAGE),
            ft.Tab(label="主题动画", icon=ft.Icons.ANIMATION),
            ft.Tab(label="导航", icon=ft.Icons.NAVIGATION),
        ],
    )
    
    # 创建 TabBarView - 设置 expand 以填充可用空间
    tab_bar_view = ft.TabBarView(
        controls=all_contents,
        expand=True,
    )
    
    # 创建 Tabs
    tabs = ft.Tabs(
        content=ft.Column([
            tab_bar,
            tab_bar_view,
        ], expand=True),
        length=len(all_contents),
        selected_index=0,
    )
    
    # 标签页切换事件
    def on_tab_change(e):
        idx = tabs.selected_index
        tab_bar_view.selected_index = idx
        
        # 为导航标签页添加底部导航栏
        if idx == 9:  # 导航标签页
            page.bottom_appbar = nav_bar
        else:
            page.bottom_appbar = None
        page.update()
    
    tabs.on_change = on_tab_change
    tab_bar.on_change = on_tab_change
    tab_bar_view.on_change = on_tab_change
    
    page.add(tabs)

# 设置全局异常处理器，抑制 MatplotlibChart 关闭时的正常清理错误
import warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)

def exception_handler(loop, context):
    """处理后台任务的异常，抑制应用关闭时的正常清理错误"""
    exception = context.get('exception')
    if exception and isinstance(exception, RuntimeError):
        if "Session closed" in str(exception):
            # 这是应用关闭时 MatplotlibChart 后台任务清理的正常错误，忽略
            return
    # 其他错误正常打印
    if loop and hasattr(loop, 'default_exception_handler'):
        loop.default_exception_handler(context)
    else:
        print(f"Unhandled exception: {context}", file=sys.stderr)

# 获取事件循环并设置异常处理器
try:
    # 使用新的 API 避免 DeprecationWarning
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    if loop:
        loop.set_exception_handler(exception_handler)
except:
    pass

ft.run(main)
