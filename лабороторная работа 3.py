data = int(input())
if data == 1:
  print("Январь")
elif data == 2:
  print("Февраль")
elif data == 3:
  print("Март")
elif data == 4:
  print("Апрель")
elif data == 5:
  print("Май")
elif data == 6:
  print("Июнь")
elif data == 7:
  print("Июль")
elif data == 8:
  print("Август")
elif data == 9:
  print("Сентябрь")
elif data == 10:
  print("Октябрь")
elif data == 11:
  print("Ноябрь")
elif data == 12:
  print("Декабрь")

#2
num = int(input())
if num % 2 == 0:
  print("Четное")
else:
  print("Нечет")

#3
N = int(input())
if N > 40:
  print("STONKS")
else:
  print("NO STONKS")

#4
def is_year_leap(year):
  if year % 4 == 0 and year % 400 == 0 and year % 100 != 0:
    return "Visokos"
  else:
    return "No visokos"
print(is_year_leap(2018))
#5
def is_prime(n):
  if n > 1:
    for i in range(2, n):
      if n % i == 0:
        return False
    else:
      return True
  else:
    return False
print(is_prime(10))
#6
a = int(input())
b = int(input())
one = (-138/2)**1.3
two = (-69/(28**5.1))*4
if a > b * 3.6:
  a, b = b, a
if one.real < b < two.real:
    a, b = b, a
print(f"A = {a}; B = {b}")

#7
numbers = []

for x in range(5):
  numbers.append(int(input()))

if len(set(numbers)) == 5:
  print("Все пять уникальны")
else:
  print("Есть повторяющиеся")

negative = 0
chet = 0
promegutok = 0

for i in numbers:
  if i < 0:
    negative += 1
  elif i % 2 == 0:
    chet += 1
  elif -256 < i < 1024:
    promegutok += 1

print(negative)
print(chet)
print(promegutok)
#сложноe
if (((int(input())**2 + int(input())**3)/int(input())+3)/4) % 2 == 0:
  print("Четное")
else:
  print("Нечетное")
