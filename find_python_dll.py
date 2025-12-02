import sys
import os

# 打印Python安装路径
print(f"Python安装路径: {sys.exec_prefix}")

# 尝试查找python312.dll
python_version = '312'
python_dll_name = f'python{python_version}.dll'
dll_path = os.path.join(sys.exec_prefix, python_dll_name)

if os.path.exists(dll_path):
    print(f"找到Python DLL: {dll_path}")
else:
    print(f"未在{sys.exec_prefix}中找到{dll_path}")
    # 尝试在Windows系统目录中查找
    system_dirs = [os.environ.get('SystemRoot', 'C:\\Windows'),
                  os.environ.get('SystemRoot', 'C:\\Windows') + '\\System32']
    
    for dir_path in system_dirs:
        dll_path = os.path.join(dir_path, python_dll_name)
        if os.path.exists(dll_path):
            print(f"在系统目录找到Python DLL: {dll_path}")
            break
    else:
        print(f"未找到{python_dll_name}")

# 打印Python版本信息
print(f"Python版本: {sys.version}")