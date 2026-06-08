import os
import speech_recognition as sr
import webbrowswer
import pyttsx3
import musicLibrary
import requests
import pygame
from OpenAI import OpenAI
from gtts import gTTS




recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = ""
def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text=text, lang='en')
    tts.save("output.mp3")
    pygame.mixer.init()
    pygame.mixer.music.load("output.mp3")
    pygame.mixer.music.play()

def aiProcess(command):
    client = OpenAI(
    api_key=os.environ.get("CUSTOM_ENV_NAME"), 
    )

    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": command}
    ]
    )

    return completion.choices[0].message.content

    def processCommand(c):
        if "open google" in c.lower():
            webbrowser.open("https://www.google.com")
        
        elif "open facebook" in c.lower():
            webbrowser.open("https://www.facebook.com")
        
        elif "open linkedin" in c.lower():
            webbrowser.open("https://www.linkedin.com")
        
        elif "open youtube" in c.lower():
            webbrowser.open("https://www.youtube.com")
        elif c.lower().startswiith("play"):
            song = c.lower().split(" ")[1]
            link = musicLibrary.music[song]
            webbrowser.open(link)

        elif "news" in c.lower():
            r = requests.get("https://newsapi.org/v/top-headlines?country=in&apiKey=API_KEY")
            if r.status_code == 200:
            data = r.json()

            articles = data.get('articles', [])
            for article in articles:
                print(article['title'])
        
        else:
            output = aiProcess(c)
            speak(output)





if __name__ == "__main__":
    speak("Intializing jarvis...")

    while True:
        r = sr.Recognizer()
        
        
        print("recognizing...")

        
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("ya")

            with sr.Microphone() as source:
                print("Jarvis active....")
                audio = r.listen(source)
                command = r.recognize_google(audio)

                processCommand(command)


            print("sphinx thinks you said" + r.recognize_sphinx{audio})
        except sr.UnknownValueError:
            print("sphinx could not understand audio")
        except Exception as e:
            print("Error: {0}".format(e))



