from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('post/<slug:slug>/', views.post, name='post'),
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
    path('postlist/', views.postlist, name='postlist'),
    path('allposts/', views.allposts, name='allposts'),
    path('tags/', views.tags_list, name='tags_list'),
]