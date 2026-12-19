def make_greeting(language):

    def greet(name):
        if language == "hindi":
            print("Namaste,", name)
        elif language == "english":
            print("Hello,", name)
        else:
            print("Language not supported")

    return greet


hindi_greeting = make_greeting("hindi")
english_greeting = make_greeting("english")

hindi_greeting("Rahul")
english_greeting("Alex")
