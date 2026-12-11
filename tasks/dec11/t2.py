from nltk.corpus import brown

print("The brown corpus categories are as follows:")
print(brown.categories())

for cat in ["adventure", "fiction"]:
    print(f"\nConsider the {cat} category")
    words = brown.words(categories=cat)
    print(f"Number of words in the {cat} category: ", len(words))
    print("First 20 words: ")
    print(words[:20])
