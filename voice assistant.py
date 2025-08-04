import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import os
import random
import requests
import smtplib
from email.message import EmailMessage

# ---------------- Configuration ----------------
USER_NAME = "Vineesha"
EMAIL_ADDRESS = "vineesha76004@gmail.com"
EMAIL_PASSWORD = "your_app_password"
WEATHER_API_KEY = "your_openweathermap_api_key"
MUSIC_FOLDER = "C:\\Users\\Public\\Music"

# ---------------- Initialize TTS ----------------
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio, language='en-in')
        print("User:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't understand that.")
        return ""


def tell_time():
    time_now = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {time_now}")

def tell_date():
    date_today = datetime.datetime.now().strftime("%A, %B %d, %Y")
    speak(f"Today is {date_today}")

def tell_joke():
    jokes = [
        "Why don’t scientists trust atoms? Because they make up everything!",
        "What do you call a bear with no teeth? A gummy bear!",
        "I'm reading a book about anti-gravity. It's impossible to put down!"
    ]
    speak(random.choice(jokes))

def search_wikipedia(query):
    speak("Searching Wikipedia...")
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except:
        speak("No results found on Wikipedia.")

def open_website(site_name):
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "github": "https://www.github.com"
    }
    if site_name in websites:
        webbrowser.open(websites[site_name])
        speak(f"Opening {site_name}")
    else:
        speak(f"Sorry, I don't know the site {site_name}")

def play_music():
    try:
        songs = os.listdir(MUSIC_FOLDER)
        if songs:
            song = random.choice(songs)
            os.startfile(os.path.join(MUSIC_FOLDER, song))
            speak(f"Playing {song}")
        else:
            speak("No music files found.")
    except:
        speak("Cannot access music folder.")

def get_weather(city="Hyderabad"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    try:
        data = requests.get(url).json()
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        speak(f"The current temperature in {city} is {temp}°C with {description}")
    except:
        speak("Couldn't fetch the weather.")

def send_email():
    try:
        msg = EmailMessage()
        msg.set_content("This is a test email from my assistant.")
        msg["Subject"] = "Test Email"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = "receiver@example.com"

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        speak("Email sent successfully.")
    except:
        speak("Failed to send the email.")

def system_command(cmd):
    if cmd == "shutdown":
        os.system("shutdown /s /t 1")
    elif cmd == "restart":
        os.system("shutdown /r /t 1")
    elif cmd == "lock":
        os.system("rundll32.exe user32.dll,LockWorkStation")

def greet_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        greet = "Good morning"
    elif hour < 18:
        greet = "Good afternoon"
    else:
        greet = "Good evening"
    speak(f"{greet}, {USER_NAME}. I am your assistant. How can I help you today?")

# ---------------- Main Run Function ----------------
def run_assistant():
    greet_user()
    while True:
        command = listen()

        if "time" in command:
            tell_time()
        elif "date" in command:
            tell_date()
        elif "joke" in command:
            tell_joke()
        elif "wikipedia" in command:
            query = command.replace("wikipedia", "")
            search_wikipedia(query.strip())
        elif "open" in command:
            site = command.split("open ")[-1]
            open_website(site)
        elif "play music" in command:
            play_music()
        elif "weather" in command:
            get_weather()
        elif "email" in command:
            send_email()
        elif "shutdown" in command:
            speak("Shutting down the system.")
            system_command("shutdown")
            break
        elif "restart" in command:
            speak("Restarting the system.")
            system_command("restart")
            break
        elif "lock" in command:
            speak("Locking the system.")
            system_command("lock")
        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break
        else:
            speak("Sorry, I don't understand that command.")

# ---------------- Start the Assistant ----------------
if __name__ == "__main__":
    run_assistant()
