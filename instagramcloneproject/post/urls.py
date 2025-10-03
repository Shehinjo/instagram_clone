from django.urls import path
from .views import create_post, view, delete_post


urlpattens=[
    path('createpost/',create_post,name='creating_post'),
    path('view/',view,name='view'),
    path('deletepost/',delete_post,name='deleting_post')
]