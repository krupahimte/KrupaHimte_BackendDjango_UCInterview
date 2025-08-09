import requests
from django.shortcuts import render, get_object_or_404
from .models import Ct
from django.db.models import Count
def sc(request):
    query = request.GET.get('query')
    cocktails = []
    top_searches = Ct.objects.order_by('-count')[:5]  # Top 5

    if query:
        # Save or update search count
        obj, created = Ct.objects.get_or_create(query=query)
        obj.count += 1
        obj.save()

        # --- Multiple ingredients logic (simple) ---
        if ',' in query:
            ingredients = [i.strip() for i in query.split(',')]
            result_sets = []

            # Get cocktails for each ingredient separately
            for ingredient in ingredients:
                url = f"https://www.thecocktaildb.com/api/json/v1/1/filter.php?i={ingredient}"
                response = requests.get(url)
                data = response.json()
                if data["drinks"]:
                    result_sets.append(set(d["idDrink"] for d in data["drinks"]))

            # Find common cocktails containing ALL ingredients
            if result_sets:
                common_ids = set.intersection(*result_sets)
                for drink_id in common_ids:
                    url = f'https://www.thecocktaildb.com/api/json/v1/1/lookup.php?i={drink_id}'
                    response = requests.get(url)
                    data = response.json()
                    if data["drinks"]:
                        cocktails.append(data["drinks"][0])
        else:
            # Normal name-based search
            url = f'https://www.thecocktaildb.com/api/json/v1/1/search.php?s={query}'
            response = requests.get(url)
            data = response.json()
            if data["drinks"]:
                cocktails = data["drinks"]


    return render(request, 'cocktails/search.html', {
        'cocktails': cocktails,
         'top_searches': top_searches })

def cd(request, cocktail_id):
    url = f'https://www.thecocktaildb.com/api/json/v1/1/lookup.php?i={cocktail_id}'
    response = requests.get(url)
    data = response.json()
    cocktail = data["drinks"][0] if data["drinks"] else None

    # Top 3 ingredients
    if cocktail:
        ingredients = []
        for i in range(1, 16):  # 1 to 3
            ingredient = cocktail.get(f"strIngredient{i}")
            if ingredient:
                ingredients.append(ingredient)
        ingredients = ingredients[:3]
    else:
        ingredients = []

    return render(request, "cocktails/detail.html", {
        "cocktail": cocktail,
        "ingredients":ingredients
    })




