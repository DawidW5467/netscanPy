class Console:
    def __init__(self):
        print("Welcome!")
        self.answer = ""

    def commands(self):
        self.answer = input("Commands: myip, testHost, selectInterface, interfaceInfo, scanNetwork, END")

    def getAnswer(self):
        return self.answer.lower()

