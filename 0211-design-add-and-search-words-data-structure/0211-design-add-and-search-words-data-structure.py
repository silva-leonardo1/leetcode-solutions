from collections import deque
class TrieNode():
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    def search(self, word: str) -> bool:
        nodes = [self.root]
        for ch in word:
            nxt = []
            for node in nodes:
                if ch == '.':
                    nxt.extend(node.children.values())
                elif ch in node.children:
                    nxt.append(node.children[ch])
            if not nxt:
                return False
            nodes = nxt
        return any(node.is_end for node in nodes)




      



# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)