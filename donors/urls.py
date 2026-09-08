from django.urls import path

from . import views


urlpatterns = [

    path(
        'profile/',
        views.donor_profile,
        name='donor_profile'
    ),

    path(
        'search/',
        views.donor_search,
        name='donor_search'
    ),

]