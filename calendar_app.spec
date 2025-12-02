# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

# 使用实际找到的Python DLL路径
python_dll_path = 'D:\\app\\Anaconda3\\envs\\py312\\python312.dll'

# 创建Analysis对象，指定入口脚本和其他设置
analysis = Analysis(['calendar_app.py'],
             pathex=['d:\\python_item\\ri_li'],
             binaries=[(python_dll_path, '.'), (python_dll_path, '_internal')],
             datas=[],
             hiddenimports=['tkinter', 'tkinter.ttk', 'tkinter.simpledialog', 'tkinter.messagebox'],
             hookspath=[],
             hooksconfig={},
             runtime_hooks=[],
             excludes=[],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)

# 创建PYZ文件（Python字节码存档）
pyz = PYZ(analysis.pure, analysis.zipped_data, cipher=block_cipher)

# 创建EXE文件
executable = EXE(pyz,
          analysis.scripts,
          [],
          exclude_binaries=True,
          name='calendar_app',
          debug=True,  # 开启调试模式以便排查问题
          bootloader_ignore_signals=False,
          strip=False,
          upx=False,  # 临时关闭UPX压缩以减少可能的问题
          console=True,  # 显示控制台窗口以便查看错误信息
          disable_windowed_traceback=False,
          target_arch=None,
          codesign_identity=None,
          entitlements_file=None,
          icon=None)  # 可以添加图标文件，格式为.ico

# 合并所有文件
coll = COLLECT(executable,
               analysis.binaries,
               analysis.zipfiles,
               analysis.datas,
               strip=False,
               upx=True,
               upx_exclude=[],
               name='calendar_app')