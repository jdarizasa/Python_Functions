import wikipedia

wikipedia.set_user_agent("MiBotPython/1.0 (jdarizasa@unal.edu.co)")

def scrape(name = "Microsoft", length=1):
    result = wikipedia.summary(name, sentences= length)
    return result

print(scrape("Facebook"))