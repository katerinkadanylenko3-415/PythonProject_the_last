from django.urls import path
from .views import *

urlpatterns = [
    path('', index_view, name='index'),
    path('blog/', blog_view, name='blog'),
    path('archives/', archives_view, name='archives'),
    path('page/', page_view, name='page'),
    path('single/', single_view, name='single'),
    path('demo/', demo_view, name='demo'),
]