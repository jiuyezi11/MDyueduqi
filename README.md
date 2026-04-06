# md阅读器

<<<<<<< HEAD
本地文件阅读器，支持多种文件格式的预览和 Markdown 编辑。
=======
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
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232

---

## 📖 使用说明

<<<<<<< HEAD
### 启动方式

```bash
# 直接运行（自动打开浏览器）
python md_reader.py

# 被工作台调用（不打开浏览器）
python md_reader.py --no-browser
```

访问地址：`http://127.0.0.1:18766`

=======
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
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

<<<<<<< HEAD
1. **浏览文件**：左侧显示文件夹结构（文件名 + 大小 + 修改时间三列），点击进入目录，点击文件预览；隐藏文件（`.`开头）、系统目录（`$RECYCLE.BIN` 等）、黑名单目录不会显示
2. **编辑 Markdown**：点击左上角「编辑」按钮进入编辑模式，修改后点击「保存」写入文件
3. **切换文件**：如编辑内容未保存，会弹出提示
4. **折叠侧边栏**：点击工具栏右侧的 `‹` 按钮，侧边栏折叠为40px窄条，点击展开按钮 `›` 恢复
5. **切换主题**：点击「深色」或「浅色」按钮切换主题，刷新后自动记住选择

### 界面布局

``┌────────────────────────────────────────────────────────────┐
│┌────侧边栏────┐│                                            │
││ 编辑 阅读 保存‹││              内容预览区                    │
││ 路径输入 盘符 深色 浅色 ││                                 │
││ 文件树        ││                                            │
││              ││                                            │
└────────────────────────────────────────────────────────────┘
``

> **布局说明**：工具栏位于侧边栏顶部（折叠按钮在最左，三个操作按钮在最右）；路径操作区在工具栏下方，包含三个小按钮（盘符、深色、浅色）；三个按钮尺寸一致（padding: 4px 8px; font-size: 11px），样式统一为 secondary（白底边框）

- **侧边栏**：包含工具栏（编辑/阅读/保存/折叠）、路径输入（带盘符、深色、浅色按钮）、文件树
- **折叠时**：侧边栏缩至40px，工具栏隐藏，顶部显示展开按钮 `›`
- **宽度持久化**：拖拽调整宽度后自动保存，刷新后恢复
- **主题切换**：点击「深色」或「浅色」按钮切换，刷新后自动记住选择

---

## 🔧 维护指南

### ⚠️ 硬性规则

修改本项目任何文件时，必须完成以下全部步骤，缺一不可：

- [ ] 1. 先读完本文档全部内容
- [ ] 2. 完成代码修改
- [ ] 3. 在下方「更新日志」新增一条，格式 `| YYYY-MM-DD | 改动描述 |`
- [ ] 4. 如果改了文件结构或 API，同步更新本文档对应章节
- [ ] 5. 检查步骤 3 和 4 是否已完成

违反以上任何一条视为未完成任务。
=======
1. **浏览文件**：左侧显示文件夹结构，点击进入目录，点击文件预览
2. **编辑 Markdown**：点击右上角「编辑」按钮进入编辑模式，修改后点击「保存」写入文件
3. **切换文件**：如编辑内容未保存，会弹出提示

---

## 🔧 开发者指南
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232

### 架构

```
md_reader.py    ← Python 后端（http.server，端口 18766）
index.html      ← 前端页面
```

前后端分离，后端提供文件读取 API，前端负责渲染。

### API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
<<<<<<< HEAD
| GET | `/api/files?path=<目录>` | 列出目录下的文件和文件夹，每项包含 `name` `size` `mtime`（Unix时间戳），已自动过滤隐藏/系统/黑名单目录 |
=======
| GET | `/api/files?path=<目录>` | 列出目录下的文件和文件夹 |
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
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

<<<<<<< HEAD
### 目录过滤配置（md_reader.py）

文件列表的三层过滤逻辑：

```python
# 1. 隐藏名过滤（以 . 开头）
if name.startswith('.'):
    continue

# 2. Windows API 系统属性检测
if is_system_dir(full_path):  # 过滤 $RECYCLE.BIN、System Volume Information 等
    continue

# 3. 名称黑名单（HIDDEN_NAMES）
if name in HIDDEN_NAMES:
    continue
```

**黑名单配置**：打开 `md_reader.py`，找到顶部的 `HIDDEN_NAMES` 列表，添加新名称后重启后端生效：

```python
HIDDEN_NAMES = [
    '$RECYCLE.BIN',
    'System Volume Information',
    # 添加更多...
]
```

### 布局相关 CSS 类

| 类名 | 说明 |
|------|------|
| `.main` | 外层容器，`position: relative` 为绝对定位基准 |
| `.sidebar` | 侧边栏，默认宽度310px，`.collapsed` 时宽度40px |
| `.sidebar-toolbar` | 工具栏，折叠时 `display: none` |
| `.sidebar-content` | 文件树区域，折叠时 `display: none` |
| `.expand-btn` | 独立展开按钮，绝对定位 `left:40px;top:8px`，折叠时显示 |
| `.collapse-btn` | 工具栏内的折叠按钮，折叠时旋转180deg（但toolbar隐藏所以看不到） |
| `.resizer` | 拖拽条，宽度3px，折叠时 `display: none` |

### 按钮状态逻辑

| 状态 | 编辑按钮 | 阅读按钮 | 保存按钮 |
|------|----------|----------|----------|
| 不可编辑文件 | `.disabled` 灰色禁用 | `.disabled` 灰色禁用 | `.disabled` 灰色禁用 |
| 阅读模式（可编辑） | 正常可用 | `.active` 绿色当前 | `.disabled` 灰色禁用 |
| 编辑模式 | `.active` 绿色当前 | 正常可用 | `.active` 绿色可用 |

