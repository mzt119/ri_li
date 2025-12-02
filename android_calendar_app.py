#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Android版本日历应用
基于Kivy/KivyMD框架开发
"""

import os
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.storage.jsonstore import JsonStore
from datetime import datetime, date, timedelta
import calendar
import locale

# 尝试设置中文locale
try:
    locale.setlocale(locale.LC_ALL, 'zh_CN.UTF-8')
except:
    # 如果失败，使用系统默认设置
    pass

# Kivy语言定义
KV = '''
<DateButton>:
    size_hint: None, None
    size: dp(48), dp(48)
    font_size: dp(16)
    background_color: 0.1, 0.1, 0.6, 0.8 if self.is_today else 0.1, 0.1, 0.6, 0.4
    color: 1, 1, 1, 1

<CalendarScreen>:
    name: 'calendar'
    BoxLayout:
        orientation: 'vertical'
        
        # 顶部导航栏
        BoxLayout:
            orientation: 'horizontal'
            size_hint_y: 0.1
            padding: dp(10)
            spacing: dp(10)
            
            Button:
                text: '上个月'
                on_press: root.prev_month()
                background_color: 0.1, 0.5, 0.8, 1
                color: 1, 1, 1, 1
            
            Label:
                id: month_label
                text: ''
                font_size: dp(20)
                bold: True
            
            Button:
                text: '下个月'
                on_press: root.next_month()
                background_color: 0.1, 0.5, 0.8, 1
                color: 1, 1, 1, 1
        
        # 星期标题行
        GridLayout:
            cols: 7
            size_hint_y: 0.1
            padding: dp(5)
            
            Label:
                text: '日'
                font_size: dp(16)
                color: 1, 0, 0, 1
            Label:
                text: '一'
                font_size: dp(16)
            Label:
                text: '二'
                font_size: dp(16)
            Label:
                text: '三'
                font_size: dp(16)
            Label:
                text: '四'
                font_size: dp(16)
            Label:
                text: '五'
                font_size: dp(16)
            Label:
                text: '六'
                font_size: dp(16)
                color: 0, 0, 1, 1
        
        # 日历网格
        GridLayout:
            id: calendar_grid
            cols: 7
            rows: 6
            size_hint_y: 0.4
            padding: dp(5)
            spacing: dp(5)
        
        # 底部操作栏
        BoxLayout:
            orientation: 'horizontal'
            size_hint_y: 0.1
            padding: dp(10)
            spacing: dp(10)
            
            Button:
                text: '添加备忘录'
                on_press: root.add_note_popup()
                background_color: 0.2, 0.8, 0.2, 1
                color: 1, 1, 1, 1
            
            Button:
                text: '管理属性'
                on_press: root.manage_attributes()
                background_color: 0.8, 0.6, 0.2, 1
                color: 1, 1, 1, 1
        
        # 备忘录列表
        ScrollView:
            size_hint_y: 0.3
            
            BoxLayout:
                id: notes_list
                orientation: 'vertical'
                padding: dp(10)
                spacing: dp(5)

<NotePopup>:
    title: '添加备忘录'
    size_hint: 0.9, 0.8
    
    BoxLayout:
        orientation: 'vertical'
        padding: dp(10)
        spacing: dp(10)
        
        Label:
            text: '选择日期: '
            font_size: dp(16)
        
        TextInput:
            id: note_date_input
            text: ''
            font_size: dp(16)
            hint_text: 'YYYY-MM-DD'
        
        Label:
            text: '备忘录内容: '
            font_size: dp(16)
        
        TextInput:
            id: note_content_input
            multiline: True
            font_size: dp(16)
            hint_text: '请输入备忘录内容...'
        
        BoxLayout:
            orientation: 'horizontal'
            spacing: dp(10)
            
            Button:
                text: '取消'
                on_press: root.dismiss()
                background_color: 0.8, 0.2, 0.2, 1
                color: 1, 1, 1, 1
            
            Button:
                text: '保存'
                on_press: root.save_note()
                background_color: 0.2, 0.8, 0.2, 1
                color: 1, 1, 1, 1
'''

# 自定义日期按钮类
class DateButton(Button):
    def __init__(self, day=None, is_today=False, **kwargs):
        super(DateButton, self).__init__(**kwargs)
        self.day = day
        self.is_today = is_today
        self.text = str(day) if day else ''
        if not day:
            self.disabled = True
            self.opacity = 0

# 备忘录弹窗
class NotePopup(Popup):
    def __init__(self, app, selected_date, **kwargs):
        super(NotePopup, self).__init__(**kwargs)
        self.app = app
        self.selected_date = selected_date
        
        # 设置默认日期为选中的日期
        Clock.schedule_once(self.set_default_date, 0)
    
    def set_default_date(self, dt):
        if self.selected_date:
            self.ids.note_date_input.text = self.selected_date.isoformat()
    
    def save_note(self):
        date_str = self.ids.note_date_input.text
        content = self.ids.note_content_input.text.strip()
        
        if not date_str or not content:
            # 显示错误提示
            error_popup = Popup(
                title='错误',
                content=Label(text='日期和内容不能为空'),
                size_hint=(0.7, 0.4)
            )
            error_popup.open()
            return
        
        try:
            # 验证日期格式
            date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
            
            # 保存备忘录
            if date_str not in self.app.notes_data:
                self.app.notes_data[date_str] = []
            
            self.app.notes_data[date_str].append({
                'id': len(self.app.notes_data[date_str]) + 1,
                'content': content,
                'created_at': datetime.now().isoformat()
            })
            
            # 保存数据
            self.app.save_data()
            self.app.update_notes_list()
            self.dismiss()
            
        except ValueError:
            error_popup = Popup(
                title='错误',
                content=Label(text='日期格式不正确，请使用YYYY-MM-DD格式'),
                size_hint=(0.7, 0.4)
            )
            error_popup.open()

# 日历屏幕
class CalendarScreen(Screen):
    def __init__(self, **kwargs):
        super(CalendarScreen, self).__init__(**kwargs)
        self.app = App.get_running_app()
        self.current_date = date.today()
        self.selected_date = None
        
        # 初始化日历显示
        Clock.schedule_once(self.initialize_calendar, 0)
    
    def initialize_calendar(self, dt):
        self.update_calendar()
        self.update_month_label()
    
    def update_calendar(self):
        # 清空日历网格
        self.ids.calendar_grid.clear_widgets()
        
        year = self.current_date.year
        month = self.current_date.month
        today = date.today()
        
        # 获取当月日历
        cal = calendar.monthcalendar(year, month)
        
        # 填充日历网格
        for week in cal:
            for day in week:
                is_today = (year == today.year and month == today.month and day == today.day)
                btn = DateButton(day=day, is_today=is_today)
                if day:
                    btn.bind(on_press=lambda instance, d=day: self.select_day(d))
                self.ids.calendar_grid.add_widget(btn)
    
    def update_month_label(self):
        self.ids.month_label.text = f'{self.current_date.year}年{self.current_date.month}月'
    
    def prev_month(self):
        # 上个月
        if self.current_date.month == 1:
            self.current_date = date(self.current_date.year - 1, 12, 1)
        else:
            self.current_date = date(self.current_date.year, self.current_date.month - 1, 1)
        self.update_calendar()
        self.update_month_label()
    
    def next_month(self):
        # 下个月
        if self.current_date.month == 12:
            self.current_date = date(self.current_date.year + 1, 1, 1)
        else:
            self.current_date = date(self.current_date.year, self.current_date.month + 1, 1)
        self.update_calendar()
        self.update_month_label()
    
    def select_day(self, day):
        # 选中日期
        self.selected_date = date(self.current_date.year, self.current_date.month, day)
        
        # 高亮显示选中日期的备忘录
        self.highlight_day_notes()
    
    def highlight_day_notes(self):
        # 刷新备忘录列表，高亮显示选中日期的备忘录
        self.app.update_notes_list(self.selected_date)
    
    def add_note_popup(self):
        # 显示添加备忘录弹窗
        popup = NotePopup(app=self.app, selected_date=self.selected_date)
        popup.open()
    
    def manage_attributes(self):
        # 管理属性功能，后续实现
        popup = Popup(
            title='管理属性',
            content=Label(text='属性管理功能开发中...'),
            size_hint=(0.7, 0.4)
        )
        popup.open()

# 主应用类
class AndroidCalendarApp(App):
    def __init__(self, **kwargs):
        super(AndroidCalendarApp, self).__init__(**kwargs)
        # 初始化数据存储
        self.calendar_data = {}
        self.notes_data = {}
        self.attributes = ['工作', '学习', '娱乐', '其他']
        
        # 数据存储路径 - 兼容Android平台
        from kivy.app import platform
        if platform == 'android':
            # 在Android上使用应用的私有存储目录
            from android.storage import app_storage_path
            self.store_path = os.path.join(app_storage_path(), 'calendar_data.json')
        else:
            # 在其他平台上使用相对路径
            self.store_path = 'calendar_data.json'
        self.load_data()
    
    def build(self):
        # 加载KV字符串
        Builder.load_string(KV)
        
        # 设置窗口标题
        self.title = '日历备忘录'
        
        # 创建屏幕管理器
        sm = ScreenManager()
        sm.add_widget(CalendarScreen())
        
        return sm
    
    def on_start(self):
        # 应用启动时更新备忘录列表
        Clock.schedule_once(self.update_notes_list, 0.5)
    
    def load_data(self):
        # 尝试从存储加载数据
        try:
            store = JsonStore(self.store_path)
            if 'calendar_data' in store:
                self.calendar_data = store.get('calendar_data')['data']
            if 'notes_data' in store:
                self.notes_data = store.get('notes_data')['data']
            if 'attributes' in store:
                self.attributes = store.get('attributes')['data']
        except Exception as e:
            print(f"加载数据失败: {e}")
            # 使用默认数据
            self.calendar_data = {}
            self.notes_data = {}
            self.attributes = ['工作', '学习', '娱乐', '其他']
    
    def save_data(self):
        # 保存数据到存储
        try:
            store = JsonStore(self.store_path)
            store.put('calendar_data', data=self.calendar_data)
            store.put('notes_data', data=self.notes_data)
            store.put('attributes', data=self.attributes)
        except Exception as e:
            print(f"保存数据失败: {e}")
    
    def update_notes_list(self, selected_date=None):
        # 更新备忘录列表显示
        calendar_screen = self.root.get_screen('calendar')
        notes_list = calendar_screen.ids.notes_list
        
        # 清空列表
        notes_list.clear_widgets()
        
        # 按日期排序显示备忘录
        for date_str in sorted(self.notes_data.keys()):
            for note in self.notes_data[date_str]:
                # 创建备忘录条目
                note_box = BoxLayout(orientation='horizontal', spacing=dp(5), padding=dp(5))
                note_box.background_color = (0.2, 0.4, 0.6, 0.8) if selected_date and date_str == selected_date.isoformat() else (0.1, 0.1, 0.1, 0.5)
                
                date_label = Label(
                    text=date_str,
                    size_hint_x=0.3,
                    font_size=dp(14),
                    halign='left',
                    valign='middle'
                )
                date_label.text_size = date_label.size
                
                content_label = Label(
                    text=note['content'][:30] + ('...' if len(note['content']) > 30 else ''),
                    size_hint_x=0.7,
                    font_size=dp(14),
                    halign='left',
                    valign='middle'
                )
                content_label.text_size = content_label.size
                
                note_box.add_widget(date_label)
                note_box.add_widget(content_label)
                notes_list.add_widget(note_box)

if __name__ == '__main__':
    # 设置窗口大小（适合移动设备）
    Window.size = (360, 640)
    
    # 运行应用
    AndroidCalendarApp().run()