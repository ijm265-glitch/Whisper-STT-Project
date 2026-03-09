import keyboard
import pyaudio
import io
import time
import threading
import wave
import requests
import pyautogui
import pyperclip

HOTKEY = 'right shift' # 녹음 시작/중단을 위한 버튼 설정
ESCAPE = 'esc' # 프로그램을 종료하기 위한 버튼 설정

is_active = False
RATE = 16000
FORMAT = pyaudio.paInt16
CHUNK = 1024
frames = []
SERVER_URL = 'http://localhost:8000/transcribe'

p = pyaudio.PyAudio()
stream = p.open(rate=RATE, # sampling rate
                channels=1, # mono(1), stereo(2)
                format=FORMAT, # 샘플당 비트수 paInt16 (-32768~32767)
                input =True, # 마이크 input
                output=False, # 스피커 output
                frames_per_buffer=CHUNK # 하드웨어 버퍼에 frame이 CHUNK만큼 모이면 신호
                )
def send_frames(frames):
    if not frames:
        return
    
    print("전송을 시작합니다.")
    audio_binary = b''.join(frames) # 메모리 상 일렬로 이어 붙여 거대한 bytes객체 생성
    mem_file = io.BytesIO() # 가상파일 생성
    with wave.open(mem_file, 'wb') as wf: # 바이너리 쓰기 모드
        wf.setnchannels(1)
        wf.setsampwidth(p.get_sample_size(FORMAT)) # 샘플 하나의 바이트 수 설정
        wf.setframerate(RATE) # sampling rate
        wf.writeframes(audio_binary) # 실제 음성 데이터를 파일에 기록, 앞서 설정한 값을 헤더로 생성

    mem_file.seek(0) # 파일 포인터를 맨 앞으로 이동

    try:
        # Multipart 방식 - {필드 이름 : (파일 이름, 실제 데이터, content-type)}
        # 필드 이름 - 서버에서의 변수명과 일치 def transcribe_audio(file: UploadFile = File(...))
        # 파일 이름 - 서버가 데이터를 저장할 때 사용할 파일 명
        # 실제 데이터 - BytesIO에 담긴 실제 0과 1의 바이너리 데이터
        # content-type - 데이터의 형식이 WAV 오디오임을 서버에 명시
        files = {'file' : ('audio.wav', mem_file, 'audio/wav')} 
        response = requests.post(SERVER_URL, files=files)

        if response.status_code == 200:
            result = response.json()
            pyperclip.copy(result['text'])
            time.sleep(0.1)
            pyautogui.hotkey('ctrl', 'v')
        
        else: 
            print(f"Error code : {response.status_code}")

    except Exception as e:
        print(f"전송 실패 : {e}")

def toggle_recording():
    global is_active, frames
    is_active = not is_active

    if is_active:
        frames = []
        print("녹음을 시작합니다.")
    else:
        print("녹음을 중단합니다.")
        current_frames = frames.copy()
        threading.Thread(target=send_frames, 
                         args=(current_frames, ), 
                         daemon=True).start()


print(f"녹음하려면 {HOTKEY}를 누르세요, 종료하려면 {ESCAPE}를 누르세요")
keyboard.add_hotkey(HOTKEY, toggle_recording)

try:
    while not keyboard.is_pressed(ESCAPE):
        if is_active:
            data = stream.read(CHUNK, exception_on_overflow=False)
            frames.append(data)
        else:
            time.sleep(0.01)

finally: # 자원 정리
    stream.stop_stream()
    stream.close()
    p.terminate()
    keyboard.unhook_all()
        

