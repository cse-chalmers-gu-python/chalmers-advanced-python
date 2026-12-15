# Demo exam HT26-2

## Instructions

Write your answers in Inspera. You can of course use separate sheets of paper to draft and experiment, but only the answers in Inspera will be graded. Your answers can and should be short.

Python interpreters such as Self Practice are not available. Hence you have to reason about the answers on your own.
Using pencil and paper is a good aid for this.

You are allowed to have with you one A4 paper, hand-written on both sides, with whatever information you want.

The exam has a total of 60 points. You will need at least:

- 24 points to pass with grade 3
- 36 points for grade 4
- 48 points for grade 5

The exam grade will also be the final grade for the course.

## Q1: Information extraction and storage (20p)

> Tests the ability to reason about complex expressions and their types, the use of comprehensions,
> data structures for information storage, and regular expressions.
>
> Format: 20 multiple-choice questions, 1 point each (no negative marking).

Many of the questions in this section will refer to the following data structure, containing population data of the top 3 cities in different countries.

```python
popdata = {
    "Sweden": [
        ("Stockholm", 1_000_000),
        ("Gothenburg", 622_000),
        ("Malmö", 375_000),
    ],
    "Norway": [
        ("Oslo", 1_100_000),
        ("Bergen", 276_000),
        ("Trondheim", 203_000),
    ],
    "Denmark": [
        ("Copenhagen", 1_400_000),
        ("Aarhus", 305_000),
        ("Odense", 187_000),
    ],
}
```

### 1.1

We want to obtain all city names in a single flat list. Which of the following comprehensions will do this?

a. `[ city for cities in popdata.items() for city in cities ]`  
b. `[ city for cities in popdata.items() for city,_ in cities ]`  
c. `[ city for cities in popdata.values() for city,_ in cities ]`  
d. `[ city for cities in popdata.values() for city in cities ]`  

<details markdown="1">
<summary>Solution</summary>

c. `[ city for cities in popdata.values() for city,_ in cities ]`

</details>

### 1.2

We want to count the total population for each country. Which of the following comprehensions will do this?

a. `{ country:sum(c[1] for c in cities) for country,cities in popdata.items()}`  
b. `{ country:sum(cities[1]) for country,cities in popdata.items()}`  
c. `{ country:sum(cities[1]) for cities in popdata.items()}`  
d. `{ country:sum(p for _,p in cities) for country,cities in popdata}`

<details markdown="1">
<summary>Solution</summary>

a. `{ country:sum(c[1] for c in cities) for country,cities in popdata.items()}`

</details>

### 1.3

What does the following comprehension give us?

```python
{ x[0] for x in popdata["Sweden"] if x[1] > 0.5e6 }
```

a. all city names and populations in Sweden  
b. populations of cities greater than 50 thousand  
c. Swedish cities with population over half a million  
d. an error is raised

<details markdown="1">
<summary>Solution</summary>

c. Swedish cities with population over half a million  

</details>

### 1.4

We want a list of all city names from all countries, sorted alphabetically. Which of the following expressions does this?

a. `[ c for cs in popdata.values() for c in cs ].sort()`  
b. `[ c[1] for cs in popdata.values() for c in cs ].sort()`  
c. `sorted([ c for cs in popdata.values() for c in cs ])`  
d. `sorted([ c[0] for cs in popdata.values() for c in cs ])`

<details markdown="1">
<summary>Solution</summary>

d. `sorted([ c[0] for cs in popdata.values() for c in cs ])`

</details>

### 1.5

What is the value of the following expression?

```python
[ c for c in "gummi" if c != "m" ][3]
```

a. `"m"`  
b. `3`  
c. `"i"`  
d. an error is raised

<details markdown="1">
<summary>Solution</summary>

d. an error is raised

</details>

### 1.6

