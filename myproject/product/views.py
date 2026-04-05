from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from product.models import Product
# Create your views here.


def  product(request):
    return HttpResponse("<h1> hii my name is abhi roy </h1>")

def home(request):
    products=Product.objects.all()
    query = request.GET.get('q')   # get search input
    if query:
        products = Product.objects.filter(product_name__icontains=query)
    
    sort=request.GET.get('sort')
    if sort == "low_to_high":
        products = products.order_by('product_price')
    elif sort == "high_to_low":
        products = products.order_by('-product_price')

    if request.method == "POST":
        product_name = request.POST.get("product_name")
        product_price = request.POST.get("product_price")

        Product.objects.create(
            product_name=product_name,
            product_price=product_price
        )

        return redirect('home')   # ❗ fix: add return

    return render(request, 'index.html', {"products": products})

    
def delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        product.delete()
        return redirect('home')

    return redirect('home')

def update_item(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        name = request.POST.get("product_name")
        price = request.POST.get("product_price")

        if name:
            product.product_name = name
            product.product_price = price
            product.save()
            return redirect('home')

    return render(request, 'update_item.html', {"product": product})




        