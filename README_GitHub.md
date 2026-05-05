# 🧹 AI Cache Cleaner

一款专为Windows用户设计的AI软件缓存清理工具，帮助您快速识别并安全清理各类AI应用产生的缓存文件。

## ✨ 功能特性

### 智能扫描
- 🎯 自动识别主流AI软件目录
- 🔍 支持 Stable Diffusion、Ollama、LM Studio、豆包、文心一言、讯飞星火、剪映等
- 📁 深度扫描用户数据目录和AppData

### 安全清理
- 🛡️ 智能保护重要文件（模型权重、配置文件等）
- ✅ 自动过滤 `.safetensors`, `.gguf`, `.ckpt` 等模型文件
- 📋 清理前预览，确认后再执行

### 傻瓜式操作
- 🖱️ 一键扫描，一键清理
- 📊 直观显示磁盘占用和释放空间
- 🌐 全中文界面，通俗易懂

## 🚀 快速开始

### 下载安装
```bash
# 克隆项目
git clone https://github.com/charminles/c-ai-cache-cleaner.git
cd c-ai-cache-cleaner

# 安装依赖
pip install -r requirements.txt

# 运行
python main.py
```

### 打包成EXE
```bash
# 安装打包工具
pip install pyinstaller

# 打包
pyinstaller --onefile --windowed --name "AICacheCleaner" --add-data "config;config" main.py

# 生成的EXE在 dist/AICacheCleaner.exe
```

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
├── README.md           # 项目说明
└── LICENSE             # 许可证
```

## 🛠️ 支持的AI软件

| 软件 | 扫描路径 | 保护文件 |
|------|----------|----------|
| **Stable Diffusion** | `~/.stable-diffusion-webui`, `~/.automatic1111`, `~/ComfyUI` | `.safetensors`, `.ckpt`, `.pt`, `.pth` |
| **Ollama** | `~/.ollama` | `.gguf`, `.bin` |
| **LM Studio** | `~/.lm-studio` | `.gguf`, `.bin` |
| **豆包** | `%APPDATA%/Doubao` | - |
| **文心一言** | `%APPDATA%/wenxin` | - |
| **讯飞星火** | `%APPDATA%/SparkDesk` | - |
| **剪映** | `%LOCALAPPDATA%/JianyingPro` | - |

## 🗑️ 清理的文件类型

- 📊 **缓存文件**: `.cache`, `.tmp`, `.temp`
- 📝 **日志文件**: `.log`, `.jsonl`
- 🗑️ **临时文件**: 各类应用产生的临时数据

## 🛡️ 保护的文件类型

- 🌟 **AI模型**: `.safetensors`, `.ckpt`, `.pt`, `.pth`, `.gguf`, `.bin`, `.onnx`
- 🔒 **配置文件**: 用户自定义设置

## 📈 使用效果

```
扫描完成！发现 156 个可清理文件
- AI画画垃圾: 2.3 GB
- 模型临时垃圾: 5.1 GB
- 日志垃圾: 128 MB

一键清理后释放约 7.5 GB 空间！
```

## 🔧 高级设置

懂技术的用户可以修改 `config/config.yaml` 来自定义：
- 添加新的AI软件扫描路径
- 配置自定义文件后缀规则
- 设置白名单路径

## 📝 更新日志

### v1.0.0
- ✅ 初始版本发布
- ✅ 支持主流AI软件扫描
- ✅ 智能文件保护
- ✅ 一键扫描清理

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 💬 联系方式

如有问题或建议，请提交 Issue 或发送邮件。

---

⭐ 如果这个工具对您有帮助，请给个 Star！