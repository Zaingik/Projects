import os # To delete file
import pygame # Play the mp3
import time
from gtts import gTTS
from openai import OpenAI
import speech_recognition as sr
import webbrowser
import pyttsx3 
import music_Library
import requests # Allows your program to easily send requests to web servers and retrieve data (e.g., from APIs)
newsapikey = "a33235772b07489da0331d4a7a5fd03e"
Chatgpt_apikey = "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"
# pip install pocketsphinx # it is a speech recognition engine used by the speech_recognition library
# pip install py audio , setuptools PyAudio is needed for audio capture from the microphone.
# Setuptools helps install and manage dependencies like PyAudio.
# pip install speech_recognition which is essential for building speech-to-text applications
def speak_old(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

# Initialize Pygame mixer
    pygame.mixer.init()

# Load the MP3 file
    pygame.mixer.music.load("temp.mp3")  # Replace with the path to your MP3 file

# Play the music
    pygame.mixer.music.play()
# Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    

    os.remove("temp.mp3")
def aiprocess(command):
    client = OpenAI(api_key=f"{Chatgpt_apikey}")
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a virtual named Jarvis assistant skilled in explaining tasks like Alexa.Give short reponses"},
            {
                "role": "user",
                "content": command
            }
        ]
    )
    return completion.choices[0].message.content  # Ensure you access the content correctly

            
def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://web.whatsapp.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1] # Convert into list ["play" , "skyfall"] then pick skyfall
        # Split it into list of ["play" , "skyfall"]
        # Run skyfall
        link = music_Library.music[song]
        webbrowser.open(link)
    elif "show me the news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapikey}")
        # Request fetch the data from link
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json() # Convert it to python dict 

            # Extract the headlines from the articles
            articles = data.get("articles", [])
    
            for article in articles:
                speak(article['title'])
    else:
        output = aiprocess(c)
        speak(output)
    
if __name__=="__main__":
    speak("Initializing Jarvis How can I help you....")
        # Obtain audio from the microphone
        # Listen for the wake word Jarvis
    while True:
        r = sr.Recognizer() # Function to make jarvis speaak the words we want
        # recognize speech using google
        print("Recognizing")
        try:
           with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source , timeout = 2 , phrase_time_limit = 2) #timeout=2 : Waits up to 2 seconds for the user to start speaking.
# phrase_time_limit=2 : Records up to 2 seconds of speech before stopping
           word = r.recognize_google(audio) 
           if(word.lower() == "jarvis"): # Same result with upper
               speak("Speak any command so I can process it further")
               # Listen for command
               with sr.Microphone() as source:
                    print("Jarvis Activated...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processcommand(command)

        except Exception as e:
            print("Error {0}".format(e))











