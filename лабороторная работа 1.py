a = 5
b = int(input())
print(a*b)


#2
a = int(input())
b = int(input())
print((a+b)**2)


#3
a = 15
b = 10
C = int(input())
print((a+b)/C)


#4
a = int(input())
b = int(input())
print((a**2) + 2 * a * b + (b**2))


#5
print("Введите первую сторону:")
a = int(input())
print("Введите вторую сторону:")
b = int(input())
print("Введите третью сторону:")
c = int(input())
print("Введите высоту:")
h = int(input())
P = a + b + c
S = 1/2 * a * h
print(f"Периметр: {P}; Площадь: {S}")


#6
a = int(input())
b = int(input())
print(((a**3 + 14)/5)*b)



#7
print(int(input())**2/int(input()))


#8
a = int(input())
b = int(input())
if a.is_integer() == False and b.is_integer() == False:
  print(int(a//b))
print(a*b)
print(a%b)


#9
print("Ввести секунды:")
n = int(input())
if n < 60:
  print("0 дней, 0 часов, 0 минут")
else:
  print(f"{round(((n/60)/60)/24)} дней, {round((n/60)/60)} часов, {round(n/60)} минут")


#10
n = int(input())
print(n, " ", n**2, " ", n**3)
