from google.cloud import texttospeech
import os
import fitz

def text_to_speech(text, output_filename):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials.json"
    
    client = texttospeech.TextToSpeechClient.from_service_account_file("credentials.json")
    
    synthesis_input = texttospeech.SynthesisInput(text=text)
    
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL
    )
    
    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )
    
    response = client.synthesize_speech(
        input=synthesis_input,
        voice=voice,
        audio_config=audio_config
    )
    
    with open(output_filename, "wb") as out:
        out.write(response.audio_content)
        print(f"Audio content written to file: {output_filename}")

if __name__ == "__main__":
    user = input("Welcome to PDF file converter! write the file name, for example: 'example.pdf'\n")
    text_parts = []
    pdf = fitz.open(user)
    for page_num in range(len(pdf)):
        page = pdf[page_num]
        pdf_text = page.get_text()
        text_parts.append(f" {pdf_text}")
    full_text = " ".join(text_parts)
    output_file = f"converted_{user.split(".")[0]}.mp3"
    text_to_speech(full_text, output_file)