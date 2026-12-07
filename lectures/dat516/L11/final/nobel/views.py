from django.shortcuts import render
from .forms import SearchForm
from .models import Person

# View handler for `/nobel`
# Renders index page, containing a form
def index(request):
    form = SearchForm()
    return render(
        request,
        "nobel/index.html", # path to template file
        {"form": form}      # data available to template
    )

# View handler for `/nobel/search?query=...`
# Gets input from query string in URL
# Runs query on model
# Renders results page, containing query results
def search(request):
    q = request.GET.get("query")
    results = Person.objects.filter(name=q)
    return render(
        request,
        "nobel/results.html",
        {"results": results, "original_query": q} 
    )
