from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0

        count = 1
        dq = deque([beginWord])
        while dq:
            for d in range(len(dq)):
                currentWord = dq.popleft()
                if currentWord == endWord:
                    return count

                for i in range(len(currentWord)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == currentWord[i]:
                            continue

                        tempWord = list(currentWord)
                        tempWord[i] = ch
                        if "".join(tempWord) in words:
                            words.remove("".join(tempWord))
                            dq.append("".join(tempWord))
            count += 1
        return 0