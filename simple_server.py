#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
간단한 홈페이지 서버 실행기
"""

import http.server
import socketserver
import webbrowser
import os

# 포트 설정
PORT = 8000

# 현재 디렉토리를 웹서버 루트로 설정
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# HTTP 서버 생성
Handler = http.server.SimpleHTTPRequestHandler

try:
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"🚀 서버가 시작되었습니다!")
        print(f"🌐 주소: http://localhost:{PORT}")
        print("💡 Ctrl+C를 눌러 서버를 종료하세요")
        print()
        
        # 브라우저 자동 열기
        webbrowser.open(f'http://localhost:{PORT}')
        
        # 서버 실행
        httpd.serve_forever()
        
except KeyboardInterrupt:
    print("\n👋 서버가 종료되었습니다.")
except OSError as e:
    if "Address already in use" in str(e):
        print(f"❌ 포트 {PORT}가 이미 사용 중입니다.")
        print("💡 다른 포트를 사용하거나 기존 서버를 종료해주세요.")
    else:
        print(f"❌ 오류: {e}") 