from django.contrib.auth import login,logout
from django.db import transaction
from django.shortcuts import redirect, render
from userprofile_app import forms
from django.contrib.auth.decorators import login_required


def register(request):
    registered = False
    if request.method == 'POST':
        user_form = forms.UserRegistrationForm(request.POST)
        profile_form = forms.UserProfileForm(request.POST)

        user_valid = user_form.is_valid()
        profile_valid = profile_form.is_valid()

        if user_valid and profile_valid:
            
            print("Both forms validation is successful")
            with transaction.atomic():
            
                user = user_form.save()
                profile = profile_form.save(commit=False)
                profile.user = user
                profile.save()
                
            registered = True
            user_form = forms.UserRegistrationForm()
            profile_form = forms.UserProfileForm()
            
            print(f'Username: {user.username}')
            print(f'Password: {user.password}')
            print(f'First Name: {user.first_name}')
            print(f'Last Name: {user.last_name}')
            print(f'Email: {user.email}')
            
            print(f'Age: {profile.age}')
            print(f'Gender: {profile.gender}')
            print(f'Adress: {profile.adress}')
            print(f'Phone Number: {profile.phone_no}')
            print(f'DOB: {profile.dob}')
            return redirect('login')
        else:
            print("Form validation failed:")
            if not user_valid:
                print("User form errors:", {k: list(v) for k, v in user_form.errors.items()})
            if not profile_valid:
                print("Profile form errors:", {k: list(v) for k, v in profile_form.errors.items()})
            
    else:
        user_form = forms.UserRegistrationForm()
        profile_form = forms.UserProfileForm()

    return render(
        request,
        'register.html',
        {
            'userform': user_form,
            'profileform': profile_form,
            'registered': registered,
        },
    )


def login_view(request):
    if request.method == 'POST':

        login_form = forms.UserLoginForm(request, data=request.POST)

        if login_form.is_valid():

            user = login_form.get_user()

            login(request, user)

            print('Login Successful')
            print('Username: ',user.username)

            return redirect("home")

    else:
        login_form = forms.UserLoginForm()

    return render(request,'login.html',{'login_form':login_form})


@login_required
def home(request):
    return render(request, 'home.html')

def logout_page(request):
    logout(request)
    return redirect('login')

def profile_view(request):
    return render(request,'profile.html')