from nltk.corpus import inaugural
from nltk.probability import ConditionalFreqDist
from nltk.corpus import stopwords

stop = set(stopwords.words("english"))

for f in ["2009-Obama.txt", "2013-Obama.txt"]:
    words = [w.lower() for w in inaugural.words(fileids=f) if w.isalpha()]
    words = [w for w in words if w not in stop]

    cfd = ConditionalFreqDist((len(w) >= 5, w) for w in words)

    print(f"Top 10 words with at least 5 letters in {f}:")
    print(cfd[True].most_common(10))

    print(f"\nPercentage of these words in {f}:")
    for w, c in cfd[True].most_common(10):
        print(w, round(c / len(words) * 100, 2), "%")
    print()
