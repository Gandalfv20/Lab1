from django.urls import path
from . import views

urlpatterns = [
    path("hello/<str:name>/", views.hello, name="hello"),
    path("hello_template/<str:name>/", views.hello_template, name="hello_template"),
    path('time/', views.current_time, name='current_time'),

]
