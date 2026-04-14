from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# ------------------ PAGES ------------------

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def programs(request):
    return render(request, 'programs.html')

def pricing(request):
    return render(request, 'pricing.html')

def gym(request):
    return render(request, 'gym-tour.html')


# ------------------ AUTH SYSTEM ------------------

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')

from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')
def join(request):
    return render(request, 'join.html')

from django.shortcuts import render, redirect
from .models import Membership

def join(request):
    if request.method == 'POST':
        plan = request.POST.get('plan')
        duration = request.POST.get('duration')

        # store temporarily in session
        request.session['plan'] = plan
        request.session['duration'] = duration

        return redirect('payment')

    return render(request, 'join.html')

def dashboard(request):
    membership = None
    try:
        membership = Membership.objects.get(user=request.user)
    except:
        pass

    return render(request, 'dashboard.html', {'membership': membership})

from .models import Membership

def payment(request):
    plan = request.session.get('plan')
    duration = request.session.get('duration')

    # 🔥 BASE PRICES
    price_map = {
        'Basic': 999,
        'Pro': 1999,
        'Elite': 2999,
    }

    # 🔥 DURATION MULTIPLIER
    duration_map = {
        '1 Month': 1,
        '3 Months': 3,
        '6 Months': 6,
    }

    base_price = price_map.get(plan, 0)
    multiplier = duration_map.get(duration, 1)

    price = base_price * multiplier

    # 🔥 DISCOUNT LOGIC (FIXED POSITION)
    if duration == '6 Months':
        price = int(price * 0.9)  # 10% discount

    if request.method == 'POST':
        Membership.objects.update_or_create(
            user=request.user,
            defaults={
                'plan': plan,
                'duration': duration
            }
        )
        return redirect('dashboard')

    return render(request, 'payment.html', {
        'plan': plan,
        'duration': duration,
        'price': price
    })

    # price = price_map.get(plan, 0)

    # if request.method == 'POST':
    #     Membership.objects.update_or_create(
    #         user=request.user,
    #         defaults={
    #             'plan': plan,
    #             'duration': duration
    #         }
    #     )
    #     return redirect('dashboard')

    # return render(request, 'payment.html', {
    #     'plan': plan,
    #     'duration': duration,
    #     'price': price
    # })