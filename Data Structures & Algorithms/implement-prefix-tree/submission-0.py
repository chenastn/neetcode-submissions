class PrefixTree:
    """
    notes:
    in this problem we only have to worry about the lowercase characters a-z
    the logic of a trie follows that for each character in the insert method, we implement nodes following
    the previous character in that string. we have to mark the end of each word
    
    for example: 
        
    - insert(dog) gives, we see that we have to mark the end of the inserted "dog" since if we dont
    mark it we dont know if we inserted "do" or "d"

    - search(dog) requires us follow the tree (d -> o -> g (end)) until we reach the "g" where we check if
    "g" is an ending character. if the final character is an ending character we return true
    if we ran "do" we follow the tree (d -> o) which returns false since we do not end on an ending character

    - startsWith(do) requires us to follow the tree (d -> o). since we have "d" and "o" as valid characters along our tree
    we know that there must be a word that starts with "do" since there is guaranteed to be an ending character down the tree, we return true

    - insert(den)

              root
              /  \
             d
            / \
           o   e
          /     \
         g (end)  n (end)
    """

    def __init__(self):
        self.root = PrefixNode()

    def insert(self, word: str) -> None:
        cur = self.root

        for c in word:
            if c not in cur.children:
                cur.children[c] = PrefixNode()
            cur = cur.children[c]
        cur.end = True

    def search(self, word: str) -> bool:
        cur = self.root

        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]

        return cur.end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for c in prefix:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        
        return True
        
class PrefixNode:
    def __init__(self):
        self.children = {}
        self.end = False
