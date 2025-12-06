from gtts import gTTS
# python -m pip install gTTS


# text = "ನಮಸ್ಕಾರ, Python ನಲ್ಲಿ gTTS ಬಳಸಿಸಿ text ಅನ್ನು voice ಗೆ convert ಮಾಡಬಹುದು."
# speech = gTTS(text=text, lang='kn')
# speech.save("kannada_speech.mp3")


text = "Hello! This is an example of gTTS text-to-speech in Python."
speech = gTTS(text=text, lang='en')
speech.save("output.mp3")

print("Audio generated successfully!")
