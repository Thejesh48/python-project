1️⃣ Basic Text → Speech Converter
from gtts import gTTS
import os

text = input("Enter text to convert into speech: ")

speech = gTTS(text=text, lang='en', slow=False)
speech.save("speech.mp3")

print("Audio saved as speech.mp3")
os.system("start speech.mp3")  # Windows auto play


--------------------------------------------------------

2️⃣ Text File → Audio Converter
from gtts import gTTS
import os

file = open("input.txt", "r", encoding="utf-8")
text = file.read()
file.close()

speech = gTTS(text=text, lang='en')
speech.save("file_audio.mp3")

print("Converted Successfully! -> file_audio.mp3")
os.system("start file_audio.mp3")

--------------------------------------------------------

3️⃣ Multi-Voice Language Converter

Convert English text into another language voice (Hindi, Kannada, Tamil etc.)

from gtts import gTTS
import os

text = input("Enter text: ")

print("\nLanguages: en-English | hi-Hindi | kn-Kannada | ta-Tamil")
lang = input("Choose language code: ")

speech = gTTS(text=text, lang=lang)
speech.save("voice.mp3")

print("Voice Saved as voice.mp3")
os.system("start voice.mp3")

--------------------------------------------------------------



4️⃣ PDF to Audio Book

(Requires PyPDF2)

pip install PyPDF2 gTTS

from gtts import gTTS
import PyPDF2
import os

file = input("Enter PDF file name (example: book.pdf): ")

reader = PyPDF2.PdfReader(file)
text = ""

for page in reader.pages:
    text += page.extract_text()

speech = gTTS(text=text, lang='en')
speech.save("audiobook.mp3")

print("Audiobook created! -> audiobook.mp3")
os.system("start audiobook.mp3")