In Python we can add underscores to integer literals to help us separate the digits, such that `1_000 == 1000`. However the underscores cannot occur at the beginning or end of the literal. Which regular expression below captures this pattern?

a. `r"[\d_]*"`  
b. `r"\d([\d_]*\d)?"`  
c. `r"\d[\d_]+\d"`  
d. `r"\d(\d|_)\d"`

<details markdown="1">
<summary>Solution</summary>

b. `r"\d([\d_]*\d)?"`

</details>

### 1.7

What is the value of this expression?

```python
[(y, x) for x in range(2) for y in range(x, 2)]
```

a. `[(0, 0), (1, 1), (1, 0)]`  
b. `[(0, 0), (1, 0), (1, 1)]`  
c. `[(0, 0), (1, 0)]`  
d. `[(1, 0), (1, 1)]`

<details markdown="1">
<summary>Solution</summary>

b. `[(0, 0), (1, 0), (1, 1)]`

</details>

### 1.8

What is the value of this expression?

```python
set('python') == set('typhoon')
```

a. `True`  
b. `False`  
c. an error will be raised  

<details markdown="1">
<summary>Solution</summary>

a. `True`

</details>

### 1.9

What is the type of the value of following expression?

```python
[1,2,3].append([4])
```

a. `NoneType`  
b. `list`  
c. `int`  
d. an error is raised

<details markdown="1">
<summary>Solution</summary>

a. `NoneType`

</details>

### 1.10

We have a matrix with integers, with type `list[list[int]]`.
We want to find the largest value in the matrix.
Which expression does this?

a. `max([ t for w in matrix for t in w ])`  
b. `max([ t for w in matrix for w in t ])`  
c. `max([ w for t in matrix for t in w ])`  
d. `max([ w for t in matrix for t in t ])`

<details markdown="1">
<summary>Solution</summary>

a. `max([ t for w in matrix for t in w ])`  

</details>

### 1.11

Which of the following is a correct type annotation for `popdata`?

a. `dict[str,tuple[str,int]]`  
b. `dict[str,list[tuple[str,int]]]`  
c. `dict[str,list[str,int]]`  
d. `dict[str,tuple[str|int]]`

<details markdown="1">
<summary>Solution</summary>

b. `dict[str,list[tuple[str,int]]]`

</details>

### 1.12

What is printed by the following code?

```python
import re
print(re.findall(r"o+", "The population of Gothenburg is 622,000"))
```

a. `[5, 12, 15, 19]`  
b. `['o', 'o', 'o', 'o']`  
c. `["The population of Gothenburg is 622,000"]`  
d. `["population", "of", "Gothenburg"]`  

<details markdown="1">
<summary>Solution</summary>

b. `['o', 'o', 'o', 'o']`

</details>

### 1.13

What is the value of `matches`?

```python
import re
matches = print(re.findall(r"[aeiou]{2,}", "The population of Gothenburg is 622,000"))
```

a. `None`  
b. `['io']`  
c. `['e', 'o', 'u', 'a', 'io', 'o', 'o', 'e', 'u', 'i']`  
d. `[]`  

<details markdown="1">
<summary>Solution</summary>

a. `None`

</details>

### 1.14

What is the type of the value of this expression?

```python
[popdata["Denmark"][1]][0]
```

a. `dict`  
b. `list`  
c. `tuple`  
d. `str`

<details markdown="1">
<summary>Solution</summary>

c. `tuple`

</details>

### 1.15

What is printed by following code?

```python
data = {"x": [1, 2, 3], "y": {3, 4, 3, 4}}
len_count = { key: len(values) for key, values in data.items() }
print(len_count)
```

a. `{'x': 3, 'y': 4}`  
b. `{'x': 3, 'y': 2}`  
c. `{'x': 1, 'y': 1}`  
d. an error is raised

<details markdown="1">
<summary>Solution</summary>

b. `{'x': 3, 'y': 2}`

</details>

### 1.16

From `popdata` we extract a list of all cities with their populations:

