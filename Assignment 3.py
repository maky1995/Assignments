my_name = "Chiamaka Nkemjika Nwankwo"

mother_name = "Ikechukwu Ifeyinwa Patricia"

street = "Onuegwunwoke Street Akwakuma Owerri"

text = my_name + " " + mother_name + " " + street

print(text)

new_text = ""
for letter in text:
    if letter != " ":
        new_text = new_text + letter
print(new_text)

print(len(new_text))
letters = set(new_text.lower())

print(letters)
vowels = "aeiou"
count = 0
for letter in new_text.lower():

    if letter in vowels:

        count += 1
percentage = (count / len(new_text)) * 100

print(percentage)
highest = 0
most_letter = ""

for letter in set(new_text.lower()):

    total = 0

    for item in new_text.lower():

        if letter == item:
            total += 1

    if total > highest:
        highest = total
        most_letter = letter

print(most_letter)  

vowels = "aeiou"

answer = True

for v in vowels:

    if v not in new_text.lower():

        answer = False

print(answer)


