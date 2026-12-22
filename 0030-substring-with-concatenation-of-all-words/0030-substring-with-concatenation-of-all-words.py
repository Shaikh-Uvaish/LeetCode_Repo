class Solution:
    def findSubstring(self, s, words):
        if not words:
            return []

        word_len = len(words[0])
        total = len(words) * word_len

        word_count = {}

        for word in words:
            word_count[word] = word_count.get(word, 0) + 1

        result = []

        for i in range(len(s) - total + 1):
            seen = {}

            for j in range(i, i + total, word_len):
                word = s[j:j + word_len]

                if word not in word_count:
                    break

                seen[word] = seen.get(word, 0) + 1

                if seen[word] > word_count[word]:
                    break

            else:
                result.append(i)

        return result