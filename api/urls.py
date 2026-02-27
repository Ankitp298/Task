from api import views
from django.urls import  path

urlpatterns = [
   path('blogs/',views.BlogListCreateAPI.as_view(),name="blog-api"),
   path("login/", views.APILoginView.as_view(), name="api-login"),
   path("logout/", views.APILogoutView.as_view(), name="api-login"),
]
