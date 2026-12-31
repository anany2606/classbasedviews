from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import View,TemplateView,ListView,DetailView
from classapp import models

# Create your views here.

# class Message(View):        # mandatory to import the view into the class based views. { It converts the normal python class into the class based view }
#     def get(self, request):
#         return HttpResponse('Hello Django')

# class Index(TemplateView):
#     template_name = 'index.html'
    
class AllCompanies(ListView):   #to get all the company list
    model = models.Company
    context_object_name = 'MyCompanyList'

    # ListView retreives the company list from Company Model and stores in a default variable called as object_list, but we can change it by using a context_object_name.
    
    #! Even though we have not rendered any html page to the browser, still html pages will be displayed in the browser, because ListView always defaultly searches for the html page, for example as company_list and it executes the html page in the browser.
    
    # it acts like a indirect abstraction process
    
class CompanyDetails(DetailView):   #to get all the company details
    model = models.Company
    context_object_name = 'MyCompanyDetails'
    
    #! Even though we have not rendered any html page to the browser, still html pages will be displayed in the browser, because ListView always defaultly searches for the html page, for example as company_detail and it executes the html page in the browser.
    
    
class ProductDetails(ListView):
    model = models.Product
    context_object_name = 'MyProductDetails'
    template_name = 'classapp/product_detail.html'
    
    def get_queryset(self):
        c_id = self.kwargs['pk']
        return models.Product.objects.filter(company_id = c_id)
    
    # as soon as we connect 2 tables using th foreign key with the company name, it will assign a primary key field with name company_field
# class ProductDetails(DetailView):
#     model = models.Product
#     context_object_name = 'ProductDetails'