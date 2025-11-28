from django.contrib import admin
from django.urls import path , include
from cmdb import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path("collect/", views.collect, name="collect"),
    path("", views.index, name="index"),
    path("", include("cmdb.urls")),
]
