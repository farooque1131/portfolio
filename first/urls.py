from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

from .form import LoginForm

urlpatterns = [
    path('home/', views.home, name="home"),

    path('home/<int:id>/', views.page, name="page"),
    
    path('form/',views.Myform, name= "form"),

    path('all-data/',views.alldata, name='all-data'),

    path('update/<int:id>',views.update, name="update"),
    
    path('delete/<int:id>', views.delete_data, name='delete'),

    path('creatation/',views.createPost, name='creation'),
    # in new python version to access loginveiw and logoutview the method should be POST, authenticated(already logedin) user will redirect to home
    path('login/', LoginView.as_view(template_name="first/login.html", authentication_form=LoginForm, redirect_authenticated_user=True), name='login'),
    path('logout/', views.aut_logot, name='logout'),
    #path('logout/', LogoutView.as_view(), name='logout')
    path('tags/<int:id>/', views.page_tags, name='tags'),
    path('search/',views.search, name="search"),

]


 