# bst code and performing 7 operations on it
class Node:
    def __init__(self, data):
        self.data = data  # data contains exam result
        self.left = None  # low marks
        self.right = None # high marks


class bst:
    def __init__(self):
        self.root = None  # starting point la none asta

    def insert(self, root, data):
        if root is None:
            return Node(data)
        if data < root.data:
            root.left = self.insert(root.left, data)   # kami asel tar left la insert karaycha
        else:
            root.right = self.insert(root.right, data) # jasta asel tar right la insert karaycha
        return root

    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")  # prints cleanly on one line
            self.inorder(root.right)

    # def preorder(self, root):
    #     if root is not None:
    #         print(root.data, end=" ")
    #         self.preorder(root.left)
    #         self.preorder(root.right)

    # def postorder(self, root):
    #     if root is not None:
    #         self.postorder(root.left)
    #         self.postorder(root.right)
    #         print(root.data, end=" ")

    # FIXED: renamed highst -> highest + added empty check
    def highest(self, root):
        if root is None:
            return None
        temp = root
        while temp.right is not None:
            temp = temp.right
        return temp.data

    def lowest(self, root):
        if root is None:
            return None
        temp = root
        while temp.left is not None:
            temp = temp.left
        return temp.data

    # ADDED: missing search method
    def search(self, root, key):
        if root is None:
            return False
        if root.data == key:
            return True
        if key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    def delete(self, root, key):
        if root is None:
            return root
        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp = self.lowest(root.right)
            root.data = temp
            root.right = self.delete(root.right, temp)
        return root

    def total(self, root):
        if root is None:
            return 0
        return root.data + self.total(root.left) + self.total(root.right)

    def count(self, root):
        if root is None:
            return 0
        return 1 + self.count(root.left) + self.count(root.right)

    def average(self, root):
        if root is None:
            return 0
        return self.total(root) / self.count(root)

    # 4. Count Scores Above 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count = 1 if root.data > 50 else 0
        count += self.count_above_50(root.left)
        count += self.count_above_50(root.right)
        return count


b = bst()
scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

# Insert all scores
for i in scores:
    b.root = b.insert(b.root, i)

print("Ascending Order:")
b.inorder(b.root)

print("\n\nHighest Score:")
print(b.highest(b.root))       # FIXED: matches renamed method

print("\nLowest Score:")
print(b.lowest(b.root))

print("\nStudents Above 50:")
print(b.count_above_50(b.root))

print("\nSearch Score 67:")
print(b.search(b.root, 67))    # NOW WORKS -> True

print("\nDelete Score 67:")
b.root = b.delete(b.root, 67)

print("After Deletion:")
b.inorder(b.root)

print("\n\nAverage Score:")
print(round(b.average(b.root), 2))