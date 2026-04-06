#!/usr/bin/env python3
"""
Markdown 文件阅读器 + 媒体预览
支持 md / 图片 / 视频 / 音乐 文件预览
双击运行，自动打开浏览器
被工作台调用时不自动打开浏览器
"""

import http.server
import json
import os
import sys
import webbrowser
from urllib.parse import unquote, quote
<<<<<<< HEAD
import ctypes
from ctypes import wintypes

# ========== Windows API ==========
FILE_ATTRIBUTE_SYSTEM = 0x4
FILE_ATTRIBUTE_REPARSE_POINT = 0x400

kernel32 = ctypes.windll.kernel32
GetFileAttributesW = kernel32.GetFileAttributesW

def is_system_dir(full_path):
    """通过 Windows API 检测是否为系统属性目录（如 $RECYCLE.BIN、System Volume Information）"""
    try:
        attrs = GetFileAttributesW(full_path)
        if attrs == -1:
            return False
        return bool(attrs & (FILE_ATTRIBUTE_SYSTEM | FILE_ATTRIBUTE_REPARSE_POINT))
    except:
        return False

# ========== 文件过滤黑名单 ==========
# 名称黑名单：所有以这些名称命名的目录都会被过滤（不受系统属性限制）
# 后期可在此列表中添加更多想隐藏的目录名称
HIDDEN_NAMES = [
    '$RECYCLE.BIN',
    'System Volume Information',
]
=======
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232

# 设置工作目录到脚本所在位置
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

print(f"工作目录: {SCRIPT_DIR}")

PORT = 18766  # md阅读器后端端口

# 支持预览的文件类型
SUPPORTED_EXTENSIONS = {
    # Markdown
    '.md', '.markdown',
    # 图片
    '.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.svg', '.ico',
    # 视频
    '.mp4', '.webm', '.avi', '.mkv', '.mov', '.wmv',
    # 音频
    '.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a',
    # 字幕
    '.srt', '.ass', '.vtt', '.sub',
    # 代码
    '.py', '.js', '.ts', '.jsx', '.tsx', '.vue', '.json', '.yaml', '.yml',
    '.xml', '.html', '.htm', '.css', '.scss', '.sass', '.less',
    '.sh', '.bat', '.cmd', '.ps1', '.bash', '.zsh',
    '.sql', '.java', '.go', '.rs', '.c', '.cpp', '.h', '.hpp',
    '.php', '.rb', '.swift', '.kt', '.scala', '.lua', '.r', '.m', '.toml', '.ini', '.conf', '.cfg',
    # 数据
    '.csv', '.tsv',
    # 文本
    '.txt', '.log',
    # 文档
    '.docx', '.doc',
    # 表格
    '.xlsx', '.xls'
}

# 文件类型映射
FILE_TYPES = {
    # Markdown
    '.md': 'markdown', '.markdown': 'markdown',
    # 图片
    '.jpg': 'image', '.jpeg': 'image', '.png': 'image', '.gif': 'image',
    '.webp': 'image', '.bmp': 'image', '.svg': 'image', '.ico': 'image',
    # 视频
    '.mp4': 'video', '.webm': 'video', '.avi': 'video', '.mkv': 'video',
    '.mov': 'video', '.wmv': 'video',
    # 音频
    '.mp3': 'audio', '.wav': 'audio', '.flac': 'audio', '.aac': 'audio',
    '.ogg': 'audio', '.m4a': 'audio',
    # 字幕
    '.srt': 'subtitle', '.ass': 'subtitle', '.vtt': 'subtitle', '.sub': 'subtitle',
    # 代码
    '.py': 'code', '.js': 'code', '.ts': 'code', '.jsx': 'code', '.tsx': 'code',
    '.vue': 'code', '.json': 'code', '.yaml': 'code', '.yml': 'code',
    '.xml': 'code', '.html': 'code', '.htm': 'code', '.css': 'code',
    '.scss': 'code', '.sass': 'code', '.less': 'code',
    '.sh': 'code', '.bat': 'code', '.cmd': 'code', '.ps1': 'code',
    '.bash': 'code', '.zsh': 'code',
    '.sql': 'code', '.java': 'code', '.go': 'code', '.rs': 'code',
    '.c': 'code', '.cpp': 'code', '.h': 'code', '.hpp': 'code',
    '.php': 'code', '.rb': 'code', '.swift': 'code', '.kt': 'code',
    '.scala': 'code', '.lua': 'code', '.r': 'code', '.m': 'code',
    '.toml': 'code', '.ini': 'code', '.conf': 'code', '.cfg': 'code',
    # 数据
    '.csv': 'csv', '.tsv': 'csv',
    # 文本
    '.txt': 'text', '.log': 'text',
    # 文档
    '.docx': 'document', '.doc': 'document',
    # 表格
    '.xlsx': 'spreadsheet', '.xls': 'spreadsheet'
}

