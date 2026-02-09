from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("register/", views.register, name="register"),
    path("my-login", views.my_login, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.my_logout, name="logout"),
    path("craete-record", views.create_record, name="craeterecord"),
    path("view/<int:record_id>/", views.view_record, name="view_record"),
    path('update/<int:record_id>/', views.update_record, name='updaterecord'),
    path('delete/<int:record_id>/', views.delete_record, name='deleterecord'),
    path('search/', views.search, name='search'),
]
