# 나의 첫 웹 서비스 (Streamlit)

간단한 Streamlit 데모 앱입니다. 이름, 선호 앱, 사용 시간을 입력하고 버튼을 누르면 결과를 카드 스타일로 보여줍니다.

## 실행 방법

```bash
# (선택) 가상환경 생성 및 활성화 (Windows PowerShell)
python -m venv venv
./venv/Scripts/Activate.ps1

# 의존성 설치
pip install -r requirements.txt

# 앱 실행
streamlit run app.py
```

## 배포/공유
- 이 저장소는 `venv/` 를 포함하지 않습니다. GitHub에 그대로 올린 뒤, 클론 받은 환경에서 `pip install -r requirements.txt` 후 `streamlit run app.py` 를 실행하세요.
- 릴리스 ZIP은 `release/` 폴더에 생성됩니다.

## 파일 구조
- `app.py`: Streamlit 앱 본문
- `requirements.txt`: 의존성 목록
- `.gitignore`: 불필요한 파일 제외
- `README.md`: 사용 방법 안내
- `LICENSE`: 라이선스 (MIT)

## 라이선스
MIT License. 자세한 내용은 `LICENSE` 파일을 참조하세요.

