from django.urls import path
from . import views
from .admin_views import custom_admin_index

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('downline/', views.downline_tree, name='downline_tree'),
    path('downline/<int:user_id>/', views.downline_tree, name='downline_tree_user'),
    path('admin-dashboard/', custom_admin_index, name='custom_admin_index'),
]