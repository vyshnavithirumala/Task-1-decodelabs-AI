responses = {
    "hello" : "Hi!",
    "bye" : "Goodbye",
    "thankyou" : "you're welcome"
    }

while(True):
    user=input("you").lower().strip()
    if user=="thankyou":
        print("you're welcome")    
        break
    print(responses.get(user,"I dont understand that"))
    