# 代码文件语言映射（用于语法高亮）
LANGUAGE_MAP = {
    '.py': 'python',
    '.js': 'javascript',
    '.ts': 'typescript',
    '.jsx': 'javascript',
    '.tsx': 'typescript',
    '.vue': 'vue',
    '.json': 'json',
    '.yaml': 'yaml',
    '.yml': 'yaml',
    '.xml': 'xml',
    '.html': 'html',
    '.htm': 'html',
    '.css': 'css',
    '.scss': 'scss',
    '.sass': 'sass',
    '.less': 'less',
    '.sh': 'bash',
    '.bash': 'bash',
    '.zsh': 'bash',
    '.bat': 'batch',
    '.cmd': 'batch',
    '.ps1': 'powershell',
    '.sql': 'sql',
    '.java': 'java',
    '.go': 'go',
    '.rs': 'rust',
    '.c': 'c',
    '.cpp': 'cpp',
    '.h': 'c',
    '.hpp': 'cpp',
    '.php': 'php',
    '.rb': 'ruby',
    '.swift': 'swift',
    '.kt': 'kotlin',
    '.scala': 'scala',
    '.lua': 'lua',
    '.r': 'r',
    '.m': 'objectivec',
    '.toml': 'toml',
    '.ini': 'ini',
    '.conf': 'ini',
    '.cfg': 'ini'
}


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = unquote(self.path)

        if path == '/' or path == '/index.html':
            self._serve_file('index.html')
        elif path == '/api/select_folder':
            self._handle_select_folder()
        elif path.startswith('/api/files?path='):
            self._handle_list_files(path.split('path=')[1])
        elif path.startswith('/api/read?path='):
            self._handle_read_file(path.split('path=')[1])
        elif path.startswith('/api/binary?path='):
            self._handle_binary(path.split('path=')[1])
        elif path.startswith('/api/media?path='):
            self._handle_media(path.split('path=')[1])
        else:
            self._serve_file(path.lstrip('/'))

    def do_POST(self):
        path = unquote(self.path)
        if path == '/api/write':
            self._handle_write_file()
        else:
            self.send_error(404)

    def _serve_file(self, filename):
        filepath = os.path.join(SCRIPT_DIR, filename)
        if not os.path.isfile(filepath):
            self.send_error(404)
            return

        ext = os.path.splitext(filename)[1].lower()
        content_types = {
            '.html': 'text/html; charset=utf-8',
            '.css': 'text/css',
            '.js': 'application/javascript',
            '.json': 'application/json',
            '.png': 'image/png',
            '.jpg': 'image/jpeg',
            '.gif': 'image/gif',
            '.svg': 'image/svg+xml'
        }

        self.send_response(200)
        self.send_header('Content-Type', content_types.get(ext, 'application/octet-stream'))
        self.end_headers()
        with open(filepath, 'rb') as f:
            self.wfile.write(f.read())

    def _handle_list_files(self, path):
        path = unquote(path)
        try:
            items = []
            for name in os.listdir(path):
                full_path = os.path.join(path, name)
<<<<<<< HEAD
                # 三层过滤：隐藏名(.)开头 / 系统属性API / 黑名单
                if name.startswith('.'):
                    continue
                if is_system_dir(full_path):
                    continue
                if name in HIDDEN_NAMES:
                    continue
