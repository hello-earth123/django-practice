from django.shortcuts import render

# Create your views here.
# view의 index 함수 역할
# 'todos/'로 요청이 오면, 
def index(request):
    return render(request, 'todos/index.html')