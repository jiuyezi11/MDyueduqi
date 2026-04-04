# md阅读器

一个轻量级的本地文件预览工具，无需安装，双击即用。

支持 Markdown 编辑、代码高亮、媒体预览、文档表格查看等 40+ 种文件格式。

---

## 🚀 快速开始

```bash
# 克隆或下载本项目
cd 01md阅读器

# 启动（自动打开浏览器）
python md_reader.py

# 访问地址
http://127.0.0.1:18766
```

> **环境要求**: Python 3.6+

---

## 📸 界面预览

> 截图占位，建议添加界面截图到 screenshots/ 目录

---

## 📖 使用说明

### 支持的文件格式

| 类型 | 格式 | 预览 | 编辑 |
|------|------|:----:|:----:|
| Markdown | `.md` `.markdown` | ✅ | ✅ |
| 图片 | `.jpg` `.png` `.gif` `.webp` `.bmp` `.svg` `.ico` | ✅ | ❌ |
| 视频 | `.mp4` `.webm` `.avi` `.mkv` `.mov` `.wmv` | ✅ | ❌ |
| 音频 | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.m4a` | ✅ | ❌ |
| 字幕 | `.srt` `.ass` `.vtt` `.sub` | ✅ | ✅ |
| 代码 | `.py` `.js` `.ts` `.json` `.yaml` `.xml` `.html` `.css` `.sql` `.java` `.go` 等 40+ | ✅ | ✅ |
| 数据 | `.csv` `.tsv` | ✅ | ✅ |
| 文本 | `.txt` `.log` | ✅ | ✅ |
| 文档 | `.docx` | ✅ | ❌ |
| 表格 | `.xlsx` `.xls` | ✅ | ❌ |

> **渲染方式**：Markdown → marked.js 渲染；代码 → highlight.js 语法高亮；字幕 → 时间轴表格；CSV → 表格解析；媒体 → HTML5 原生播放器；文本 → 纯文本展示

### 操作说明

1. **浏览文件**：左侧显示文件夹结构，点击进入目录，点击文件预览
2. **编辑 Markdown**：点击右上角「编辑」按钮进入编辑模式，修改后点击「保存」写入文件
3. **切换文件**：如编辑内容未保存，会弹出提示

---

## 🔧 开发者指南

### 架构

```
md_reader.py    ← Python 后端（http.server，端口 18766）
index.html      ← 前端页面
```

前后端分离，后端提供文件读取 API，前端负责渲染。

### API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/files?path=<目录>` | 列出目录下的文件和文件夹 |
| GET | `/api/read?path=<文件>` | 读取文件内容，返回 content、file_type、language |
| POST | `/api/write` | 写入文件，body: `{path, content}` |
| GET | `/api/media?path=<文件>` | 流式传输媒体文件（支持 Range 请求） |
| GET | `/api/select_folder` | 获取常用文件夹列表（C/D/E 盘） |

### 前端渲染逻辑

根据 `file_type` 字段决定渲染方式：

- `markdown` → marked.js 渲染 + highlight.js 代码块高亮
- `image` → `<img>` 标签
- `video` → `<video>` 标签
- `audio` → `<audio>` 标签
- `subtitle` → 前端解析 SRT/VTT/ASS，表格展示
- `code` → highlight.js 语法高亮
- `csv` → 前端解析，表格展示

### 前端依赖（CDN）

- `marked.js` — Markdown 解析
- `highlight.js` — 代码语法高亮

### 注意事项

- 文件路径包含中文时，前端需要 `encodeURIComponent` 编码，后端用 `unquote` 解码
- 视频播放依赖浏览器的 codec 支持，avi/mkv 等格式可能无法播放
- 编辑功能支持所有文本类文件（Markdown、字幕、代码、CSV、TXT 等），媒体/文档/表格文件为只读

---

## 📝 更新日志

| 日期 | 改动 |
|------|------|
| 2026-04-04 | 新增 .docx 和 .xlsx 预览功能 |
| 2026-04-03 | 新增编辑功能（编辑/阅读切换、保存、未保存提示） |
| 2026-04-03 | 新增字幕文件支持（SRT/VTT/ASS 时间轴表格） |
| 2026-04-03 | 新增代码文件语法高亮（40+ 语言） |
| 2026-04-03 | 新增 CSV/TSV 表格展示 |
| 2026-04-02 | 新增媒体预览（图片/视频/音频） |
| 2026-04-02 | 初版，仅支持 Markdown 预览 |

---

## 📄 开源协议

本项目采用 [MIT 协议](LICENSE) 开源。

---

## 🤝 贡献指南

欢迎提交 Issue 和 PR！修改代码时请：

1. 先阅读本文档全部内容
2. 完成代码修改
3. 在「更新日志」新增一条记录
4. 如果改了文件结构或 API，同步更新本文档对应章节
