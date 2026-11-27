# ======================================
# LeetCode Problem: design hashset
# Language: python
# Link: https://leetcode.com/problems/design-hashset/
# Synced by: LinkCode
# Date: 11/27/2026, 10:08:33 PM
# ======================================


class MyHashSet(object):

    def __init__(self):
        self.hashset = []

    def add(self, key):
        """
        :type key: int
        :rtype: None
        """
        if key not in self.hashset:
            self.hashset.append(key)

    def remove(self, key):
        """
        :type key: int
        :rtype: None
        """
        if key in self.hashset:
            self.hashset.remove(key)

    def contains(self, key):
        """
        :type key: int
        :rtype: bool
        """
        if key in self.hashset:
            return True
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)