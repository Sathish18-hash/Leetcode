class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        words = set(wordDict)
        result: List[str] = []

        def backtrack(index: int, current: List[str]) -> None:
            if index == len(s):
                result.append(" ".join(current))
                return

            for end in range(index + 1, len(s) + 1):
                word = s[index:end]
                if word in words:
                    current.append(word)
                    backtrack(end, current)
                    current.pop()

        backtrack(0, [])
        return result