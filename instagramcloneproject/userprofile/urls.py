from django.urls import path
from .views import view_own_profile, edit_profile


urlpatterns=[
    path('viewprofile/',view_own_profile,name='viewprofile'),
    path('editprofile/<int:pk>',edit_profile,name='editingprofile')
]