按钮样式通过 `.mode-btn` + `.active` / `.disabled` 类控制，使用 `updateModeButtons()` 函数切换。

### 深色模式实现

使用 CSS 变量实现深色/浅色主题切换。

**CSS 变量定义**：
```css
:root {
    --bg-primary: #fff;
    --bg-secondary: #fafafa;
    --bg-tertiary: #f5f5f5;
    --bg-page: #ededed;
    --text-primary: #333;
    --text-secondary: #666;
    --text-tertiary: #999;
    --text-input: #000;
    --border-color: #d9d9d9;
    --accent-color: #07c160;
    --accent-hover: #06ad56;
    --scrollbar-bg: rgba(0,0,0,0.1);
    --scrollbar-thumb: rgba(0,0,0,0.2);
}

:root.dark {
    --bg-primary: #1a1a1a;
    --bg-secondary: #2d2d2d;
    --bg-tertiary: #3d3d3d;
    --bg-page: #0d0d0d;
    --text-primary: #e0e0e0;
    --text-secondary: #a0a0a0;
    --text-tertiary: #707070;
    --text-input: #e0e0e0;
    --border-color: #404040;
    --accent-color: #07c160;
    --accent-hover: #05a050;
    --scrollbar-bg: rgba(255,255,255,0.1);
    --scrollbar-thumb: rgba(255,255,255,0.2);
}
```

**切换函数**：
- `setTheme('light')` - 切换到浅色模式
- `setTheme('dark')` - 切换到深色模式
- 主题选择保存在 `localStorage`，刷新后自动恢复

**HTML 按钮**：
```html
<button id="btnLight" onclick="setTheme('light')">浅色</button>
<button id="btnDark" onclick="setTheme('dark')">深色</button>
```

**变量化元素**：共约 127 处颜色值改为 CSS 变量，包括：
- 背景色（bg-primary/secondary/tertiary/page）
- 文字色（text-primary/secondary/tertiary/input）
- 边框色（border-color）
- 强调色（accent-color/hover）
- 滚动条色（scrollbar-bg/thumb）

=======
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
---

## 📝 更新日志

| 日期 | 改动 |
|------|------|
<<<<<<< HEAD
| 2026-04-06 | README文档化：操作说明第1条补充三列显示（文件名+大小+修改时间）及过滤说明；API接口表格 /api/files 说明补充 `mtime` 字段和过滤说明；维护指南新增「目录过滤配置」章节（含三层过滤逻辑和 HIDDEN_NAMES 配置方法） |
| 2026-04-06 | 布局优化：深色/浅色按钮移至路径输入区，与盘符并排，三个按钮尺寸缩小（padding:4px 8px; font-size:11px） |
| 2026-04-06 | UI优化：深色/浅色按钮改为secondary样式（白底边框），固定颜色无激活状态 |
| 2026-04-06 | 修复无文件时按钮样式bug：`.mode-btn.disabled` 添加 `!important` 解决CSS特异性冲突（按钮的 secondary+mode-btn 类优先级高于 disabled 类），使禁用时透明度样式正确生效；HTML disabled 属性静默拦截点击；移除alert实现完全一致的禁用体验 |
| 2026-04-06 | 侧边栏最大宽度从400px改为900px（CSS max-width + JS mousemove硬编码双重修改） |
| 2026-04-06 | 左侧列表过滤系统目录：后端 `_handle_list_files` 三层过滤（`.`开头隐藏名 / Windows API系统属性 / `HIDDEN_NAMES`黑名单），`$RECYCLE.BIN`、`System Volume Information` 等系统目录不再显示；黑名单支持后期手动添加更多名称 |
| 2026-04-06 | 文件列表增加最后修改时间：后端返回 `mtime`（Unix时间戳），前端 `formatTime()` 统一格式化为 `YYYY-M-D-HH:mm`（如 `2026-4-6-16:09`），主列表和子目录展开两处同步更新；文件名 `flex:1` 吃满剩余空间（最低优先级截断），大小 `flex-shrink:3` 优先收缩，时间 `flex-shrink:2` 次优先收缩 |
| 2026-04-05 | 新增深色模式：CSS变量实现主题切换，localStorage持久化 |
| 2026-04-05 | 布局重构：工具栏从顶部移到侧边栏内部，右侧变为纯内容区 |
| 2026-04-05 | 新增侧边栏折叠功能：折叠按钮 + 独立展开按钮（顶部位置） |
| 2026-04-05 | 新增侧边栏宽度拖拽调整 + localStorage 持久化 |
| 2026-04-05 | 按钮状态改为始终显示：通过 opacity/active/disabled 类控制状态 |
| 2026-04-05 | 修复滚动位置保留bug：使用 parentElement 获取真正滚动容器 |
| 2026-04-05 | 滚动条样式优化：宽度4px，颜色透明 |
| 2026-04-05 | 新增侧边栏折叠按钮，点击可折叠/展开左侧文件树 |
=======
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
| 2026-04-04 | 新增 .docx 和 .xlsx 预览功能 |
| 2026-04-03 | 新增编辑功能（编辑/阅读切换、保存、未保存提示） |
| 2026-04-03 | 新增字幕文件支持（SRT/VTT/ASS 时间轴表格） |
| 2026-04-03 | 新增代码文件语法高亮（40+ 语言） |
| 2026-04-03 | 新增 CSV/TSV 表格展示 |
| 2026-04-02 | 新增媒体预览（图片/视频/音频） |
| 2026-04-02 | 初版，仅支持 Markdown 预览 |
<<<<<<< HEAD
=======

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
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
