from classapp import views
from django.urls import path

urlpatterns = [
    # path('',views.Message.as_view()),
    # path('index',views.Index.as_view(),name='index'),
    path('',views.AllCompanies.as_view()),
    path('<int:pk>/',views.CompanyDetails.as_view(), name='company_details'),
    path('product/<int:pk>/',views.ProductDetails.as_view(), name = 'product_details')
]
