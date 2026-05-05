# 🧹 AI Cache Cleaner

![GitHub stars](https://img.shields.io/github/stars/charminles/c-ai-cache-cleaner)
![GitHub forks](https://img.shields.io/github/forks/charminles/c-ai-cache-cleaner)
![GitHub issues](https://img.shields.io/github/issues/charminles/c-ai-cache-cleaner)
![License](https://img.shields.io/github/license/charminles/c-ai-cache-cleaner)

一款专为Windows用户设计的AI软件缓存清理工具，帮助您快速识别并安全清理各类AI应用产生的缓存文件。

---

## ✨ 功能特性

### 🎯 智能扫描
- 自动识别主流AI软件目录
- 支持 **Stable Diffusion**、**Ollama**、**LM Studio**、**豆包**、**文心一言**、**讯飞星火**、**剪映** 等
- 深度扫描用户数据目录和AppData

### 🛡️ 安全清理
- 智能保护重要文件（模型权重、配置文件等）
- 自动过滤 `.safetensors`, `.gguf`, `.ckpt` 等模型文件
- 清理前预览，确认后再执行

### 🖱️ 傻瓜式操作
- 一键扫描，一键清理
- 直观显示磁盘占用和释放空间
- 全中文界面，通俗易懂

---

## 🚀 快速开始

### 方法一：直接运行（需要Python）

```bash
# 克隆项目
git clone https://github.com/charminles/c-ai-cache-cleaner.git
cd c-ai-cache-cleaner

# 安装依赖
pip install -r requirements.txt

# 运行
python main.py
```

### 方法二：下载预编译EXE

从 [Releases](https://github.com/charminles/c-ai-cache-cleaner/releases) 页面下载最新版本，双击即可运行，无需安装。

### 方法三：自己打包

```bash
# 安装打包工具
pip install pyinstaller

# 打包成单文件EXE
pyinstaller --onefile --windowed --name "AICacheCleaner" --add-data "config;config" main.py

# 生成的EXE在 dist/AICacheCleaner.exe
```

---

## 📁 项目结构

```
c-ai-cache-cleaner/
├── config/              # 配置文件
│   └── config.yaml      # AI软件路径和清理规则
├── src/                 # 源代码
│   ├── core/            # 核心模块
│   │   ├── scanner.py   # 扫描引擎
│   │   └── cleaner.py   # 清理管理器
│   └── ui/              # 界面模块
│       └── main_window.py # 主界面
├── main.py              # 程序入口
├── requirements.txt     # 依赖列表
├── LICENSE             # MIT许可证
└── README.md           # 项目说明
```

---

## 🛠️ 支持的AI软件

| 软件 | 扫描路径 | 保护文件 |
|------|----------|----------|
| **Stable Diffusion** | `~/.stable-diffusion-webui`, `~/.automatic1111`, `~/ComfyUI` | `.safetensors`, `.ckpt`, `.pt`, `.pth`, `.onnx` |
| **Ollama** | `~/.ollama`, `%LOCALAPPDATA%/Ollama` | `.gguf`, `.bin` |
| **LM Studio** | `~/.lm-studio`, `%APPDATA%/LM Studio` | `.gguf`, `.bin`, `.safetensors` |
| **豆包** | `%APPDATA%/Doubao`, `%LOCALAPPDATA%/Doubao` | - |
| **文心一言** | `%APPDATA%/wenxin`, `%LOCALAPPDATA%/wenxin` | - |
| **讯飞星火** | `%APPDATA%/SparkDesk`, `%LOCALAPPDATA%/SparkDesk` | - |
| **剪映** | `%LOCALAPPDATA%/JianyingPro`, `%APPDATA%/JianyingPro` | - |

---

## 🗑️ 清理的文件类型

- 📊 **缓存文件**: `.cache`, `.tmp`, `.temp`
- 📝 **日志文件**: `.log`, `.jsonl`
- 🗑️ **临时文件**: 各类应用产生的临时数据

## 🛡️ 保护的文件类型

| 文件类型 | 扩展名 | 说明 |
|---------|--------|------|
| AI绘画模型 | `.safetensors`, `.ckpt`, `.pt`, `.pth`, `.onnx` | 神经网络权重文件 |
| 大语言模型 | `.gguf`, `.bin` | 量化模型文件 |

---

## 📈 使用效果

```
扫描完成！发现 156 个可清理文件

🎨 AI画画垃圾: 2.3 GB
🤖 模型临时垃圾: 5.1 GB
📝 日志垃圾: 128 MB
📦 其他缓存: 456 MB

🛡️ 重要文件（不会被删除）: 12 个
🗑️ 可以安全清理: 144 个文件（约 7.5 GB）
```

---

## 🔧 高级设置

懂技术的用户可以修改 `config/config.yaml` 来：
- 添加新的AI软件扫描路径
- 配置自定义文件后缀规则
- 设置白名单路径

---

## 📝 更新日志

### v1.0.0 (2024-xx-xx)
- ✅ 初始版本发布
- ✅ 支持主流AI软件扫描
- ✅ 智能文件保护
- ✅ 一键扫描清理
- ✅ 极简界面设计

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE)

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 贡献指南

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 💬 联系方式

如有问题或建议，请提交 Issue。

---

⭐ 如果这个工具对您有帮助，请给个 Star！

---

> **免责声明**: 本工具按"原样"提供，使用本工具造成的任何数据丢失或系统问题，开发者不承担责任。请在使用前确保重要数据已备份。