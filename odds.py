import datetime as dt
import time
import random

odds = []

for numero in range(1, 60):
    if numero / 2 == 0:
        continue
    odds.append(numero)
    
for i in range(5):
#Retorna o minuto atual
    right_this_minute = dt.datetime.today().minute

    if right_this_minute in odds:
        print("This minute seems a little odd.")
    else:
        print("Not an odd minute")
    wait_time = random.randint(1,60)
    print(f"{wait_time} segundos de espera")
    if i == :
        continue
    time.sleep(wait_time)
#Retorna a data de hoje
print(dt.date.today())
#Retorna o dia de hoje
print(f"Dia {dt.date.today().day}")
#Retorna o mês de hoje
print(f"Mês {dt.date.today().month}")
#Retorna o ano de hoje
print(f"Ano {dt.date.today().year}")


#Data de hoje como string
print(dt.date.isoformat(dt.date.today()))
