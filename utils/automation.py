import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from pywinauto.application import Application
from utils.voice_feedback import speak

# FILE CRUD
def file_crud(action, filename, content=None):
    if action == "create":
        with open(filename, "w") as f:
            f.write(content or "")
        speak(f"File {filename} created.")
    elif action == "read":
        with open(filename, "r") as f:
            data = f.read()
        speak(f"Reading file {filename}.")
        return data
    elif action == "update":
        with open(filename, "a") as f:
            f.write(content or "")
        speak(f"File {filename} updated.")
    elif action == "delete":
        os.remove(filename)
        speak(f"File {filename} deleted.")

# APP AUTOMATION
def open_notepad_and_type(text):
    app = Application().start("notepad.exe")
    app.UntitledNotepad.Edit.type_keys(text, with_spaces=True)
    speak("Typed in Notepad.")

def close_app(app_name):
    os.system(f"taskkill /im {app_name}.exe /f")
    speak(f"Closed {app_name}.")

def read_notepad():
    app = Application().connect(path="notepad.exe")
    text = app.UntitledNotepad.Edit.window_text()
    speak("Reading Notepad content.")
    return text

# WEB AUTOMATION
def web_search_and_read(query):
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys(query)
    search_box.submit()
    speak(f"Searching Google for {query}.")
    driver.implicitly_wait(3)
    results = driver.find_elements(By.CSS_SELECTOR, "h3")
    if results:
        speak(f"First result: {results[0].text}")
    driver.quit()

def fill_form_example():
    driver = webdriver.Chrome()
    driver.get("https://www.w3schools.com/html/html_forms.asp")
    input_box = driver.find_element(By.ID, "fname")
    input_box.clear()
    input_box.send_keys("Jarvis")
    speak("Filled the form with 'Jarvis'.")
    driver.quit()