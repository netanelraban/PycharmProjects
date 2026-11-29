# ---------- חלק א' : מחירון ----------
price = {}

print("הכנסת מוצרים למחירון")
for i in range(5):
    product = input("הכנס שם מוצר: ")
    product_price = int(input("הכנס מחיר: "))
    price[product] = product_price

print("\nמחירון:", price)

# ---------- חלק ב' : עגלת קניות ----------
shopping_cart = {}

n = int(input("\nכמה מוצרים להכניס לעגלת הקניות? "))

for i in range(n):
    product = input("הכנס שם מוצר: ")
    amount = int(input("הכנס כמות: "))
    shopping_cart[product] = amount

print("\nעגלת קניות:", shopping_cart)

# ---------- חלק ג' : חישוב סכום ----------
total = 0

for product in shopping_cart:
    if product in price:
        total += price[product] * shopping_cart[product]
    else:
        print("המוצר", product, "לא קיים במחירון")

print("\nסכום הקנייה הכולל:", total, "₪")


words_count = {}

print("\nהכנס מילים (הקלד stop לסיום):")

while True:
    word = input()
    if word == "stop":
        break

    if word in words_count.keys():
        words_count[word] += 1
    else:
        words_count[word] = 1

print("\nכמות מופעים לכל מילה:")
for word in words_count:
    print(word, ":", words_count[word])
