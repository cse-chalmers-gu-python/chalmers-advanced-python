"""
We have this data:
"""

shopping_list = {
    "fruit": [
        "apples",
        "bananas",
        "grapes",
    ],
    "dairy": [
        "milk",
        "butter",
    ]
}


"""
We want to produce this HTML (see `shopping_list.html`):

<ul>
    <li>
        <strong>fruit</strong>
        <ol>
            <li>apples</li>
            <li>bananas</li>
            <li>grapes</li>
        </ol>
    </li>
    <li>
        <strong>dairy</strong>
        <ol>
            <li>milk</li>
            <li>butter</li>
        </ol>
    </li>
</ul>
"""

from generate_html_2 import Node

outer_list = Node('ul')
for k,v in shopping_list.items():
    list_item = Node('li', [
        Node('strong', [k]),
    ])
    outer_list.add_child(list_item)

    inner_list = Node('ol')
    for item in v:
        inner_list.add_child(Node('li', [item]))
    list_item.add_child(inner_list)
print(outer_list.render())
