import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia 
import webbrowser
import os
import pyjokes
import pyautogui
import subprocess
import time


import time
time.sleep(10)  # Wait 10 seconds before running the code


engine=pyttsx3.init('sapi5')  # To take voice as a input
#Windows bydeafult gives a API to store voice as a input
voices=engine.getProperty('voices')
# print(voices)
# There are 2 voices 1 is male and other is female
engine.setProperty('voice', voices[0].id)
# print(voices[0].id)
# Male - Hazel



def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour=int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning, Harsh!")
    elif hour>=12 and hour<18:
        speak("Good Afternoon, Harsh!")
    else:
        speak("Good Evening, Harsh!")
    speak("I am Jarvis Sir. Please tell me how may i help you.")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.energy_threshold = 300
        r.dynamic_energy_threshold = True
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except Exception as e:
            print(f"Error while listening: {e}")
            return "None"

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"User said: {query}\n")
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
        return "None"
    except sr.RequestError as e:
        print(f"Could not request results from Google; {e}")
        return "None"
    except Exception as e:
        print(f"Unexpected error: {e}")
        return "None"

    return query

def sendEmail(to, content):
    pass

apps={
        "chrome" : "c:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "notepad": "C:\\Windows\\system32\\notepad.exe",
        "vscode": "C:\\Users\\HARSH JAIN\\OneDrive\\Desktop\\Visual Studio Code.lnk"
        
    }
def open_chrome_and_selectprofile():
    chrome_path="c:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"

    #Launch Chrome
    subprocess.Popen(chrome_path)
    speak("Sir, Which Chrome Profile should I select?")

    time.sleep(5)

    spoken_profile=takeCommand().lower()
    profile_names = ["Harsh", "Muskaan", "Person 1","Rishabh"] 

    if spoken_profile in profile_names:
        index=profile_names.index(spoken_profile)

        # Focus the first profile
        pyautogui.press('tab')  # Navigate to profile selection
        time.sleep(0.3)
        pyautogui.press('tab')  # Move into profile carousel
        time.sleep(0.3)


        # Move right to the desired profile
        for _ in range(index):
            pyautogui.press('right')
            time.sleep(0.3)

        pyautogui.press('enter')
        speak(f"Opening Chrome profile {spoken_profile}")
    else:
        speak("Sorry, I couldn't find that Chrome profile. Please say it again.")



if __name__ == "__main__":
    # speak("Harsh is a good boy")
    wishMe()
    while True:
        query=takeCommand().lower()

        #Logics for executing taks based on query
        if 'wikipedia' in query:
            speak("Searching wikipedia....")
            query=query.replace("wikipedia","")
            results=wikipedia.summary(query,sentences=100)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'thankyou' in query or 'thank you' in query:
            speak("You're welcome, Harsh. Shutting down Jarvis.")
            break

            # Opening webBrowsers
        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        
        elif 'play music'in query:
            music_dir='Jarvis/udtapunjab_u1bf1b76.mp3'
            songs=os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir,songs[0]))


        elif 'the time' in query:
            strTime=datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
            print(strTime)


        # elif 'open code' in query:
        #     codePath = "C:\\Users\\HARSH JAIN\\OneDrive\\Desktop\\Visual Studio Code.lnk"
        #     os.startfile(codePath)


        elif 'tell me a joke' in query:
            joke=pyjokes.get_joke()
            speak(joke)
    
       
        elif 'open' in query:
            for app in apps:
                if app in query:
                    os.startfile(apps[app])
                    speak(f"opening {app}")
                    break



        # elif 'email to Harsh' in query:
        #     try:
        #         speak("What should i Say?")
        #         content=takeCommand()
        #         to= "Harsh@gmail.com"
        #         sendEmail(to,content)
        #         speak("Email has been sent!")

        #     except Exception as e:
        #         print(e)
        #         speak("Sorry my friend harsh bhai. I am not able to send this email")
        #         print("Sorry my friend harsh bhai. I am not able to send this email")
        

        elif 'open chrome' in query or 'who is using chrome' in query:
            open_chrome_and_selectprofile()
