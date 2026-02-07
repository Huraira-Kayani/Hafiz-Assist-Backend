import whisper

model = whisper.load_model("base")  # Or your fine-tuned model path

def transcribe_audio(audio_path: str) -> str:
    result = model.transcribe(audio_path, language="ar")
    return result["text"]
