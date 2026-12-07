class Node:
    def __init__(self,key,val):
        self.key, self.val = key,val
        self.prev = self.next = None



class LRUCache:

    def __init__(self, capacity: int):
        self.lruMap = {}
        self.capacity = capacity

        #left = LRU, right = MRU
        self.left,self.right = Node(0,0), Node(0,0)
        self.left.next,self.right.prev = self.right,self.left

    def remove(self,node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.next = None
        node.prev = None
        

    
    def insert(self,node):
        self.right.prev.next = node
        node.prev = self.right.prev
        self.right.prev = node
        node.next = self.right
        
    def get(self, key: int) -> int:
        lruMap = self.lruMap

        if key in lruMap:
            self.remove(lruMap[key])
            self.insert(lruMap[key])
            return lruMap[key].val

        return -1
        

    def put(self, key: int, value: int) -> None:
        lruMap,capacity =self.lruMap,self.capacity

        if key in lruMap:
            self.remove(lruMap[key])
        lruMap[key]= Node(key,value)
        self.insert(lruMap[key])

        if len(lruMap) > capacity:
            leastUsedNode = self.left.next
            self.remove(leastUsedNode)
            del lruMap[leastUsedNode.key]



                

                
                


        
