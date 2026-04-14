from django.urls import path
from . import views

urlpatterns = [
    # Pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('programs/', views.programs, name='programs'),
    path('pricing/', views.pricing, name='pricing'),
    path('gym/', views.gym, name='gym'),

    # Auth (NEW)
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('join/', views.join, name='join'),
    path('payment/', views.payment, name='payment'),
]