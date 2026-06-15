from django.urls import path

from TMApp import views

urlpatterns = [
    path('',views.index,name='index'),
    path('registration',views.UserRegistration,name='registration'),
    path('login_view',views.login_view,name='login_view'),
    path('logout_view', views.logout_view, name='logout_view'),
    path('user_dashboard',views.user_dashboard,name='user_dashboard'),
    path('admin_dashboard',views.admin_dashboard,name='admin_dashboard'),
    path('create_task',views.create_task,name='create_task'),
    path('view_task', views.view_task, name='view_task'),
    path('view_details/<int:id>/', views.view_details, name='view_details'),
    path('update_task/<int:id>/', views.update_task, name='update_task'),
    path('delete_task/<int:id>/', views.delete_task, name='delete_task'),
    path('update_status/<int:id>/', views.update_status, name='update_status'),
    path('admin_view_task', views.admin_view_task, name='admin_view_task'),


]