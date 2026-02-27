from blog import views
from django.urls import  path

urlpatterns = [
    path('',views.home,name ='home'),
    path('createblog/',views.create_blog,name='create_blog'),
    path('updateblog/<int:id>/',views.update_blog,name='update_blog'),
    path('viewblog/<int:id>/',views.view_blog,name='view_blog'),
    path('deleteblog/<int:id>/',views.delete_blog,name='delete_blog'),
]
