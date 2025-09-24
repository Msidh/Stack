class Stackey:

    def __init__(self): #properties
        self.list = []
    def push(self, item):
        self.list.append(item)


    def pop(self):
        if len(self.list) > 0:
            self.list.pop()
        else:
            print("No items to delete.")


    def top(self):
        if len(self.list) > 0:
            print(self.list[-1])
        else: 
            print("No items to view.")
            

    def size(self):
        print((len(self.list)))


    def display(self):
        print(self.list)


stack1 = Stackey()
stack1.push(3)
stack1.push(12)
stack1.push(2)
stack1.push(7)
stack1.push(19)
stack1.display()
stack1.pop()
stack1.display()
stack1.top()
stack1.pop()
stack1.pop()
stack1.pop()
stack1.pop()
stack1.pop()
stack1.size()
stack1.display()




# operations you can do with stack
# push --- adding an item to the top of the stack
# pop --- deletes an item from the top of the stack
# top --- viewing the top item of the stack
# size --- number of items in the stack
# display --- show all items that are curenttly in the stack