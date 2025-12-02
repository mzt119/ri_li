# 实时日历与备忘录应用

## 打包为可执行文件（App形式）

### 1. 安装打包工具

使用PyInstaller将Python应用打包为独立的可执行文件（.exe）：

```bash
pip install pyinstaller
```

### 2. 创建打包配置（.spec文件）

项目中已包含`calendar_app.spec`配置文件，用于控制打包过程和参数。主要设置包括：

- 入口脚本：calendar_app.py
- 路径设置：当前项目目录
- 隐藏导入：tkinter相关模块
- 输出设置：不显示控制台窗口（GUI应用）

### 3. 执行打包命令

在项目目录下运行以下命令进行打包：

```bash
cd "d:\python item\ri li"
pyinstaller calendar_app.spec
```

### 4. 获取打包结果

打包成功后，可执行文件将位于以下位置：

```
d:\python item\ri li\dist\calendar_app\calendar_app.exe
```

### 5. 使用方法

- 直接双击`calendar_app.exe`文件即可启动应用
- 无需安装Python环境，应用可在其他Windows系统上独立运行
- 数据文件仍会保存在`calendar_data`目录中，建议将整个`calendar_app`文件夹复制到目标计算机

## 注意事项

- 打包后的应用仅支持Windows系统
- 首次运行可能需要一些时间初始化
- 如需自定义图标，可以在.spec文件中修改icon参数

这是一个使用Python tkinter开发的实时日历应用，具有日历视图、每日属性表格和备忘录功能。

## 功能特点

- **日历视图**：显示当前月份的日历，支持月份切换
- **每日属性表格**：可编辑和保存每日的不同属性（早中晚、运动等）
- **备忘录功能**：记录重要事件和待办事项
- **数据持久化**：自动保存用户编辑的数据到本地文件
- **响应式设计**：界面布局合理，使用方便

## 技术实现

- 使用tkinter构建GUI界面
- 使用JSON文件存储用户数据
- 实现了完整的数据增删改查功能
- 支持中文显示和日期格式化

## 完整代码

