y_movies = [
    "The Polygamist",
    "Zeus",
    "Rat Race",
    "Mr Queen",
    "Under the Queen's Umbrella",
    "Red Sleeve",
    "The Clown",
    "The 8 Game Show"
]

friend1_movies = [
    "The Clown",
    "The Affair",
    "My Royal Nemesis",
    "Mr Queen",
    "Broken Marriage",
    "Bon Appetit Your Majesty",
    "Dune",
    "Purified"
]

friend2_movies = [
    "The Clown",
    "Titanic",
    "Frozen",
    "Moana",
    "Mr Queen",
    "The Crowned Clown",
    "Royal Kitchen",
    "Fast and Furious"
]

my_set = set(y_movies)
friend1_set = set(friend1_movies)
friend2_set = set(friend2_movies)

all_three = my_set & friend1_set & friend2_set

print("Movies all three agree on:")
print(all_three)

only_me = my_set - friend1_set - friend2_set

print("\nMovies only I want:")
print(only_me)

me_friend1 = (my_set & friend1_set) - friend2_set

print("\nWanted by Me and Friend 1:")
print(me_friend1)

me_friend2 = (my_set & friend2_set) - friend1_set

print("\nWanted by Me and Friend 2:")
print(me_friend2)

friend1_friend2 = (friend1_set & friend2_set) - my_set

print("\nWanted by Friend 1 and Friend 2:")
print(friend1_friend2)

print("\nBest Compromise Picks:")
for movie in all_three:
    print(movie)

