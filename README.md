# Whisper-Auto-Writer
OpenAI Whisper를 이용한 실시간 음성 인식 및 자동 텍스트 입력 도구입니다.

## 1. 주요 기능
* **Right Shift**: 녹음 시작 및 중단 (Toggle)
* **Esc**: 프로그램 종료
* **자동 입력**: 인식된 텍스트를 현재 커서 위치에 자동 붙여넣기 (클립보드에도 동시 복사됨)
* **최적화**: 메모리(BytesIO) 내 오디오 처리 및 비동기 전송

## 2. 기술 스택
* **언어**: Python 3.9+
* **라이브러리**: PyAudio, keyboard, requests, pyautogui, pyperclip
* **서버**: FastAPI, Whisper, Uvicorn

## 3. 설치 및 실행

### 필수 라이브러리 설치
```bash
pip install -r requirements.txt
```

### 서버 실행 (Whisper model의 GPU 가속을 받을 수 있는 환경)
```bash
python wsl_server.py
```

### 클라이언트 실행 (Windows 환경)
```bash
python windows_client.py
```

## 4. 사용 방법 
1. 서버와 클라이언트 코드를 각각 실행합니다.
2. 텍스트를 입력할 창을 클릭하여 커서를 활성화합니다. 
3. `Right Shift`를 눌러 녹음을 시작합니다.
4. 음성 입력 후 다시 `Right Shift`를 누르면 녹음이 종료되고 자동으로 텍스트가 입력됩니다. (이때 클립보드에도 함께 복사됩니다.)