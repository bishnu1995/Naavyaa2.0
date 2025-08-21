from django.shortcuts import render
from django.http import HttpResponse
from store import models as store_models
# Create your views here.


def index(request):
    # store_models.Product - References a Django model class called Product from the store_models module
    # .objects - This is Django's default model manager that provides database query methods
    # .filter(status="Published") - Applies a WHERE clause to only return records where the status field matches "Published"
    # .get is used for single record retrieval, while .filter is used for multiple records
    products = store_models.Product.objects.filter(status="Published")
    print (products)
    # Render the 'index.html' template with the products context
    # {'products': products} → This is the context dictionary that will be passed to the HTML template
    # We are sayig that the template should have access to a variable named 'products' which contains the filtered product records
    return render (request, 'store/index.html', {'products': products}) 