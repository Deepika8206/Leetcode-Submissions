# ======================================
# LeetCode Problem: design hashmap
# Language: python
# Link: https://leetcode.com/problems/design-hashmap/
# Synced by: LinkCode
# Date: 12/1/2026, 9:49:19 PM
# ======================================


class MyHashMap(object):

    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        index = key % self.size
        for pair in self.buckets[index]:
            if pair[0] == key:
                pair[1] = value
                return
        self.buckets[index].append([key,value])           

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        index = key % self.size
        for pair in self.buckets[index]:
            if pair[0]==key:
                return pair[1]
        return -1

    def remove(self, key):
        """
        :type key: int
        :rtype: None
        """
        index = key% self.size
        for pair in self.buckets[index]:
            if pair[0] == key:
                self.buckets[index].remove(pair)
                return

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)