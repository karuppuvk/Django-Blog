from django.contrib import admin
from django.urls import path
from  . import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name='index'),
    path('blog_details/<int:id>',views.blog_details,name='blog_details'),
    path('add_blog/', views.add_blog, name='add_blog'),
    path('update/<int:id>/', views.update_blog, name='update_blog'),
    path('delete/<int:id>/', views.delete_blog, name='delete_blog'),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]