```python
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import calendar
import json
import os
from datetime import datetime, date
import locale

# 设置locale以支持中文显示
try:
    locale.setlocale(locale.LC_ALL, 'zh_CN.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_ALL, 'Chinese')
    except:
        print("无法设置中文locale，部分显示可能不是中文")

class CalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("实时日历与备忘录")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)
        
        # 设置中文字体
        self.font_config()
        
        # 当前日期
        self.today = date.today()
        self.current_year = self.today.year
        self.current_month = self.today.month
        
        # 默认属性列表
        self.attributes = ["早上", "中午", "晚上", "运动", "饮食", "工作", "学习", "其他"]
        
        # 数据文件路径
        self.data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calendar_data")
        self.data_file = os.path.join(self.data_dir, "calendar_data.json")
        self.notes_file = os.path.join(self.data_dir, "notes_data.json")
        
        # 确保数据目录存在
        os.makedirs(self.data_dir, exist_ok=True)
        
        # 加载数据
        self.load_data()
        
        # 创建界面
        self.create_widgets()
        
        # 显示当前月日历
        self.show_calendar()
        
    def font_config(self):
        """设置字体配置"""
        self.title_font = ("SimHei", 16, "bold")
        self.normal_font = ("SimHei", 10)
        self.header_font = ("SimHei", 11, "bold")
        
    def load_data(self):
        """加载保存的数据"""
        # 加载日历数据
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.calendar_data = json.load(f)
            except:
                self.calendar_data = {}
        else:
            self.calendar_data = {}
        
        # 加载备忘录数据
        if os.path.exists(self.notes_file):
            try:
                with open(self.notes_file, 'r', encoding='utf-8') as f:
                    self.notes_data = json.load(f)
            except:
                self.notes_data = {}
        else:
            self.notes_data = {}
    
    def save_data(self):
        """保存数据到文件"""
        # 保存日历数据
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.calendar_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            messagebox.showerror("保存错误", f"无法保存日历数据: {e}")
        
        # 保存备忘录数据
        try:
            with open(self.notes_file, 'w', encoding='utf-8') as f:
                json.dump(self.notes_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            messagebox.showerror("保存错误", f"无法保存备忘录数据: {e}")
    
    def create_widgets(self):
        """创建界面组件"""
        # 创建主框架
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 创建顶部日历控制区
        self.create_calendar_header()
        
        # 创建底部内容区（分左右两部分）
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # 左侧日历和属性表格
        self.left_frame = ttk.LabelFrame(self.content_frame, text="日历与属性")
        self.left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # 右侧备忘录
        self.right_frame = ttk.LabelFrame(self.content_frame, text="备忘录")
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # 创建备忘录区域
        self.create_notes_section()
        
        # 创建状态栏
        self.status_var = tk.StringVar()
        self.status_var.set(f"当前日期: {self.today.strftime('%Y年%m月%d日')}")
        self.status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_calendar_header(self):
        """创建日历控制头部"""
        self.header_frame = ttk.Frame(self.main_frame)
        self.header_frame.pack(fill=tk.X)
        
        # 上一月按钮
        self.prev_month_btn = ttk.Button(self.header_frame, text="<< 上一月", command=self.prev_month)
        self.prev_month_btn.pack(side=tk.LEFT, padx=5)
        
        # 月份显示
        self.month_label = ttk.Label(self.header_frame, text=f"{self.current_year}年{self.current_month}月", font=self.title_font)
        self.month_label.pack(side=tk.LEFT, padx=20)
        
        # 下一月按钮
        self.next_month_btn = ttk.Button(self.header_frame, text="下一月 >>", command=self.next_month)
        self.next_month_btn.pack(side=tk.LEFT, padx=5)
        
        # 今天按钮
        self.today_btn = ttk.Button(self.header_frame, text="回到今天", command=self.go_to_today)
        self.today_btn.pack(side=tk.LEFT, padx=5)
        
        # 属性管理按钮
        self.attr_btn = ttk.Button(self.header_frame, text="管理属性", command=self.manage_attributes)
        self.attr_btn.pack(side=tk.RIGHT, padx=5)
        
        # 保存按钮
        self.save_btn = ttk.Button(self.header_frame, text="保存数据", command=self.save_data)
        self.save_btn.pack(side=tk.RIGHT, padx=5)
    
    def create_notes_section(self):
        """创建备忘录区域"""
        # 备忘录工具栏
        self.notes_toolbar = ttk.Frame(self.right_frame)
        self.notes_toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        self.add_note_btn = ttk.Button(self.notes_toolbar, text="添加备忘录", command=self.add_note)
        self.add_note_btn.pack(side=tk.LEFT, padx=2)
        
        self.del_note_btn = ttk.Button(self.notes_toolbar, text="删除备忘录", command=self.delete_note)
        self.del_note_btn.pack(side=tk.LEFT, padx=2)
        
        # 备忘录列表
        self.notes_tree = ttk.Treeview(self.right_frame, columns=("date", "content"), show="headings", selectmode="browse")
        self.notes_tree.heading("date", text="日期")
        self.notes_tree.heading("content", text="内容")
        self.notes_tree.column("date", width=100, anchor=tk.CENTER)
        self.notes_tree.column("content", anchor=tk.W)
        self.notes_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 滚动条
        self.notes_scrollbar = ttk.Scrollbar(self.notes_tree, orient="vertical", command=self.notes_tree.yview)
        self.notes_tree.configure(yscroll=self.notes_scrollbar.set)
        self.notes_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 更新备忘录列表
        self.update_notes_list()
    
    def show_calendar(self):
        """显示日历和属性表格"""
        # 清空左侧框架中的所有组件
        for widget in self.left_frame.winfo_children():
            widget.destroy()
        
        # 更新月份显示
        self.month_label.config(text=f"{self.current_year}年{self.current_month}月")
        
        # 创建日历框架
        self.calendar_frame = ttk.Frame(self.left_frame)
        self.calendar_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 获取日历数据
        cal = calendar.monthcalendar(self.current_year, self.current_month)
        
        # 创建星期标题
        weekdays = ["日", "一", "二", "三", "四", "五", "六"]
        for i, day in enumerate(weekdays):
            ttk.Label(self.calendar_frame, text=day, font=self.header_font, anchor=tk.CENTER).grid(row=0, column=i, sticky=tk.NSEW)
        
        # 创建日期按钮和属性表格
        self.day_buttons = {}
        
        for week_idx, week in enumerate(cal):
            for day_idx, day in enumerate(week):
                if day != 0:
                    # 日期按钮
                    btn_style = ttk.Style()
                    btn_style.configure("DateButton.TButton", font=self.normal_font)
                    
                    # 检查是否是今天
                    is_today = (self.current_year == self.today.year and 
                               self.current_month == self.today.month and 
                               day == self.today.day)
                    
                    if is_today:
                        btn = ttk.Button(self.calendar_frame, text=str(day), style="DateButton.TButton",
                                        command=lambda d=day: self.select_day(d),
                                        width=8, cursor="hand2", padding=5)
                        btn.config(relief=tk.SUNKEN, foreground="blue")
                    else:
                        btn = ttk.Button(self.calendar_frame, text=str(day), style="DateButton.TButton",
                                        command=lambda d=day: self.select_day(d),
                                        width=8, cursor="hand2", padding=5)
                    
                    btn.grid(row=week_idx+1, column=day_idx, sticky=tk.NSEW, padx=1, pady=1)
                    self.day_buttons[day] = btn
        
        # 设置网格权重，使按钮能够扩展
        for i in range(7):
            self.calendar_frame.grid_columnconfigure(i, weight=1, uniform="calendar")
        for i in range(len(cal)+1):
            self.calendar_frame.grid_rowconfigure(i, weight=1, uniform="calendar")
        
        # 默认选择今天
        if is_today:
            self.select_day(self.today.day)
    
    def select_day(self, day):
        """选择日期并显示属性表格"""
        # 更新状态栏
        selected_date = date(self.current_year, self.current_month, day)
        self.status_var.set(f"当前选择: {selected_date.strftime('%Y年%m月%d日')}")
        
        # 更新按钮状态
        for d, btn in self.day_buttons.items():
            if d == day:
                btn.config(relief=tk.SUNKEN, foreground="blue")
            else:
                btn.config(relief=tk.RAISED, foreground="black")
        
        # 创建或更新属性表格
        self.show_attribute_table(selected_date)
        
        # 高亮显示当天的备忘录
        self.highlight_day_notes(selected_date)
    
    def show_attribute_table(self, selected_date):
        """显示属性表格"""
        # 检查是否已有属性表格框架
        if hasattr(self, 'attribute_table_frame'):
            self.attribute_table_frame.destroy()
        
        # 创建属性表格框架
        self.attribute_table_frame = ttk.LabelFrame(self.left_frame, text=f"{selected_date.strftime('%Y年%m月%d日')} 属性")
        self.attribute_table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 创建表格
        self.attribute_entries = {}
        
        for i, attr in enumerate(self.attributes):
            ttk.Label(self.attribute_table_frame, text=attr, font=self.normal_font, width=8).grid(row=i, column=0, sticky=tk.W, padx=5, pady=2)
            
            # 获取该日期的属性数据
            date_key = selected_date.isoformat()
            attr_value = ""
            if date_key in self.calendar_data and attr in self.calendar_data[date_key]:
                attr_value = self.calendar_data[date_key][attr]
            
            # 创建可编辑的文本框
            entry = ttk.Entry(self.attribute_table_frame, width=30, font=self.normal_font)
            entry.insert(0, attr_value)
            entry.grid(row=i, column=1, sticky=tk.EW, padx=5, pady=2)
            
            # 绑定焦点失去事件，自动保存
            entry.bind("<FocusOut>", lambda event, date=date_key, attr=attr, entry=entry: 
                       self.save_attribute(date, attr, entry.get()))
            
            self.attribute_entries[attr] = entry
        
        # 设置列权重，使输入框能够扩展
        self.attribute_table_frame.grid_columnconfigure(1, weight=1)
    
    def save_attribute(self, date_key, attr, value):
        """保存属性值"""
        if date_key not in self.calendar_data:
            self.calendar_data[date_key] = {}
        
        if value.strip():
            self.calendar_data[date_key][attr] = value.strip()
        else:
            # 如果值为空，删除该属性
            if attr in self.calendar_data[date_key]:
                del self.calendar_data[date_key][attr]
        
        # 自动保存
        # self.save_data()
    
    def prev_month(self):
        """显示上一个月"""
        self.current_month -= 1
        if self.current_month < 1:
            self.current_month = 12
            self.current_year -= 1
        self.show_calendar()
    
    def next_month(self):
        """显示下一个月"""
        self.current_month += 1
        if self.current_month > 12:
            self.current_month = 1
            self.current_year += 1
        self.show_calendar()
    
    def go_to_today(self):
        """回到今天"""
        self.current_year = self.today.year
        self.current_month = self.today.month
        self.show_calendar()
    
    def manage_attributes(self):
        """管理属性列表"""
        attr_window = tk.Toplevel(self.root)
        attr_window.title("管理属性")
        attr_window.geometry("300x400")
        attr_window.transient(self.root)
        attr_window.grab_set()
        
        # 属性列表
        attr_frame = ttk.Frame(attr_window)
        attr_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        attr_listbox = tk.Listbox(attr_frame, font=self.normal_font)
        attr_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        for attr in self.attributes:
            attr_listbox.insert(tk.END, attr)
        
        scrollbar = ttk.Scrollbar(attr_frame, orient="vertical", command=attr_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        attr_listbox.configure(yscroll=scrollbar.set)
        
        # 操作按钮
        btn_frame = ttk.Frame(attr_window)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # 添加属性
        def add_attr():
            attr = simpledialog.askstring("添加属性", "请输入新属性名称:", parent=attr_window)
            if attr and attr.strip() and attr.strip() not in self.attributes:
                self.attributes.append(attr.strip())
                attr_listbox.insert(tk.END, attr.strip())
        
        # 删除属性
        def del_attr():
            selected = attr_listbox.curselection()
            if selected:
                attr = attr_listbox.get(selected[0])
                if messagebox.askyesno("删除属性", f"确定要删除'{attr}'吗？"):
                    self.attributes.remove(attr)
                    attr_listbox.delete(selected[0])
        
        # 编辑属性
        def edit_attr():
            selected = attr_listbox.curselection()
            if selected:
                old_attr = attr_listbox.get(selected[0])
                new_attr = simpledialog.askstring("编辑属性", "请输入新属性名称:", 
                                                initialvalue=old_attr, parent=attr_window)
                if new_attr and new_attr.strip() and new_attr.strip() not in self.attributes:
                    index = self.attributes.index(old_attr)
                    self.attributes[index] = new_attr.strip()
                    attr_listbox.delete(selected[0])
                    attr_listbox.insert(selected[0], new_attr.strip())
        
        ttk.Button(btn_frame, text="添加", command=add_attr).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="编辑", command=edit_attr).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="删除", command=del_attr).pack(side=tk.LEFT, padx=5)
        
        # 保存按钮
        ttk.Button(attr_window, text="保存更改", command=lambda: [self.save_data(), attr_window.destroy()]).pack(padx=10, pady=10)
    
    def add_note(self):
        """添加备忘录"""
        note_window = tk.Toplevel(self.root)
        note_window.title("添加备忘录")
        note_window.geometry("400x300")
        note_window.transient(self.root)
        note_window.grab_set()
        
        # 日期选择
        date_frame = ttk.Frame(note_window)
        date_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(date_frame, text="日期:", font=self.normal_font).pack(side=tk.LEFT, padx=5)
        
        # 默认使用当前选择的日期或今天
        current_selection = self.status_var.get().split("当前选择: ")[-1]
        try:
            selected_date = datetime.strptime(current_selection, "%Y年%m月%d日").date()
        except:
            selected_date = self.today
        
        date_str = selected_date.isoformat()
        date_var = tk.StringVar(value=date_str)
        date_entry = ttk.Entry(date_frame, textvariable=date_var, width=15, font=self.normal_font)
        date_entry.pack(side=tk.LEFT, padx=5)
        ttk.Label(date_frame, text="(YYYY-MM-DD)", font=self.normal_font).pack(side=tk.LEFT)
        
        # 内容输入
        ttk.Label(note_window, text="备忘录内容:", font=self.normal_font).pack(anchor=tk.W, padx=10, pady=5)
        
        note_text = tk.Text(note_window, height=10, width=40, font=self.normal_font)
        note_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(note_text, orient="vertical", command=note_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        note_text.configure(yscroll=scrollbar.set)
        
        # 保存按钮
        def save_note():
            date_str = date_var.get()
            content = note_text.get("1.0", tk.END).strip()
            
            if not date_str:
                messagebox.showerror("错误", "请输入日期")
                return
            
            if not content:
                messagebox.showerror("错误", "请输入备忘录内容")
                return
            
            # 验证日期格式
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except:
                messagebox.showerror("错误", "日期格式不正确，请使用YYYY-MM-DD格式")
                return
            
            # 保存备忘录
            if date_str not in self.notes_data:
                self.notes_data[date_str] = []
            
            self.notes_data[date_str].append({
                "id": len(self.notes_data[date_str]) + 1,
                "content": content,
                "created_at": datetime.now().isoformat()
            })
            
            self.save_data()
            self.update_notes_list()
            note_window.destroy()
        
        btn_frame = ttk.Frame(note_window)
        btn_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(btn_frame, text="取消", command=note_window.destroy).pack(side=tk.RIGHT, padx=5)
        ttk.Button(btn_frame, text="保存", command=save_note).pack(side=tk.RIGHT, padx=5)
    
    def delete_note(self):
        """删除备忘录"""
        selected_item = self.notes_tree.selection()
        if selected_item:
            item = selected_item[0]
            date_str = self.notes_tree.item(item, "values")[0]
            content = self.notes_tree.item(item, "values")[1]
            
            if messagebox.askyesno("删除备忘录", f"确定要删除以下备忘录吗？\n日期: {date_str}\n内容: {content[:50]}..."):
                # 查找并删除备忘录
                for note in self.notes_data.get(date_str, []):
                    if note["content"] == content:
                        self.notes_data[date_str].remove(note)
                        break
                
                # 如果该日期没有备忘录了，删除该日期键
                if date_str in self.notes_data and not self.notes_data[date_str]:
                    del self.notes_data[date_str]
                
                self.save_data()
                self.update_notes_list()
    
    def update_notes_list(self):
        """更新备忘录列表"""
        # 清空现有列表
        for item in self.notes_tree.get_children():
            self.notes_tree.delete(item)
        
        # 添加备忘录
        for date_str, notes in sorted(self.notes_data.items()):
            for note in notes:
                self.notes_tree.insert("", tk.END, values=(date_str, note["content"]))
    
    def highlight_day_notes(self, selected_date):
        """高亮显示选中日期的备忘录"""
        date_str = selected_date.isoformat()
        
        # 先重置所有项的样式
        for item in self.notes_tree.get_children():
            self.notes_tree.item(item, tags=())
        
        # 高亮选中日期的备忘录
        for item in self.notes_tree.get_children():
            if self.notes_tree.item(item, "values")[0] == date_str:
                self.notes_tree.item(item, tags=("highlight",))
        
        # 设置高亮样式
        self.notes_tree.tag_configure("highlight", background="#e6f3ff")
    
    def prev_month(self):
        """显示上一个月"""
        self.current_month -= 1
        if self.current_month < 1:
            self.current_month = 12
            self.current_year -= 1
        self.show_calendar()
    
    def next_month(self):
        """显示下一个月"""
        self.current_month += 1
        if self.current_month > 12:
            self.current_month = 1
            self.current_year += 1
        self.show_calendar()
    
    def go_to_today(self):
        """回到今天的日期"""
        self.current_year = self.today.year
        self.current_month = self.today.month
        self.show_calendar()

if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarApp(root)
    
    # 确保程序退出时保存数据
    def on_closing():
        app.save_data()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    root.mainloop()
```

