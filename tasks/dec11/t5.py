from nltk.corpus import inaugural
from nltk.probability import ConditionalFreqDist
from nltk.corpus import stopwords

words = [w.lower() for w in inaugural.words(fileids="2009-Obama.txt") if w.isalpha()]

stop = set(stopwords.words("english"))
words = [w for w in words if w not in stop]

cfd = ConditionalFreqDist((len(w) >= 5, w) for w in words)

print("Top 5 words with at least 5 letters in Obama's 2009 speech:")
print(cfd[True].most_common(5))

print("\nPercentage of these words in the speech:")
for w, c in cfd[True].most_common(5):
    print(w, round(c / len(words) * 100, 2), "%")
