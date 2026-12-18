class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        d = {}
        word_set = set(wordDict)

        max_len = max(map(len, word_set))

        def dfs(i):
            if i == len(s):
                return True

            if i in d:
                return d[i]

            for j in range(i, min(i + max_len, len(s))):
                word = s[i:j+1]

                if word in word_set and dfs(j+1):
                    d[i] = True
                    return True

            d[i] = False
            return False

        return dfs(0)
