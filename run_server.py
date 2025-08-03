#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
홈페이지 로컬 서버 실행 스크립트
HTML, CSS, JavaScript 파일을 포함한 정적 웹사이트를 로컬에서 실행합니다.
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

def check_files():
    """필요한 파일들이 존재하는지 확인"""
    required_files = ['index.html', 'styles.css', 'script.js']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ 다음 파일들이 없습니다: {', '.join(missing_files)}")
        return False
    
    print("✅ 모든 필요한 파일이 존재합니다.")
    return True

def start_server(port=8000):
    """로컬 웹서버 시작"""
    # 현재 디렉토리를 웹서버의 루트로 설정
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # HTTP 서버 설정
    handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"🚀 서버가 시작되었습니다!")
            print(f"📱 로컬 주소: http://localhost:{port}")
            print(f"🌐 네트워크 주소: http://0.0.0.0:{port}")
            print("\n" + "="*50)
            print("💡 사용 방법:")
            print("1. 브라우저에서 위 주소로 접속하세요")
            print("2. Ctrl+C를 눌러 서버를 종료할 수 있습니다")
            print("="*50 + "\n")
            
            # 자동으로 브라우저 열기
            try:
                webbrowser.open(f'http://localhost:{port}')
                print("🌐 브라우저가 자동으로 열렸습니다!")
            except:
                print("⚠️ 브라우저 자동 실행에 실패했습니다. 수동으로 접속해주세요.")
            
            # 서버 실행
            httpd.serve_forever()
            
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ 포트 {port}가 이미 사용 중입니다.")
            print(f"💡 다른 포트를 사용하거나 기존 서버를 종료해주세요.")
            return False
        else:
            print(f"❌ 서버 시작 중 오류가 발생했습니다: {e}")
            return False
    except KeyboardInterrupt:
        print("\n👋 서버가 종료되었습니다.")
        return True

def main():
    """메인 함수"""
    print("🏠 홈페이지 로컬 서버 실행기")
    print("="*30)
    
    # 파일 존재 확인
    if not check_files():
        print("\n❌ 필요한 파일이 없어 서버를 시작할 수 없습니다.")
        print("💡 index.html, styles.css, script.js 파일이 현재 디렉토리에 있는지 확인해주세요.")
        return
    
    # 포트 설정 (기본값: 8000)
    port = 8000
    
    # 명령행 인수에서 포트 확인
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
            if port < 1024 or port > 65535:
                print("⚠️ 포트 번호는 1024-65535 사이여야 합니다. 기본값 8000을 사용합니다.")
                port = 8000
        except ValueError:
            print("⚠️ 잘못된 포트 번호입니다. 기본값 8000을 사용합니다.")
            port = 8000
    
    print(f"🔧 포트: {port}")
    print()
    
    # 서버 시작
    start_server(port)

if __name__ == "__main__":
    main() 