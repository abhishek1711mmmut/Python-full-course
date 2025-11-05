text1="My name is {1} and I live in {0}"
name, country="Abhishek", "INDIA"
print(text1.format(country, name))

# bettter aproach usign fstring
print(f"My name is {name} and I live in {country}")  # this will populate the vaniable value

# to retain the curly bracket in fstring, use double curly bracket
print(f"My name is {{name}} and I live in {{country}}")

price=49.0342
print(f"Buy this at only {price:.4f} dollars.")