=======
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
                is_dir = os.path.isdir(full_path)
                ext = os.path.splitext(name)[1].lower() if not is_dir else ''
                
                items.append({
                    'name': name,
                    'path': full_path,
                    'is_dir': is_dir,
                    'is_md': ext in ['.md', '.markdown'],
                    'file_type': FILE_TYPES.get(ext),
                    'is_previewable': ext in SUPPORTED_EXTENSIONS,
<<<<<<< HEAD
                    'size': os.path.getsize(full_path) if not is_dir else 0,
                    'mtime': os.path.getmtime(full_path) if not is_dir else 0
=======
                    'size': os.path.getsize(full_path) if not is_dir else 0
>>>>>>> 0b0dd25fe7883006ad166273ffc705557fbd0232
                })
            
            items.sort(key=lambda x: (not x['is_dir'], x['name'].lower()))
            self._send_json({'items': items})
        except Exception as e:
            self._send_json({'error': str(e)})

    def _handle_read_file(self, path):
        path = unquote(path)
        try:
            ext = os.path.splitext(path)[1].lower()
            file_type = FILE_TYPES.get(ext, 'text')

            # 二进制文件（文档/表格）返回路径，让前端通过 /api/binary 获取
            if file_type in ('document', 'spreadsheet'):
                self._send_json({
                    'binary': True,
                    'file_type': file_type,
                    'editable': False,
                    'filename': os.path.basename(path),
                    'dir_path': os.path.dirname(path)
                })
                return

            with open(path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
            
            language = LANGUAGE_MAP.get(ext, 'plaintext')
            
            self._send_json({
                'content': content,
                'file_type': file_type,
                'language': language,
                'editable': file_type in ('markdown', 'subtitle', 'code', 'csv', 'text'),
                'filename': os.path.basename(path),
                'dir_path': os.path.dirname(path)
            })
        except Exception as e:
            self._send_json({'error': str(e)})

    def _handle_binary(self, path):
        """返回二进制文件原始字节"""
        path = unquote(path)
        try:
            ext = os.path.splitext(path)[1].lower()
            with open(path, 'rb') as f:
                content = f.read()
            content_types = {
                '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                '.doc': 'application/msword',
                '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                '.xls': 'application/vnd.ms-excel'
            }
            self.send_response(200)
            self.send_header('Content-Type', content_types.get(ext, 'application/octet-stream'))
            self.send_header('Content-Length', len(content))
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(content)
        except Exception as e:
            self._send_json({'error': str(e)})

    def _handle_write_file(self):
        """写入文件"""
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body)
            
            path = data.get('path', '')
            content = data.get('content', '')
            
            if not path:
                self._send_json({'error': '缺少文件路径'})
                return
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            self._send_json({'success': True})
        except Exception as e:
            self._send_json({'error': str(e)})

    def _handle_media(self, path):
        path = unquote(path)
        try:
            file_size = os.path.getsize(path)
            
            # 处理 Range 请求（视频拖动进度）
            range_header = self.headers.get('Range')
            if range_header:
                start = int(range_header.replace('bytes=', '').split('-')[0])
                end = min(start + 1024 * 1024, file_size - 1)  # 1MB chunks
            else:
                start = 0
                end = file_size - 1
            
            with open(path, 'rb') as f:
                f.seek(start)
                content = f.read(end - start + 1)
            
            ext = os.path.splitext(path)[1].lower()
            content_types = {
                '.mp4': 'video/mp4', '.webm': 'video/webm', '.avi': 'video/x-msvideo',
                '.mkv': 'video/x-matroska', '.mov': 'video/quicktime',
                '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.flac': 'audio/flac',
                '.aac': 'audio/aac', '.ogg': 'audio/ogg', '.m4a': 'audio/mp4',
                '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
                '.gif': 'image/gif', '.webp': 'image/webp', '.bmp': 'image/bmp',
                '.svg': 'image/svg+xml'
            }
            
            self.send_response(206 if range_header else 200)
            self.send_header('Content-Type', content_types.get(ext, 'application/octet-stream'))
            self.send_header('Content-Length', len(content))
            self.send_header('Content-Range', f'bytes {start}-{end}/{file_size}')
            self.send_header('Accept-Ranges', 'bytes')
            self.end_headers()
            self.wfile.write(content)
        except Exception as e:
            self.send_error(500)

    def _handle_select_folder(self):
        """获取常用文件夹列表"""
        folders = []
        for drive in ['C:\\', 'D:\\', 'E:\\']:
            if os.path.isdir(drive):
                folders.append({'path': drive, 'name': drive})
        self._send_json({'folders': folders})

    def _send_json(self, data):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

    def log_message(self, format, *args):
        pass


def main():
    if not os.path.exists('index.html'):
        print("错误：找不到 index.html")
        print(f"当前目录: {os.getcwd()}")
        input("按回车退出...")
        sys.exit(1)

    server = http.server.HTTPServer(('127.0.0.1', PORT), Handler)

    url = f'http://127.0.0.1:{PORT}'
    print(f"\n[OK] 文件阅读器已启动")
    print(f"[OK] 支持预览: MD / 图片 / 视频 / 音乐")
    print(f"[OK] 访问地址: {url}")
    print(f"[OK] 关闭此窗口将停止服务")
    print()

    # 只有直接运行时才打开浏览器（被工作台调用时不打开）
    # 检测命令行参数或环境变量
    no_browser = '--no-browser' in sys.argv or os.environ.get('NO_BROWSER') == '1'
    if not no_browser:
        webbrowser.open(url)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
        server.server_close()


if __name__ == '__main__':
    main()
