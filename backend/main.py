import os
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import openai
import shutil

# Load API Key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

# Folder for uploads
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

class AnalysisRequest(BaseModel):
    transcript: str

@app.post("/upload-audio/")
async def upload_audio(file: UploadFile = File(...)):
    try:
        file_location = os.path.join(UPLOAD_FOLDER, file.filename)
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Step 1: Transcribe Audio → Text
        transcript = openai.audio.transcriptions.create(
            model="gpt-4o-transcribe",
            file=open(file_location, "rb")
        )

        transcript_text = transcript.text

        # Step 2: AI Analysis of Call
        prompt = f"""
        You are a sales call analyst. Here’s the transcript:

        {transcript_text}

        Provide:
        1. Key points discussed.
        2. Customer sentiment (positive/neutral/negative).
        3. Follow-up actions.
        """

        analysis = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        ai_brief = analysis.choices[0].message.content

        return JSONResponse(content={
            "transcript": transcript_text,
            "analysis": ai_brief
        })

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
