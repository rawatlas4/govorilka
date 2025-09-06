import speech_recognition as sr#імпортуємо бібліотеку
raspoznovatel = sr.Recognizer()#створюємо об'єкт який відповідає за розпізнавання мови
def vvod_golosa():#запис аудио
    with sr.Microphone() as source:
        print("слухаю")
        audio = raspoznovatel.listen(source)
    return audio
def iz_golosa_v_tekst(audio):#розпізнаввая мови
    try:
        text = raspoznovatel.recognize_google(audio,language = 'uk-UK')
        print("Ви сказали" + text)
    except:
        text = ""
        print("моя твоя не понимать")
    return text
def main():#функція main, щоб запустити створені раніше функції.
    audio = vvod_golosa()
    text = iz_golosa_v_tekst(audio)
if __name__ == "__main__":
    main()