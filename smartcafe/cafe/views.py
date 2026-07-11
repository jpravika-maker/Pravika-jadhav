from django.shortcuts import render,redirect



def home(request):

    return render(request,'home.html')



def menu(request):

    return render(request,'menu.html')



def add_to_cart(request):

    if request.method=="POST":


        cart={}


        for item,qty in request.POST.items():

            if item != "csrfmiddlewaretoken":

                if int(qty)>0:

                    cart[item]=qty



        request.session['cart']=cart



    return redirect('cart')




def cart(request):


    cart=request.session.get('cart',{})


    return render(
        request,
        'cart.html',
        {'cart':cart}
    )

def order(request):

    cart = request.session.get('cart', [])

    return render(request, 'order.html', {
        'cart': cart
    })
def qr_page(request):
    return render(request,'qr.html')
def confirm_order(request):

    # clear cart after order
    request.session['cart'] = []

    return render(request, 'confirm.html')