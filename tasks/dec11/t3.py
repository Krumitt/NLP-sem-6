from nltk.corpus import inaugural

print("First 10 words of Washington's 1789 speech:")
print(inaugural.words("1789-Washington.txt")[:10])

print("\nFirst 10 words of Lincoln's 1861 speech:")
print(inaugural.words(fileids="1861-Lincoln.txt")[:10])

print("\nFirst 10 words of Obama's 2009 speech:")
print(inaugural.words(fileids="2009-Obama.txt")[:10])
