import types


buildings = [
    ("onuegwunwoke palace", "palace", 1957),
    ("white house estate", "housing estate", 1965),
    ("akwakuma town hall", "hall", 1996),
    ("akwakuma shopping plaza", "plaza", 2004),
    ("full gospel fellowship", "church", 2010),
    ("familymart supermarket", "supermarket", 2021),
    ("felicity", "house", 2002),
    ("geotina", "house", 1997),
]

oldest = buildings[0]
for building in buildings:
    if building[2] < oldest[2]:
       oldest = building
print("Oldest building:")
print(oldest)

print()

print("Unique building types:")
print(types)

print("\nBuildings built after 2000:")

for building in buildings:
    if building[2] > 2000:
        print(building)
        # Assume the current year is 2026
current_year = 2026
total_age = 0

for building in buildings:
    age = current_year - building[2]
    total_age = total_age + age

average_age = total_age / len(buildings)

print("\nAverage Age of Buildings:")
print(average_age)

print("\n========== BUILDING REPORT ==========")

print("Oldest Building:")
print(oldest)

print("\nUnique Building Types:")
print(types)

print("\nBuildings Built After 2000:")
for building in buildings:
    if building[2] > 2000:
        print(building)

print("\nAverage Age:")
print(round(average_age, 2))