```python
cities: list[tuple[str,int]] = ...
```

We want to sort this list by population size, largest first.
Which of the following expressions will do that?

a. `sorted(cities)`  
b. `sorted(cities, reverse=True)`  
c. `sorted(cities, key=lambda t: t[1])`  
d. `sorted(cities, key=lambda t: t[1], reverse=True)`

<details markdown="1">
<summary>Solution</summary>

d. `sorted(cities, key=lambda t: t[1], reverse=True)`

</details>

### 1.17

What is the value of this expression?

```python
[max(cities, key=lambda c: c[1])[0] for cities in popdata.values()]
```

a. `['Stockholm', 'Oslo', 'Copenhagen']`  
b. `[1000000, 1100000, 1400000]`  
c. `[('Stockholm', 1000000), ('Oslo', 1100000), ('Copenhagen', 1400000)]`  
d. `['Copenhagen']`

<details markdown="1">
<summary>Solution</summary>

a. `['Stockholm', 'Oslo', 'Copenhagen']`  

</details>

### 1.18

When should one use a set instead of a list?

a. when order of elements is not important  
b. when duplicates are not allowed  
c. when speed of lookup is important  
d. all of the above

<details markdown="1">
<summary>Solution</summary>

d. all the above

</details>

### 1.19

What is the value of `x` after this code is run?

```python
def append(item, lst=[]):
    return lst.append(item)

x = []
append(1, x)
append(2)
x = append(3)
```

a. `[3]`  
b. `[1,3]`  
c. `[1,2,3]`  
d. `None`

<details markdown="1">
<summary>Solution</summary>

d. `None`

</details>

### 1.20

What kind of error does this expression raise?

```python
popdata.get("Finland", [])[4][0][0] / 0
```

a. ZeroDivisionError: division by zero  
b. AttributeError: 'dict' object has no attribute 'get'  
c. TypeError: unsupported operand type(s) for /  
d. IndexError: list index out of range

<details markdown="1">
<summary>Solution</summary>

d. IndexError: list index out of range

</details>

## Q2: Object-oriented design and testing (20p)

> Tests the understanding of object-oriented design in the context of complex data structures such as graphs.
> Also tests the ability to reason about buggy code and apply testing techniques.
>
> Format: 5 code-based questions, 4 points each.

Below is an implementation of a Tree class in Python, using an adjacency dictionary to store parent-child edges.
It assumes that all node values are unique.
Watch out! The code is incomplete and/or buggy.

```python
class Tree:
    def __init__(self, root):
        self.children = {root: set()} 

    def add_child(self, parent, child):
        if child in self.children: return
        self.children[child] = set()
        self.children[parent].add(child)

    def leaves(self):
        return { p for p,c in self.children.items() if not c }
```

### 2.1 (4p)

What is printed when running this code?

```python
t = Tree("A")
t.add_child("A", "B")
t.add_child("A", "C")
t.add_child("B", "D")
t.add_child("B", "E")

print(t.leaves())
```

<details markdown="1">
<summary>Solution</summary>

```python
{'C', 'D', 'E'}
```

</details>

### 2.2 (4p)

The current implementation of `add_child` is buggy and can raise an unexpected error.

1. Explain what the bug is.
2. Give a minimal code example which exposes the bug.
3. Provide an fixed version of the method.

<details markdown="1">
<summary>Solution</summary>

Explanation: Doesn't check that parent exists.

This code produces the bug:

```python
t = Tree("A")
t.add_child("B", "C")
```

Fixed version of method:

```python
def add_child(self, parent, child):
    if parent not in self.children: return # added line
    if child in self.children: return
    self.children[child] = set()
    self.children[parent].add(child)
```

</details>

### 2.3 (4p)

Provide two simple tests for this class, ensuring that:

1. a child cannot be added if its parent is not in the tree
2. a child cannot be added if it is already in the tree

