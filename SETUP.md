# Sol's Diary 클라우드 연동 설정 (한 번만)

## 현재 상태 (2026-09-10 확인)
| 항목 | 상태 |
|---|---|
| Firebase 프로젝트 `sol-s-183c3` + 웹 앱 등록, config를 HTML에 입력 | 완료 |
| Firestore 데이터베이스 생성 | 완료 (비로그인 접근 시 권한 거부 응답 확인) |
| Firestore 규칙이 firestore.rules와 동일한지 | 미확인 (콘솔에서 눈으로 확인 필요) |
| Authentication → 이메일/비밀번호 사용 설정 | 미확인 (콘솔에서 확인 필요) |
| Authentication → 승인된 도메인에 `sketch2121.github.io` 추가 | **미완료** (localhost, firebaseapp.com, web.app만 등록됨) |
| GitHub Pages 배포 https://sketch2121.github.io/diary/ | 완료 (배포본 = 로컬 빌드 동일, sw soldiary-v3) |

## 1. Firebase 프로젝트 만들기 (개인 구글 계정)
1. https://console.firebase.google.com → "프로젝트 추가" → 이름 `sol-diary` → Google 애널리틱스는 꺼도 됨 → 만들기
2. 왼쪽 **빌드 → Authentication** → 시작하기 → 로그인 방법에서 **이메일/비밀번호** 사용 설정 → 저장
3. 왼쪽 **빌드 → Firestore Database** → 데이터베이스 만들기 → 위치 `asia-northeast3 (Seoul)` → **프로덕션 모드**로 시작
4. Firestore **규칙** 탭 → 아래 내용으로 바꾸고 게시 (firestore.rules 파일과 동일)

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{uid}/{document=**} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
  }
}
```

5. 프로젝트 개요 옆 ⚙ → **프로젝트 설정** → 아래 "내 앱" → `</>` (웹) → 닉네임 `sol-diary` → 앱 등록
6. 표시되는 `firebaseConfig` 블록(apiKey, authDomain, projectId, appId 등)을 복사해서 Claude에게 전달

## 2. Claude가 하는 일
- sol-diary.html 상단 FIREBASE_CONFIG에 값 입력 → build_pwa.py 실행 → sw.js 버전 올림
- 앱 아이콘은 `icon.svg`(파스텔 스마일 얼굴, 2026-09-10 교체)가 원본. build_pwa.py가 Edge headless로 렌더해 icon-512/192.png를 만든다. 디자인을 바꾸려면 icon.svg만 수정 후 다시 빌드.
- 빌드 실행: `& "C:\Users\solim\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" build_pwa.py` (PATH에 python 없음)
- 아이콘·sw.js를 바꾼 뒤에는 GitHub 저장소 `diary`에 icon-192.png, icon-512.png, sw.js를 다시 올려야 반영된다. iPhone 홈 화면 아이콘은 앱을 지우고 다시 "홈 화면에 추가"해야 새 아이콘으로 바뀐다.
- **2026-09-11 v2: 하루에 여러 기록.** 기록마다 고유 id를 갖는다. 예전 기록은 id = 날짜(`2026-09-10`) 그대로, 새 기록은 `2026-09-11_<시각36진수+난수>`. 앱을 처음 열 때 IndexedDB가 v1(`entries`, 키=date) → v2(`recs`, 키=id, date 인덱스)로 자동 변환되며 기록은 그대로 옮겨진다. 클라우드 문서(`users/{uid}/entries/{id}`)도 예전 날짜 id 문서를 그대로 읽고, 새 문서에는 `date` 필드를 넣는다. 백업 파일은 v2(id 포함)로 내보내고 v1 파일도 가져올 수 있다. 서비스워커 캐시 soldiary-v5. 업로드할 파일: index.html, sw.js (아이콘은 이미 올렸다면 생략).
- 한 기기만 새 버전이고 다른 기기가 예전 버전이면, 예전 버전은 새 형식 id 기록의 날짜를 읽지 못해 목록에 이상하게 보일 수 있다. 두 기기 모두 앱을 두 번 열어 새 버전으로 갱신하면 된다.

## 3. GitHub Pages 배포 (sketch2121 계정, Sol's Meal과 동일 방식)
1. GitHub에서 새 공개 저장소 `diary` 생성
2. 이 폴더의 파일 업로드: index.html, manifest.json, sw.js, icon-192.png, icon-512.png
3. Settings → Pages → Branch `main` / root → 저장 → 몇 분 후 https://sketch2121.github.io/diary/
4. Firebase 콘솔 → Authentication → 설정 → **승인된 도메인**에 `sketch2121.github.io` 추가 (이메일 로그인은 없어도 되지만 안전하게)

## 4. 기기별 첫 사용
- PC: 위 주소 열기 → 일기 비밀번호 설정 → ⚙ 설정 → 클라우드 로그인 → 계정 만들기(이메일 + 로그인 비밀번호 6자 이상)
- 폰: Safari로 같은 주소 → 공유 → 홈 화면에 추가 → 앱 열기 → "☁ 다른 기기에서 쓰던 일기장 불러오기" → 로그인 → 일기 비밀번호 입력
