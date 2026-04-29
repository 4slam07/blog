from django.shortcuts import render,redirect

# Create your views here.
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def register(request):
    """Register a new user."""

    if request.method == 'POST':
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()

            # Log the user in automatically
            login(request, new_user)

            return redirect('blogs:home')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})

