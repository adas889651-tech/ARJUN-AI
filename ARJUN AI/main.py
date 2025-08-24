import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
import os
import time

def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something!")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print(data)
            return data
        except sr.UnknownValueError:
            print("Could not understand audio")
def speechtxt(X):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate - 100)
    engine.say(X)
    engine.runAndWait()
if __name__ == "__main__":

 if "hey arjun" in  sptext().lower():
    while True:
        data1 = sptext().lower()
        if "your name" in data1:
            name = "My name is Arjun"
            speechtxt(name)
        elif "how old are you" in data1:
            age = "i am new born baby"
            speechtxt(age)
        elif "greeting to all" in data1:
            greeting = "hello"
            speechtxt(greeting)
        elif 'time' in data1:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speechtxt(time)
        elif 'youtube' in data1:
            webbrowser.open("https://www.youtube.com/")
        elif 'wikipedia' in data1:
            webbrowser.open("https://en.wikipedia.org/wiki/Main_Page")
        elif 'whatsapp' in data1:
            webbrowser.open("https://web.whatsapp.com/")
        elif 'google' in data1:
            webbrowser.open("https://www.google.com/")
        elif 'bing' in data1:
            webbrowser.open("https://www.bing.com/")
        elif 'spotify' in data1:
            webbrowser.open("https://open.spotify.com/")
        elif 'salar' in data1:
            webbrowser.open("https://www.youtube.com/results?search_query=salaar+kateramma+fight+scene+telugu")
        elif "joke" in data1:
            joke_1 = pyjokes.get_joke(language="en",category="neutral")
            print(joke_1)
            speechtxt(joke_1)


        elif "exit" in data1:
            speechtxt("thank you")

        time.sleep(5)

else:
   print("thanks")

