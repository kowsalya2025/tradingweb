from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path("profile/", views.profile_view, name="profile"),
    path('partner/', views.partner_registration_view, name='partner'),
    path('blog/', views.blog_view, name='blog'),
     path("login/", views.login_view, name="login"),
      path("register/", views.register_view, name="register"),
     path("blog/<str:category>/", views.blog_view, name="blog_category")
    # other URLs...
]