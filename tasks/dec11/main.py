import nltk
from nltk.corpus import brown
from nltk.corpus import inaugural
from nltk.probability import ConditionalFreqDist

# nltk.download()
# nltk.download("brown")
# nltk.download("inaugural")

# brown.categories()
# print(brown.categories())

# # categories = brown.categories()
# # print("Number of cat ", len(categories))
# # print("Categories:")
# # for cat in categories:
# #     print(" -", cat)


# # for cat in ["adventure", "fiction"]:
# #     words = brown.words(categories=cat)[:10]
# #     print()
# #     print("Category:", cat)
# #     print("Number of words:", len(words))
# #     print("Words:", words)

# # print(brown.words(categories="adventure"))
# # print(brown.words(categories="fiction"))

# for cat in ["adventure", "fiction"]:
#     words = brown.words(categories=cat)
#     print(cat, len(words))
#     print(words[:10])

# # inaugural.fileids()
# print(inaugural.fileids())

# # inaugural.words(fileid='2009-Obama.txt')[:50]
# # print(inaugural.words("1789-Washington.txt")[:10])
# # print(inaugural.words(fileids="2009-Obama.txt")[:50])
# # print(inaugural.words(fileids="2022-Trump.txt")[:50])
# # print(inaugural.words(fileids="1861-Lincoln.txt")[:50])
# print(inaugural.words(fileids="2009-Obama.txt")[:50])

# # Task 5 Frequency Distribution of words in a text
text1 = "Antarctica is the coldest, driest, and windiest continent on average, and has the highest average elevation. It is mainly a polar desert, with annual precipitation of over 200 mm (8 in) along the coast and far less inland. About 70% of the world's freshwater reserves are frozen in Antarctica, which, if melted, would raise global sea levels by almost 60 metres (200 ft). Antarctica holds the record for the lowest temperature recorded on Earth, −89.2 °C (−128.6 °F). The coastal regions can reach temperatures over 10 °C (50 °F) in the summer. Native species of animals include mites, nematodes, penguins, seals and tardigrades. Where vegetation occurs, it is mostly in the form of lichen or moss."
# fd = nltk.FreqDist(text1.split())
# print(fd.most_common(10))
# text2 = inaugural.words(fileids="2009-Obama.txt")
# fd2 = nltk.FreqDist(text2)
# # print(fd2.most_common(100))

# first = [w.lower() for w in inaugural.words(fileids="2009-Obama.txt") if w.isalpha()]
# second = [w.lower() for w in inaugural.words(fileids="2013-Obama.txt") if w.isalpha()]

# print(nltk.FreqDist(first).most_common(5))
# print(nltk.FreqDist(second).most_common(5))


# Task 6 Conditional Frequency Distribution of words in a text

words = [w.strip(".,()").lower() for w in text1.split()]
cfd = ConditionalFreqDist((len(w), w) for w in words if w.isalpha())
print(cfd[3].most_common())

# I want to find the high sounding words from any of the presidential speeches
# top 5 high frequency words from obama first and second terms
# what percentage of a speech is high sounding words ( over different speeches)
# something about word cloud to say which is the high frequency word
