from django.urls import path
from . import views

app_name = 'settings'

urlpatterns = [
    path('', views.SectionListView.as_view(), name='index'),
    path('dashboard/', views.SectionListView.as_view(), name='dashboard'),
    path('/<slug:section_slug>/', views.edit_section, name='edit_section'),
]
