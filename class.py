class person:
    def __init__(self,name,dept):
        self.name=name
        self.dept=dept 
       # print(self.name)
        #print(self.dept)
    def get_details(self):
        return f"{self.name}:{self.dept}"  
p1=person("shesh","CSE")
print(p1.get_details())