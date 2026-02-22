from django.shortcuts import render,redirect
from users.forms import LoginForm, RegistrationForm
from django.contrib.auth import authenticate,login
# Create your views here.
def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('users:register_complete')
    else:
        form = RegistrationForm()

    return render(request, 'users/register.html', {'form': form})

def registration_complete(request):
    return render(request,'users/success.html')


def login_view(request):
    error_message = None
    if request.method == 'POST':
        form  = LoginForm(request.POST)
        if form.is_valid():
            form = form.cleaned_data
            user = authenticate(request,username=form['username'],password=form['password'])
            if user is not None:
                login(request,user)
                return redirect('core:tasks')
            else:
                error_message="Invalid attempts"
    else:
        form = LoginForm()
    return render(request,'users/login.html',{
        'form':form,
        'error_message':error_message
    })
            
