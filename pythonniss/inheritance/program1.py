class person:
	def f1(self):
		print("class A")

class student(person):
    def f2(self):
    	print("class B")

class engineering(student):
	def f3(self):
		print("class C")
ob= engineering()
ob.f1()
ob.f2()
ob.f3()