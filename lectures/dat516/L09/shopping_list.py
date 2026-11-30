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