<details markdown="1">
<summary>Solution</summary>

```python
# a child cannot be added if its parent is not in the tree
t = Tree("A")
t.add_child("B", "C")
assert t.leaves() == {"A"}

# a child cannot be added if it is already in the tree
t = Tree("A")
t.add_child("A", "B")
t.add_child("A", "C")
t.add_child("B", "C")
assert t.leaves() == {"B", "C"}
```

</details>

### 2.4 (4p)

We now want to implement a class for binary trees, where a parent can have at most two children.
Provide a complete implementation of a new `BinaryTree` class which inherits from `Tree`, overriding only what is needed.

<details markdown="1">
<summary>Solution</summary>

```python
class BinaryTree(Tree):
    def add_child(self, parent, child):
        if parent not in self.children: return
        if child in self.children: return
        if len(self.children[parent]) >= 2: return
        self.children[child] = set()
        self.children[parent].add(child)
```

</details>

### 2.5 (4p)

Design a property-based test for the `BinaryTree` class which checks that no node ever has more than two children.
The exact syntax is not important, but you must:

1. clearly describe your test data
2. show how the test data is used to construct a BinaryTree object
3. state the property in an unambiguous way

<details markdown="1">
<summary>Solution</summary>

```python
from hypothesis import given, strategies as st

stc = st.characters(min_codepoint=ord('A'), max_codepoint=ord('Z'))
@given(st.lists(st.tuples(stc, stc), min_size=1))
def test_binary_tree(tups):
    t = BinaryTree(tups[0][0])
    for p,c in tups:
        t.add_child(p,c)
    for c in t.children.values():
        assert len(c) <= 2

test_binary_tree()
```

Explanation:

1. As test data we have lists of 2-tuples, containing the letters A-Z.
2. A `BinaryTree` is initialised with first value of first tuple as root.
3. Each tuple is used in a call to `add_child` (errors are caught silently)
4. Property: for every entry in adjacency dictionary, there should never be more than 2 children.

</details>

## Q3: Typing and APIs (20p)

> Tests the ability to understand and use type annotations and library APIs.
> A fake API for a real-world task is provided, which much be used in a type-correct way.
>
> Format: 5 code-based questions, 4 points each.

Below is the API for a (fictitious) Python library for parsing and generating HTML documents.
All answers in this section should make use of this API, respecting the documented types.
You cannot assume any methods or attributes not mentioned in the API.

### Type annotation syntax

| Expression         | Explanation                                                                    |
| ------------------ | ------------------------------------------------------------------------------ |
| `x: T`             | `x` is of type `T`                                                             |
| `x: T ❘ U`         | `x` is either of type `T` or type `U`                                          |
| `x: list[T]`       | `x` is a list of items of type `T`                                             |
| `x: dict[T, U]`    | `x` is a dictionary with keys of type `T` and values of type `U`               |
| `x: tuple[T, U]`   | `x` is a tuple with first item of type `T` and second item of type `U`         |
| `x: Iterator[T]`   | `x` is an iterator over items of type `T`                                      |
| `def f(x: T) -> U` | Function `f` takes a parameter `x` of type `T` and returns a value of type `U` |

### HTML Library API

