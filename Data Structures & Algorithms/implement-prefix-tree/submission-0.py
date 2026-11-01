class PrefixNode:
    def __init__(self):
        self.children={} #map char to corresponding Trie node
        self.is_end=False #whether this node marks the end of a word
class PrefixTree:
    def __init__(self):
        self.root=PrefixNode()
        
    def insert(self, word: str) -> None: 
        """
        insert "dog"
        - start with root
        - for every char in word, check whether it exists in current.children
        - If it doesn't exist -> create node for that char
        - Move current to that child
        - After processing all chars, mark the current node as the end
        """
        current=self.root
        for char in word:
            if char not in current.children: #if not exists, create new node
                current.children[char]= PrefixNode()
            #move to the children
            current=current.children[char]
        # mark the end
        current.is_end=True


    def search(self, word: str) -> bool:
        current=self.root
        for char in word:
            if char not in current.children:
                return False
            # move to children
            current=current.children[char]
        return current.is_end
        

    def startsWith(self, prefix: str) -> bool:
        current=self.root
        for char in prefix:
            if char not in current.children:
                return False
            # move to children
            current=current.children[char]
        return True
        
        