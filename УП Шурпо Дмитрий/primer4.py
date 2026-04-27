import requests

ответ = requests.get("https://api.agify.io?name=Anna&country_id=RU")

данные = ответ.json()

имя = данные ["name"]
возраст = данные ["age"]
количество = данные ["count"]
страна = данные ["country_id"]


print(имя)
print(возраст)
print(количество)
print(страна)

if страна == "RU":
    print(f"""{имя} from Russia""")
elif страна == "US":
    print(f"""{имя} from America""")

elif страна == "HelloWorld":
    print(f"""{имя} from HelloWorld""")

else:
    print(f"""data not found""")
                