```python
class Elem:
    """An HTML element"""

    # tag of this element, e.g. 'strong'
    tag: str
    
    # Attributes of this element
    attrs: dict[str, str]
    
    # Child elements of this element can be sub-elements or text
    elems: list[Elem | str]

    # Initialisation method
    def __init__(
        self,
        tag: str,
        elems: list[Elem | str]
    )
    
    # Equality check method
    # Returns True if `other` is an Elem which is equal to `self`
    # Recurses through all child elements
    def __eq__(self, other) -> bool
    
    # Add a child element
    def add_child(self, elem: Elem | str) -> None
    
    # Add an attribute to this element
    def add_attr(self, attr_name: str, attr_value: str) -> None

class Document:
    """A complete HTML document"""

    # Optional text that comes before the root element
    preamble: str | None

    # The root element of the document tree
    root: Elem
    
    # Equality check method
    # Returns True if `other` is a Document which is equal to `self`
    # Recursively checks entire document tree
    def __eq__(self, other) -> bool

    # Render document as an HTML string
    def __str__(self) -> str

    # Return an iterator over all elements with the given tag name
    # Recurses through entire document tree
    def iter_tag(self, tag: str) -> Iterator[Elem]
    
    # Return an iterator over all elements with the given attribute
    # Recurses through entire document tree
    def iter_attr(self, attr_name: str, attr_value: str) -> Iterator[Elem]

# Read a file and parse it as a complete HTML document, including preamble
# Raises ParseError if file contents is invalid or incomplete HTML
def parse_file(filepath: str) -> Document
```

### 3.1 (4p)

Construct an `Elem` object which represents the HTML fragment below, storing it in a variable `body`. You can ignore newlines and indentation.

```html
<body>
    <p>This text is <strong>bold</strong></p>
    <p role="footer">Here is more text</p>
</body>
```

<details markdown="1">
<summary>Solution</summary>

```python
body = Elem("body", [])
body.add_child(
    Elem("p", [
        "This text is ",
        Elem("strong", ["bold"])
    ])
)
p2 = Elem("p", ["Here is more text"])
p2.add_attr("role", "footer")
body.add_child(p2)
```

</details>

### 3.2 (4p)

Implement the `__str__` method for the `Elem` class, such that calling `str(body)` will return the original HTML from the previous question. You can ignore newlines and indentation.

```python
>>> str(body)
'<body><p>This text is <strong>bold</strong></p><p role="footer">Here is more text</p></body>'
```

<details markdown="1">
<summary>Solution</summary>

```python
class Elem:
    def __str__(self) -> str:
        attrs_str = " ".join([ f"{k}=\"{v}\"" for k,v in self.attrs.items() ])
        elems_str = "".join([ str(e) for e in self.elems ])
        return f"<{self.tag} {attrs_str}>{elems_str}</{self.tag}>"
```

</details>

### 3.3 (4p)

Now we will consider a complete HTML document below, where the first line is the preamble (text which occurs outside of the document tree).
Construct a `Document` object which represents this, storing it in a variable called `doc`.
You can re-use your `body` variable from above.

```html
<!doctype html>
<html>
    <body>
        <p>This text is <strong>bold</strong></p>
        <p role="footer">Here is more text</p>
    </body>
</html>
```

<details markdown="1">
<summary>Solution</summary>

```python
doc = Document()
doc.preamble = "<!doctype html>"
doc.root = Elem("html", [body])
```

#### Alternative

```python
# assume HTML document is in a file "tmp.html"
doc = parse_file("tmp.html")
```

</details>

### 3.4 (4p)

Write a function `count_paras` which takes a path to an HTML file and returns the number of `<p>` tags in the document. For the example document above it should evaluate to 2. In case of an error, the function should return `None`.
Include type annotations in your code.

```python
>>> count_paras("document.html")
2
```

<details markdown="1">
<summary>Solution</summary>

```python
def count_paras(filepath: str) -> int | None:
    try:
        doc = parse_file(filepath)
        return len(list(doc.iter_tag("p")))
    except ParseError:
        return None
```

</details>

### 3.5 (4p)

Given that our `Elem` class implements the equality-check method, we observe the following:

```python
>>> Elem("p") == Elem("p")
True
>>> Elem("p") == Elem("strong")
False
```

What would you expect the value of the following two expressions to be? Explain your answer.

```python
>>> Elem("p") is Elem("p")
>>> Elem("p") is Elem("strong")
```

<details markdown="1">
<summary>Solution</summary>

Both are False, because `is` checks that they are the same object in memory (identity), which they are not.

</details>
