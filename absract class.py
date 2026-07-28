from abc import ABC, abstractmethod
class Absclass(ABC):
    def print(self,x):
        print("passed value:",x)
    @abstractmethod
    def task(self):
        print("we are inside Absclass task")
class test(Absclass):
    def task(self):
        print("we are inside test class task")
test_obj=test()
test_obj.task()
test_obj.print(100)
