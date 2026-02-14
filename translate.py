import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text,language="en"):
    engine=pyttsx3.init()
    engine.setProperty("rate",150)
    voices=engine.getProperty("voices")
    if language=="en":
        engine.setProperty("voice","english")
    else:
        engine.setProperty("voice","spanish")
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak now")
        audio=recognizer.listen(source)
    try:
        print("recognized speech is .......")
        text=recognizer.recognize_google(audio,language="en-US")
        print(f"you said: {text}")
    except sr.UnknownValueError:
        print("could not understand the audio")
    except sr.RequestError as e:
        print("api error:",e)

    return ""

def translate_text(text,target_language="es"):
    translator=Translator()
    translation=translator.translate(text,dest=target_language)
    print(f"trnaslated text : {translation}")
    return translation.text

def display_language_options():
    print("available translate languages")
    print("1. French (fr)")
    print("2. German (de)")
    print("3. russian (ru)")
    print("4. chinese (zh)")

    choice=input("please select the target language from 1-4")
    language_dict={"1":"fr","2":"de","3":"ru","4":"zh"}
    return language_dict.get(choice,"es")

def main():
    target_language=display_language_options()
    original_text=speech_to_text()
    if original_text:
        translated_text=translate_text(original_text,target_language)
        speak(translated_text,language=target_language)
        print("translation done")
    else:
        print("please repeat")

if __name__=="__main__":
    main()