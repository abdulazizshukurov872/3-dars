dict1={
'salom':'hello',
'xayr':'bye',
'kok':'blue',
'fil':'elephant',
'oq':'white'
}
print(dict1.items())

dict2={
   "brand":"mustang",
   "model":"ford",
   "year":1978
}
x = dict2.get("model")
print(x)

kalit=input("Qaysi kalitni ochirmoqchisiz:")
if kalit in dict2:
    qiymat = dict2.pop(kalit)
    print(f"{kalit} elementi ({qiymat}) o‘chirildi.")
else:
    print("Bunday kalit mavjud emas")
print("Yangi dictionary:", dict2)

print(dict1.values())
print(dict1.keys())

for x, y in dict2.items():
  print(x, y)




