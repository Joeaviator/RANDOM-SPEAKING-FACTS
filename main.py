import requests
import pyttsx3
url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
def speak (text, rate=180, voice_index=1):
    engine=pyttsx3.init()
    engine.setProperty('rate', rate)
    voices=engine.getProperty("voices")
    if 0<=voice_index<len(voices):
        engine.setProperty('voice', voices[voice_index].id)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
def get_random_fact():
    try:
        response=requests.get(url)
        if response.status_code==200:
            fact_data=response.json()
            fact=fact_data["text"]
            print(f"Did you know {fact} ")
            speak(f"Did you know {fact} ", rate=180,voice_index=0)
        else:
            print("Failed to fetch fact")
            speak("Failed to fetch fact", rate="150", voice_index=1)
    except Exception as e:
        print(f"Error:{e}")
        speak("An error has occured", rate="170", voice_index=1)

#Main Loop
while True:
    user_input = input("Press Enter to get a random fact or type q to quit")
    if user_input.lower() == "q":
        speak("Goodbye" ,rate="200", voice_index=1)
        break
    get_random_fact()



    

