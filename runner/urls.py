from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('run/', views.run_api,name='run_api'),
    path('about/', views.about,name='about'),
    path("lesson/<int:id>/", views.conten, name="lesson_detail"),
    path('instruction/', views.instruction, name='instruction'),

]


