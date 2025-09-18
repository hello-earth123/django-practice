"""
URL configuration for todo_list_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from todos import views # todos 앱의 views 함수들을 전부 가져온다.

# Django 로컬 서버의 기본 주소 : 127.0.0.1:8000
# 요청 url: http://127.0.0.1:8000/todos/

urlpatterns = [
    path('admin/', admin.site.urls),
    path('todos/', views.index), # todos/ 경로로 요청이 오면 index 함수를 실행하겠다.
]
