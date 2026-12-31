age = 17
if age >= 18 :
    print("Adult User")
else:
    print("not authorized")

Temperature = int(input("Enter current temperature :"))

if Temperature >=28 :
    print("It's too hot")
elif Temperature > 22 and Temperature <28 :
    print("Normal Temperature")
else :
    print("It's too cool")

service_active = True
question = input("Please enter your Question")
max_characters = 80
parsed_question = question.strip()

if  "what is ai" in parsed_question.lower() and len(parsed_question) <= max_characters :
    print("It is just an human built artificial intelligence")
elif "explain python" in parsed_question.lower() and len(parsed_question) <= max_characters :
    print("Python is an programming language ....")
elif "" == parsed_question :
    print("service unavailable")
elif len(parsed_question) > max_characters :
   print("question too long") 
elif  en(parsed_question) <= max_characters and service_active :
    print("acceptable question")
else :
    print("I cannot answer your question")