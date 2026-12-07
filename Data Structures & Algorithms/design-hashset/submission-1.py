class MyHashSet:

    def __init__(self):
        self.my_set = []

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.my_set.append(key)
        
    def remove(self, key: int) -> None:
        if self.contains(key):
            self.my_set.remove(key)

    def contains(self, key: int) -> bool:
        return key in self.my_set
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)