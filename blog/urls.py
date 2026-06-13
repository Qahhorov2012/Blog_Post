from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register),
    path('login/', views.login_view),
    path('logout/', views.logout_view),
    path('create/', views.create_post),
    path('post/<int:pk>/', views.detail, name='detail'),
    path('delete/<int:pk>/', views.delete_post),
    path('update/<int:pk>/', views.update_post),
]