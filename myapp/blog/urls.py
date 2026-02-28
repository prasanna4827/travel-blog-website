from django.urls import path
from .views import index, about, contact, blog_list
from . import views 

urlpatterns = [
    path("", index, name="index"),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    path("blog/", views.blog_list, name="blog"),
    path("blog/", views.blog_list, name="blog_list"),
    path('blog/<int:id>/', views.blog_detail, name='blog_detail'),
    # blog/urls.py
    path('signup/', views.signup_view, name='signup'),

    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    # AJAX endpoints
    path('ajax/check-username/', views.check_username, name='check_username'),
   

    

]
