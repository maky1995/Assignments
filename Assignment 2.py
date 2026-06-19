contacts = [
    "Chidinma",
    "Deborah",
    "Anointing",
    "Laura",
    "Nwankwo ",
    "Gospel",
    "Emmanuel",
    "Chiamaka",
    "deborah",
    "Laura ",
    "gospel",
    "EMMANUEL",
    "chiamaka ",
    "Precious",
    "Victory"
]

My_clean_contacts = []
seen = set()
duplicates = set()

for name in contacts:
    new_name = name.strip().title()

    if new_name in seen:
        duplicates.add(new_name)
    else:
        seen.add(new_name)
        My_clean_contacts.append(new_name)

print("Clean Contact List")
for name in My_clean_contacts:
    print(name)

print("\nDuplicate Names:")
for name in duplicates:
    print(name)