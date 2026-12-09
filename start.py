# -*- coding: utf-8 -*-
"""起本地服务器（自动挑空闲端口）并打开浏览器，供查看骨骼/血管等解剖层。"""
import http.server, socketserver, functools, socket, threading, webbrowser, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def free_port(start=8890, end=8930):
    for p in range(start, end):
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p))
                return p
            except OSError:
                continue
    return 0


class Q(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    port = free_port()
    if not port:
        print('没有空闲端口'); input(); return
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    url = f'http://127.0.0.1:{port}/'
    print('\n  腧穴 3D 已启动')
    print('  电脑打开：', url)
    # 局域网地址（手机用）
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        print('  手机同一 WiFi：', f'http://{ip}:{port}/')
    except Exception:
        pass
    print('\n  关掉这个窗口就停。\n')
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    with Q(('0.0.0.0', port), handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()