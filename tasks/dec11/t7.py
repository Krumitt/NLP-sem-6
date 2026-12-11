import os
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from nltk.corpus import inaugural
from nltk.corpus import stopwords

stop = set(stopwords.words("english"))

first = [
    w.lower() for w in inaugural.words(fileids="1789-Washington.txt") if w.isalpha()
]
second = [
    w.lower() for w in inaugural.words(fileids="1793-Washington.txt") if w.isalpha()
]

first = [w for w in first if w not in stop]
second = [w for w in second if w not in stop]

wc1 = WordCloud(
    width=800, height=400, background_color="white", random_state=1
).generate(" ".join(first))
wc2 = WordCloud(
    width=800, height=400, background_color="white", random_state=1
).generate(" ".join(second))

plt.figure(figsize=(14, 4))

plt.subplot(1, 2, 1)
plt.imshow(wc1)
plt.title("Washington 1789")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(wc2)
plt.title("Washington 1793")
plt.axis("off")

assets = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(assets, exist_ok=True)
plt.savefig(os.path.join(assets, "t7_wordcloud.png"), bbox_inches="tight")
plt.show()
