from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import User

def home(request):
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})

def add_user(request):
    if request.method == 'POST':
        User.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            age=request.POST['age']
        )
    return redirect('/')

def edit_user(request, id):
    user = get_object_or_404(User, id=id)
    if request.method == 'POST':
        user.name = request.POST['name']
        user.email = request.POST['email']
        user.age = request.POST['age']
        user.save()
        return redirect('/')
    return render(request, 'edit.html', {'user': user})

def delete_user(request, id):
    get_object_or_404(User, id=id).delete()
    return redirect('/')

# API
def api_users(request):
    data = list(User.objects.values())
    return JsonResponse(data, safe=False)
