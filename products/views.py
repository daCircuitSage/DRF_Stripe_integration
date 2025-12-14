from django.shortcuts import render, get_object_or_404
from django.conf import settings
from rest_framework import status
from rest_framework.response import Response
from django.views import View
import stripe
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer

stripe.api_key = settings.STRIPE_SECRET_KEY


@api_view(['GET'])
def product_list(request):
    product_all = Product.objects.all()
    serializer = ProductSerializer(product_all, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def product_single(request,pk):
    product = get_object_or_404(Product, id=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_checkout_session(request,pk):
    product = get_object_or_404(Product, id=pk)

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[
            {
                'price_data':{
                    'currency':'usd',
                    'unit_amount':int(product.price*100),
                    'product_data':{
                        'name':product.name
                    }
                },
                'quantity':1
            }
        ],
        mode='payment',
        success_url='http://localhost:3000/success/',
        cancel_url='http://localhost:3000/cancel/',

    )
    
    order = Order.objects.create(
        user=request.user,
        product=product,
        amount=int(product.price*100),
        currency='usd',
        stripe_checkout_session_id=checkout_session.id,
        is_paid = False
    )

    return Response(
        {
            'checkout_url':checkout_session.url,
            'order_id':order.id
        }, 
        status=status.HTTP_200_OK
    )



