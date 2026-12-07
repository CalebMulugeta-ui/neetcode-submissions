from collections import deque
class LRUCache:

    def __init__(self, capacity: int):
        self.lruMap = {}
        self.capacity = capacity
        self.queue = deque()
        


    def get(self, key: int) -> int:
        lruMap,queue =self.lruMap, self.queue
        if key in lruMap:
            queue.remove(key)
            queue.append(key)
            return lruMap[key]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        lruMap,queue,capacity =self.lruMap, self.queue,self.capacity

        if key in lruMap:
            lruMap[key] = value
            queue.remove(key)
            queue.append(key)
        else:
            if len(queue) < capacity:
                lruMap[key] = value
                queue.append(key)
            else:
                #check least used pair, 
                #remove it from map and other strc, 
                #.add new pair to both
                leastUsedKey = queue.popleft()
                del lruMap[leastUsedKey]
                lruMap[key] = value
                queue.append(key)
                
                


        
