# Airport Local Time

## GitHub Pages 설치
1. 새 GitHub 저장소 `airport-local-time`을 만들고 기본 브랜치를 `main`으로 합니다.
2. ZIP 내부 파일 전부를 저장소 루트에 올립니다. `.github/workflows/pages.yml` (숨김 폴더 포함), `scripts/build.py`도 반드시 올립니다. GitHub 웹에서 숨김 폴더 업로드가 누락되면 해당 경로에 파일을 직접 생성하거나 Git으로 push합니다.
3. Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 설정합니다.
4. Actions → Build and deploy Airport Local Time → Run workflow를 실행합니다.
5. 배포 완료 후 Pages 주소를 iPhone Safari에서 열고, 공유 → 홈 화면에 추가합니다. ‘오프라인 앱 준비 완료’ 표시 후 홈 화면 앱을 한 번 열고, 비행기 모드에서 종료·재실행하여 확인합니다.

워크플로는 airportsdata CSV를 받아 시간대가 유효한 공항을 내장하고, HTML과 서비스 워커를 배포합니다. 데이터 업데이트는 같은 워크플로를 다시 실행하면 됩니다. 앱은 설치 후 인터넷 없이 실행됩니다. iOS 저장소 제거 정책에 따라 오프라인 캐시가 삭제될 수 있으니 출발 전에 비행기 모드에서 확인하세요.

기본 HTML에는 수기 주요 공항 505개가 포함됩니다. 전체 DB 다운로드는 원격 서버에 의존합니다. 기존 Flight Lookup 백업 JSON 또는 airportsdata CSV를 가져올 수 있습니다. 시간은 기기의 시간과 시간대 규칙에 의존하며, 운항용 공식 시각 자료가 아닙니다.

Data: https://github.com/mborsetti/airportsdata (MIT). Build includes upstream license.
