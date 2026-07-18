"""🍅 桌面番茄钟 — pywebview 启动器"""

import webview
import os
import sys

HTML_PATH = os.path.join(os.path.dirname(__file__), 'pomodoro.html')

if __name__ == '__main__':
    webview.create_window(
        title='🍅 番茄钟',
        url=HTML_PATH,
        width=500,
        height=720,
        resizable=False,
        on_top=True,
        background_color='#0f172a',
    )
    webview.start()
