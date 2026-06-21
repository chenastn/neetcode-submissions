class WordDictionary:
    """
    notes:
    we can do this similarly to a trie implementation, we need a PrefixNode()/TrieNode()
    the initialization and addWord function's body is the same as a trie's implementation

    when searching a word, we need to take into account the '.' wildcard character
    since this '.' can be any child node currently in the children map there can be multiple paths to check down our tree
    this means we must use recursive dfs rather than iterating through the children
    """

    def __init__(self):
        self.root = PrefixNode()

    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            if c not in cur.children:
                cur.children[c] = PrefixNode()
            cur = cur.children[c]
        cur.end = True

    def search(self, word: str) -> bool:
        def dfs(index, root):
            cur = root
            for i in range(index, len(word)):
                c = word[i]
                if c == '.':
                    for child in cur.children.values():
                        if dfs(i + 1, child):
                            return True
                    return False
                else:
                    if c not in cur.children:
                        return False
                    cur = cur.children[c]
            return cur.end
        return dfs(0, self.root)

        
class PrefixNode():
    def __init__(self):
        self.children = {}
        self.end = False