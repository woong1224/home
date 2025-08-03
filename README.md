# 🚀 혁신적인 솔루션 홈페이지

현대적이고 아름다운 기업 홈페이지입니다. 반응형 디자인과 인터랙티브 기능을 갖춘 완전한 웹사이트입니다.

## ✨ 주요 기능

### 🎨 디자인
- **현대적인 UI/UX**: 깔끔하고 전문적인 디자인
- **반응형 레이아웃**: 모든 디바이스에서 완벽하게 작동
- **애니메이션 효과**: 부드러운 스크롤 애니메이션과 호버 효과
- **그라데이션 배경**: 아름다운 색상 조합

### 🛠️ 기술 스택
- **HTML5**: 시맨틱 마크업
- **CSS3**: Flexbox, Grid, 애니메이션
- **JavaScript (ES6+)**: 인터랙티브 기능
- **Font Awesome**: 아이콘
- **Google Fonts**: Noto Sans KR 폰트

### 📱 반응형 디자인
- 데스크톱 (1200px+)
- 태블릿 (768px - 1199px)
- 모바일 (320px - 767px)

## 📋 섹션 구성

1. **헤더 (Header)**
   - 로고
   - 네비게이션 메뉴
   - 모바일 햄버거 메뉴

2. **히어로 섹션 (Hero Section)**
   - 브랜드 메시지
   - CTA 버튼
   - 플로팅 카드 애니메이션

3. **회사 소개 (About Section)**
   - 미션/비전/연혁
   - 통계 카운터 애니메이션

4. **서비스 (Services Section)**
   - 6개 주요 서비스 카드
   - 호버 효과

5. **포트폴리오 (Portfolio Section)**
   - 필터링 기능
   - 호버 오버레이

6. **팀 (Team Section)**
   - 팀원 소개
   - 소셜 링크

7. **고객 후기 (Testimonials Section)**
   - 자동 슬라이더
   - 도트 네비게이션

8. **CTA 섹션**
   - 행동 유도 버튼

9. **연락처 폼 (Contact Form)**
   - 문의 폼
   - 연락처 정보

10. **푸터 (Footer)**
    - 회사 정보
    - 소셜 링크
    - 링크 모음

## 🚀 시작하기

### 1. 파일 다운로드
```bash
git clone [repository-url]
cd homepage1
```

### 2. 실행 방법

#### 방법 1: 파이썬 스크립트 사용 (권장)
```bash
# 고급 버전 (파일 검증 포함)
python run_server.py

# 간단한 버전
python simple_server.py

# 다른 포트 사용
python run_server.py 8080
```

#### 방법 2: 파이썬 내장 서버
```bash
python -m http.server 8000
```

#### 방법 3: 브라우저에서 직접 열기
```bash
# 간단한 방법
open index.html
```
⚠️ 일부 기능이 제한될 수 있습니다

#### 방법 4: VS Code Live Server
1. VS Code에서 Live Server 확장 설치
2. `index.html` 파일 우클릭
3. "Open with Live Server" 선택

#### 방법 5: Node.js 사용
```bash
# http-server 패키지 설치
npm install -g http-server

# 서버 실행
http-server -p 8000
```

### 3. 브라우저에서 확인
```
http://localhost:8000
```

## 🎯 주요 기능 설명

### 📊 통계 카운터
- 스크롤 시 자동으로 숫자가 증가하는 애니메이션
- Intersection Observer API 사용

### 🎭 포트폴리오 필터링
- 카테고리별 프로젝트 필터링
- 부드러운 전환 애니메이션

### 📱 모바일 네비게이션
- 햄버거 메뉴
- 터치 친화적 인터페이스

### 🎪 테스티모니얼 슬라이더
- 자동 슬라이드 (5초 간격)
- 도트 네비게이션
- 수동 제어 가능

### 📝 문의 폼
- 실시간 유효성 검사
- 사용자 친화적 피드백

### ⬆️ 스크롤 투 탑
- 스크롤 시 자동 표시
- 부드러운 스크롤 애니메이션

## 🎨 커스터마이징

### 색상 변경
```css
/* 메인 색상 */
:root {
    --primary-color: #4F46E5;
    --secondary-color: #7C3AED;
    --accent-color: #FFD700;
}
```

### 폰트 변경
```html
<!-- Google Fonts에서 다른 폰트 선택 -->
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&display=swap" rel="stylesheet">
```

### 콘텐츠 수정
- `index.html`에서 텍스트 내용 변경
- 이미지 URL을 실제 이미지로 교체
- 연락처 정보 업데이트

## 📱 브라우저 지원

- ✅ Chrome (최신)
- ✅ Firefox (최신)
- ✅ Safari (최신)
- ✅ Edge (최신)
- ✅ 모바일 브라우저

## 🔧 성능 최적화

- 이미지 최적화 (WebP 형식 권장)
- CSS/JS 압축
- CDN 사용 (Font Awesome, Google Fonts)
- 지연 로딩 적용

## 🚀 배포

### 정적 호스팅
- GitHub Pages
- Netlify
- Vercel
- Firebase Hosting

### 예시 (Netlify)
1. GitHub에 코드 푸시
2. Netlify에서 GitHub 저장소 연결
3. 자동 배포 완료

## 📞 지원

문제가 있거나 개선 사항이 있으시면 이슈를 등록해주세요.

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

---

**만든이**: AI Assistant  
**버전**: 1.0.0  
**최종 업데이트**: 2024년 12월 