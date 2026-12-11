import nltk
from nltk.corpus import inaugural
from nltk.corpus import stopwords

stop = set(stopwords.words("english"))

first = [w.lower() for w in inaugural.words(fileids="2009-Obama.txt") if w.isalpha()]
second = [w.lower() for w in inaugural.words(fileids="2013-Obama.txt") if w.isalpha()]

first = [w for w in first if w not in stop]
second = [w for w in second if w not in stop]

fd1 = nltk.FreqDist(first)
fd2 = nltk.FreqDist(second)

print("Top 10 words in Obama's 2009 speech (first term):")
print(fd1.most_common(10))

print("\nTop 10 words in Obama's 2013 speech (second term):")
print(fd2.most_common(10))

print("\nPercentage of the top 10 words in the 2009 speech:")
for w, c in fd1.most_common(10):
    print(w, round(c / len(first) * 100, 2), "%")

print("\nPercentage of the top 10 words in the 2013 speech:")
for w, c in fd2.most_common(10):
    print(w, round(c / len(second) * 100, 2), "%")
