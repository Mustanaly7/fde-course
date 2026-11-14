# Question 1  ---Clean up a name---

# initialName = " aMNA rAZA "
# cleanedName = initialName.title().strip()
# print(f"Welcome {cleanedName}! Your name has {len(cleanedName)} characters")

# Question 2  ---Clean an Email---

# initialEmail = " Ali.Khan@GMAIL.com "
# cleanedEmail = initialEmail.lower().strip()
# print(f"Email: {cleanedEmail} ({len(cleanedEmail)} Characters)")

# Question 3  ---A receipt Line---

# item = " wireless MOUSE "
# quantity = 3
# price = 2499
# totalPrice = quantity * price

# print(f"{item.strip().title()} x{quantity} = Rs {totalPrice:,}")

# Question 4 ---Order codes---

# code = " ord-2024-0042 "
# cleanedCode = code.strip().replace("-", "").upper()
# print(f"Order {cleanedCode} ({len(cleanedCode)} Characters)")

# Question 5 ---Usernames----

# first = " Bilal "
# last = "QURESHI "
# city = "lahore"

# first = first.strip().lower()
# last = last.strip().lower()
# citySliced = city[:3]

# username = first + "." + last + "_" + citySliced

# print(f"Welcome, {first.title()} {last.title()} from {city.title()}!")
# print(f"Your username is {username} ({len(username)} characters).")
