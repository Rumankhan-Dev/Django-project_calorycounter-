from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *


def registerPage(request):
    form = RegisterForm()

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            return redirect('login')

    context = {
        'form': form
    }

    return render(request,'register.html',context)

def loginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

           
            profile = ProfileModel.objects.filter(user=user).first()

            if profile:
                return redirect('dashboard')
            else:
                return redirect('profile')

    return render(request,'login.html')


@login_required(login_url='login')
def profilePage(request):
    profile = ProfileModel.objects.filter(user=request.user).first()

    if request.method == "POST":
        form = ProfileModelForm(request.POST,instance=profile)

        if form.is_valid():
            profile_data = form.save(commit=False)
            profile_data.user = request.user
           
            if profile_data.gender == "Male":
                bmr = (66.47+ (13.75 * profile_data.weight)+ (5.003 * profile_data.height)- (6.755 * profile_data.age))
            else:
                bmr = (655.1+ (9.563 * profile_data.weight)+ (1.850 * profile_data.height)- (4.676 * profile_data.age))

            profile_data.required_calories = bmr
            profile_data.save()

            return redirect('dashboard')

    else:
        form = ProfileModelForm(instance=profile)
    context = {
        'form': form
    }
    return render(request,'profile.html',context)

@login_required(login_url='login')
def dashboard(request):
    profile = ProfileModel.objects.filter(user=request.user).first()
    calories = DailyCalories.objects.filter(user=request.user)

    total_consumed = sum(
        item.calorie_consumed
        for item in calories)
    required_calories = 0

    if profile:
        required_calories = (profile.required_calories)

    if request.method == "POST":
        form = DailyCaloriesForm(request.POST)
        if form.is_valid():
            calorie = form.save(commit=False)
            calorie.user = request.user
            calorie.save()

            return redirect('dashboard')

    else:
        form = DailyCaloriesForm()

    context = {
        'profile': profile,
        'calories': calories,
        'total_consumed': total_consumed,
        'required_calories': required_calories,
        'form': form,
    }

    return render(request,'dashboard.html',context)


def logoutUser(request):
    logout(request)
    return redirect('login')