
from django.contrib import admin
from django.urls import path
from my_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('addition/<int:num1>/<int:num2>/',addition_view,name='addition'),
    path('areaOfCircle/<int:radius>/',areaOfCircle_view,name='areaOfCircle'),
    path('subtraction/<int:num1>/<int:num2>/',subtraction_view,name='subtraction'),
    path('multiplication/<int:num1>/<int:num2>/',multiplication_view,name='multiplication'),
    path('division/<int:num1>/<int:num2>/',division_view,name='division'),
    path('palindrome/<str:word>/',palindrome_view,name='palindrome'),
]
