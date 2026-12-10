class Node:
    def __init__(self,key:int,val:int):
        self.key=key
        self.val=val
        self.prev=None
        self.next=None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.cache={}
        # head and tail dummy nodes for LinkedList
        self.head=Node(0,0)
        self.tail=Node(0,0)
        #connect dummy nodes
        self.head.next=self.tail
        self.tail.prev=self.head
    # additional helper functions for LinkedList
    def remove(self,node:Node):
        prev_node=node.prev
        next_node=node.next
        # update linkedlist
        prev_node.next=next_node
        next_node.prev=prev_node


    def insert(self,node:Node):
        # insert to the beginning as MRU
        temp_node=self.head.next
        temp_node.prev=node
        self.head.next=node
        node.next=temp_node
        node.prev=self.head
        

    def get(self, key: int) -> int:
        # the key doesn't exist
        if key not in self.cache:
            return -1
        # also update linkedlist
        node=self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        # case key already exists -> retrive the node -> update
        if key in self.cache:
            updated_node=self.cache.get(key)
            updated_node.val=value
            self.remove(updated_node)
            self.insert(updated_node)
        else:
            # case key doesn't exist
            # create new node
            new_node=Node(key,value)
            # check if size exceeds capacity, if yes then evict LRU
            current_size=len(self.cache)
            if current_size>=self.capacity:
                # retrive LRU from tail and remove
                LRU_node=self.tail.prev
                removed_key=LRU_node.key
                self.remove(LRU_node)
                self.cache.pop(removed_key)
            # add new node
            self.cache[key]=new_node
            self.insert(new_node)







        


