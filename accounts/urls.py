from accounts import views
from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path("profile/", views.profile_view, name="profile"),
    path("update_profile/", views.update_profile, name="update_profile"),
    path("delete_profile/", views.delete_profile, name="delete_profile"),



    path("password_reset/", 
         auth_views.PasswordResetView.as_view(template_name="accounts/password_reset.html"), 
         name="password_reset"),
    path("password_reset/done/", 
         auth_views.PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"), 
         name="password_reset_done"),
    path("reset/<uidb64>/<token>/", 
         auth_views.PasswordResetConfirmView.as_view(template_name="accounts/password_reset_confirm.html"), 
         name="password_reset_confirm"),
    path("reset/done/", 
         auth_views.PasswordResetCompleteView.as_view(template_name="accounts/password_reset_complete.html"), 
         name="password_reset_complete"),

]
