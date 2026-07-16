Noodles = ("Chinese Noodles", "Indian Noodles", 20, "Hard")
Pasta = ("Spaghetti Pasta", 45, "Rotelle Pasta", "Extreme")
print("Recipe 1 - ", Noodles)
print("Name - ", Noodles[0])
print("Cuisine - ", Noodles[1])
print("Difficulty - ", Noodles[3])


Recipe_Book = (Noodles, Pasta)
print("\nFirst recipe name - ", Recipe_Book[0][0])
print("Second recipe name - ", Recipe_Book[1][2], "mins")
print("Pasta details (sliced) - ", Pasta[1:3])


print("\nPasta Recipe details - ")
for detail in Pasta:
    print("-", detail)


Things_in_Pasta = {"Tomato", "Garlic", "Olive Oil", "Chilli", "Pasta", "Garlic"}
Things_in_Noodles = {"Soy Sauce", "Shaoxing Wine", "Oil", "Cornflour", "Cabbage", "Garlic"}
print("\nPasta Ingredients:", Things_in_Pasta)
print("Noodles' Ingredients - ", Things_in_Noodles)


Every_Ingredient = Things_in_Pasta.union(Things_in_Noodles)
Common = Things_in_Noodles.intersection(Things_in_Pasta)
only_pasta = Things_in_Pasta.difference(Things_in_Noodles)
Unique_to_each = Things_in_Pasta.symmetric_difference(Things_in_Noodles)

print("\nAll Ingredients (using '.union'", Every_Ingredient)
print("Common Ingredients in both of them (using '.intersection'", Common)
print("Things which're only in Pasta (using '.difference'", only_pasta)
print("All Ingredients (using'sys.deffernece'", Unique_to_each)