## 使用说明

### 运行应用

1. 确保您的系统已安装Python 3.6或更高版本
2. 直接运行上述Python代码：
   ```bash
   python calendar_app.py
   ```

### 主要功能

1. **日历导航**：
   - 使用"上一月"和"下一月"按钮切换月份
   - 点击"回到今天"快速返回当前日期

2. **日期选择**：
   - 点击日历中的日期选择特定日期
   - 被选中的日期会以蓝色显示

3. **属性编辑**：
   - 选择日期后，下方会显示该日期的属性表格
   - 可以编辑每个属性的值，离开输入框时自动保存
   - 点击"管理属性"可以添加、删除或修改属性类型

4. **备忘录管理**：
   - 点击"添加备忘录"创建新的备忘录
   - 选择备忘录后点击"删除备忘录"删除选中的备忘录
   - 选中日期后，该日期的备忘录会高亮显示

5. **数据保存**：
   - 系统会自动保存编辑的数据到`calendar_data`文件夹
   - 也可以手动点击"保存数据"按钮保存

## 文件说明

- 应用会在运行目录下创建`calendar_data`文件夹
- `calendar_data.json`：存储日历属性数据
- `notes_data.json`：存储备忘录数据

## 自定义扩展

### 添加新功能

1. **添加提醒功能**：可以扩展代码添加定时提醒功能
2. **添加统计图表**：可以使用matplotlib添加数据可视化图表
3. **添加导出功能**：可以添加数据导出为Excel或PDF的功能

### 修改界面样式

可以通过修改代码中的样式配置来自定义界面外观：
- 修改`font_config`方法中的字体设置
- 修改按钮样式和颜色配置
- 调整界面布局和组件尺寸

## 注意事项

- 应用需要tkinter库（Python标准库）
- 确保程序有写入权限以保存数据
- 数据存储在本地JSON文件中，请定期备份重要数据
- 支持中文显示，但需要确保系统中安装了中文字体

---

祝您使用愉快！如有任何问题或建议，请随时提出。