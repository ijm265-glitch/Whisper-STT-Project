from fastapi import FastAPI, UploadFile, File
import whisper
import uvicorn
import os

app = FastAPI()

model = whisper.load_model("tiny")
print("모델 로딩 완료!")

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)): #(변수이름 : 타입힌트 = 기본값 및 검증설정)
    temp_file = f"temp_{file.filename}" # file의 메타데이터인 이름을 읽어 임시파일 이름 생성
    with open(temp_file, "wb") as buffer: # 임시파일 이름의 빈 공간 확보
        buffer.write(await file.read()) # FastAPI의 file객체는 오디오 바이너리, 이를 읽어서 빈공간에 쓰기
        
    result = model.transcribe(temp_file, language="en")
    os.remove(temp_file) # 임시파일 삭제
    return {"text": result["text"].strip()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    