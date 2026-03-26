from django.urls import path
from . import views

# Yahan par humne saari URLs ko views ke sath connect kia ha
urlpatterns = [
    # Jab user /notes/ par jayega toh usay saare notes nazar ayenge
    path('', views.note_list, name='note_list'),
    
    # ye link naya note bnany ke liye ha
    path('new/', views.note_create, name='note_create'),
    
    #ye link kisi note ko edit krna ke kiye ha
    path('<int:id>/edit/', views.note_edit, name='note_edit'),
    
    # ye link note ko delete krna ke liye ha
    path('<int:id>/delete/', views.note_delete, name='note_delete'),
]