# This file defines the URL patterns for the convertidor app. 
# It includes a single URL pattern that maps the root URL of the app to the `convertidor_view` function in the views module.
# The name 'convertidor' is used to refer to this URL pattern in templates and other parts of the application.
from django.urls import path
from . import views

urlpatterns = [
    path('', views.convertidor_view, name='convertidor'),
]