# 📸 微信公众号图片下载器

一个简单易用的微信公众号文章图片批量下载工具，支持通过文章链接一键下载所有图片并打包成ZIP文件。

<p>
  <img src="./assets/img.png" alt="项目预览图" width="600">
</p>

## 🌟 功能特点

- ✅ **一键下载**：输入微信文章链接即可自动抓取所有图片
- ✅ **多线程加速**：采用并发下载技术，大幅提升下载速度
- ✅ **智能识别**：自动解析多种图片标签属性（src、data-src等）
- ✅ **自定义路径**：支持指定图片保存目录
- ✅ **ZIP打包**：下载完成后可直接打包为压缩文件
- ✅ **实时预览**：下载过程中实时显示图片预览
- ✅ **友好界面**：现代化UI设计，操作简单直观

## 🛠 技术栈

- **后端框架**：Flask (Python)
- **前端框架**：HTML5 + CSS3 + JavaScript
- **UI库**：Tailwind CSS
- **图标库**：Font Awesome
- **核心依赖**：requests、BeautifulSoup4

## 📋 环境要求

- Python 3.7+
- pip 包管理器

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/wechat-image-downloader.git
cd wechat-image-downloader
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

> 如果没有requirements.txt文件，手动安装依赖：
```bash
pip install flask requests beautifulsoup4 lxml
```

### 3. 运行应用

```bash
python app.py
```

### 4. 访问应用

在浏览器中打开：`http://localhost:5000`

## 📖 使用说明

### 基本使用

1. 在输入框中粘贴微信公众号文章链接
2. （可选）指定保存目录名称
3. 点击「🚀 开始下载」按钮
4. 等待下载完成，查看预览图片
5. 可选择点击「📦 打包为ZIP下载」将图片打包下载

### 示例链接格式

```
https://mp.weixin.qq.com/s/xxxxxxxxxxxxxx
```

### 配置参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| 端口 | 5000 | Flask服务运行端口 |
| 超时时间 | 15秒 | 请求超时设置 |
| 最大线程数 | 12 | 并发下载线程数量 |
| 默认保存目录 | downloads | 图片保存根目录 |

## 🏗 项目结构

```
wechat-image-downloader/
├── app.py              # Flask主应用
├── downloader.py       # 图片下载核心模块
├── templates/
│   └── index.html      # 前端页面模板
├── static/
│   └── style.css       # 样式文件
├── downloads/          # 默认图片保存目录
├── requirements.txt    # Python依赖列表
└── README.md          # 项目说明文档
```

## 🔧 核心功能详解

### 图片提取逻辑

```python
def extract_image_urls(html, base_url):
    # 支持多种图片属性识别
    attrs = ("src", "data-src", "data-original", 
             "data-lazy-src", "data-actualsrc", "data-srcs")
    # 自动处理相对路径转换为绝对路径
    # 过滤base64编码图片
```

### 多线程下载

- 使用`ThreadPoolExecutor`实现并发下载
- 默认12个线程同时下载
- 自动重命名避免文件冲突
- 格式：`Weixin Image_2024-01-01_120000_001.jpg`

### 错误处理

- 网络请求超时处理
- 图片下载失败重试机制
- 友好的错误提示信息
- 异常情况下的程序稳定性保障

## ⚙️ 配置选项

在 `downloader.py` 中可以调整以下参数：

```python
TIMEOUT = 15        # 请求超时时间（秒）
MAX_WORKERS = 12    # 最大并发线程数
HEADERS = {         # 请求头配置
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}
```

## 🔒 注意事项

⚠️ **重要提醒**：

1. 请遵守相关法律法规，仅下载自己有权使用的图片
2. 尊重原创作者版权，不得用于商业用途
3. 建议在合理范围内使用，避免对服务器造成过大压力
4. 部分微信文章可能有防盗链机制，如遇下载失败属正常现象

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

### 开发流程

1. Fork 本仓库
2. 创建功能分支：`git checkout -b feature/YourFeature`
3. 提交更改：`git commit -am 'Add some feature'`
4. 推送到分支：`git push origin feature/YourFeature`
5. 创建 Pull Request

### 代码规范

- 遵循PEP 8 Python编码规范
- 函数和类需要适当的注释说明
- 前端代码保持语义化和可维护性

## 📄 许可证

本项目采用 MIT License 开源协议。详情请参见 [LICENSE](LICENSE) 文件。

## 💬 联系方式

如有问题或建议，欢迎通过以下方式联系：

- 提交 [Issue](https://github.com/yourusername/wechat-image-downloader/issues)
- 发送邮件至：your-email@example.com

## 🙏 致谢

感谢以下开源项目：

- [Flask](https://flask.palletsprojects.com/) - Python Web框架
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - HTML解析库
- [Tailwind CSS](https://tailwindcss.com/) - CSS框架
- [Font Awesome](https://fontawesome.com/) - 图标库

---

<p align="center">Made with ❤️ for WeChat Article Image Downloading</p>