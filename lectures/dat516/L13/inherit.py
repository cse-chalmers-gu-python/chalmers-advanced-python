# 0: A completely empty class.
class Something: ...

# Even without __init__() it can be instatiated,
# because it inherits a default __init__() method (which does nothing).
s = Something()

# We can always put arbitrary variables into the object at runtime,
# although this is considered bad practice.
# A type-checker will show this as an error, but it is valid Python.
s.number = 67
assert s.number == 67

# ---

# 1: A class for a Person, with a name.
class Person:
    def __init__(self, name: str):
        self.name = name

# When created instances of Person we must provide a name,
# because the __init__() method requires this.
p = Person("Selma")
assert p.name == "Selma"

# ---

# 2: A class for a Child, which inherits from Person without overriding __init__().
class Child(Person): ...

# Since Child does not specify its own __init__() it is inherited from its superclass Person.
# Thus, creating a Child instances also requires a name:
c = Child("Alfred")
assert c.name == "Alfred"
# d = Child() # TypeError: Person.__init__() missing 1 required positional argument: 'name'

# ---

# 3: A class for a Student, which inherits from Person and
# overrides __init__(), without calling super().__init__()
class Student(Person):
    def __init__(self, course: str):
        self.course = course

# Since Student does not call the __init__() method of its superclass Person,
# the `name` instance variable is never initialised.
s = Student("DAT516")
assert s.course == "DAT516"
# assert s.name # AttributeError: 'Student' object has no attribute 'name'

# ---

# 4: A class for a named Student, which inherits from Person and
# overrides __init__(), which in turn calls super().__init__()
class NamedStudent(Person):
    def __init__(self, name: str, course: str):
        super().__init__(name)
        self.course = course

# Since NamedStudent does call the __init__() method of its superclass Person,
# the `name` instance variable is initialised.
ns = NamedStudent("Marie", "DAT516")
assert ns.name == "Marie"
assert ns.course == "DAT516"
