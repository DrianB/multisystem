from django.urls import path
from .views import ProductListAPIView, ProductDetailAPIView

urlpatterns = [
    path(
        'api/products/',
        ProductListAPIView.as_view(),
        name='product-list'
    ),

    path(
        'api/products/<int:pk>/',
        ProductDetailAPIView.as_view(),
        name='product-detail'
    ),
]