# 日历备忘录应用 - Android APK打包指南

## 重要说明

请注意，**在Windows环境下无法直接使用buildozer打包Android APK文件**。这是因为buildozer依赖于Linux环境中的多个工具链。本指南将说明如何在Linux环境中完成APK的最终打包。

## 准备步骤

### 在Linux系统中准备环境（Ubuntu/Debian推荐）

1. **安装必要的依赖项**：
   ```bash
   sudo apt-get update
   sudo apt-get install -y build-essential ccache git python3 python3-dev python3-pip python3-setuptools python3-virtualenv libncurses5-dev libgdbm-dev libnss3-dev libssl-dev libreadline-dev libffi-dev wget
   ```

2. **安装Java开发环境**：
   ```bash
   sudo apt-get install -y default-jdk
   ```

3. **安装Android SDK相关工具**：
   ```bash
   sudo apt-get install -y unzip zip openjdk-11-jdk
   ```

### 复制项目文件到Linux环境

1. 将以下文件复制到Linux系统的工作目录：
   - `android_calendar_app.py` - 主应用文件
   - `buildozer.spec` - 打包配置文件
   - `requirements.txt` - 依赖列表

## 在Linux中执行打包

1. **安装buildozer**：
   ```bash
   pip3 install --user buildozer
   ```

2. **初始化buildozer环境**（如果需要重新初始化）：
   ```bash
   buildozer init
   ```

3. **修改buildozer.spec文件**（如果需要调整配置）

4. **开始构建APK**：
   ```bash
   buildozer android debug
   ```

   > 注意：首次构建会下载大量依赖（包括Android SDK、NDK等），这可能需要较长时间和足够的存储空间（约10GB+）。

5. **构建完成后**，APK文件将位于 `bin/` 目录下

## 故障排除

1. **如果遇到权限问题**：
   ```bash
   chmod -R 755 .buildozer
   ```

2. **如果构建失败**，请检查错误信息并：
   - 确保所有依赖都已正确安装
   - 检查buildozer.spec配置是否正确
   - 清理之前的构建缓存：
     ```bash
     buildozer android clean
     ```

## 替代方案

如果没有Linux环境，您可以考虑：

1. **使用Docker容器**：使用预配置的Kivy/Buildozer Docker镜像
2. **使用WSL (Windows Subsystem for Linux)**：在Windows上启用WSL并安装Ubuntu
3. **使用云服务**：如GitHub Actions、GitLab CI等CI/CD服务进行构建

## 推荐的WSL设置步骤

1. **启用WSL**：
   ```powershell
   wsl --install -d Ubuntu
   ```

2. **启动WSL并按照上述Linux指南操作**

3. **访问Windows文件**：在WSL中，您可以通过 `/mnt/d/python_item/ri_li` 访问Windows上的项目文件

## 最终打包完成

成功构建的APK文件可以安装到Android设备上进行测试。构建完成后，您可以：

1. 通过USB将APK传输到Android设备
2. 启用「未知来源应用」安装权限
3. 安装并测试应用功能

## 后续优化

1. 添加应用图标和启动屏幕
2. 优化应用性能
3. 进行全面的兼容性测试
4. 考虑发布到应用商店

祝您打包顺利！