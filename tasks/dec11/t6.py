import os
import nltk
import matplotlib.pyplot as plt
from nltk.corpus import inaugural
from nltk.corpus import stopwords

stop = set(stopwords.words("english"))

first = [w.lower() for w in inaugural.words(fileids="2009-Obama.txt") if w.isalpha()]
second = [w.lower() for w in inaugural.words(fileids="2013-Obama.txt") if w.isalpha()]

first = [w for w in first if w not in stop]
second = [w for w in second if w not in stop]

fd1 = nltk.FreqDist(first)
fd2 = nltk.FreqDist(second)

top = [w for w, c in (fd1 + fd2).most_common(10)]

print("Top 10 words from both of Obama's speeches:")
print(top)

print("\nCount of each word in 2009 and 2013:")
for w in top:
    print(w, fd1[w], fd2[w])

plt.plot(top, [fd1[w] for w in top], marker="o", label="2009 (first term)")
plt.plot(top, [fd2[w] for w in top], marker="o", label="2013 (second term)")
plt.title("Top 10 words in Obama's two inaugural speeches")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.yticks(range(0, 25, 3))
plt.legend()
assets = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(assets, exist_ok=True)
plt.savefig(os.path.join(assets, "t6_graph.png"), bbox_inches="tight")
plt.show()
