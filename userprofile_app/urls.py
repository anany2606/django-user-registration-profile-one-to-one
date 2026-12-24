from django.urls import path
from userprofile_app import views

urlpatterns = [
    path('', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/',views.logout_page,name='logout'),
    path('profile/',views.profile_view,name='profile')
]