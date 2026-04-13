from flask import Flask
app = Flash (__name__)

@app.route('/')
def home ():
  return "Merhaba, Buluttan Selam!"
