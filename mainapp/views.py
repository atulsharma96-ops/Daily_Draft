from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from .forms import *
from django.db.models import Q
from django.conf import settings
# Create your views here.

# home page views
def index(request):
    blogs = DailyDraft.objects.order_by('-published_at')[:4]
    api_key = settings.API_KEY
    print(api_key)
    return render(request, 'index.html', {'blogs':blogs})
    
# login page views
def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            loginuser = LoginInfo.objects.get(username=username, password=password)
            if loginuser:
                request.session['adminid'] = loginuser.username
                messages.success(
                request,
                "Logged in SuccessFully"
                )
                return redirect('dashadmin')
        except LoginInfo.DoesNotExist:
                messages.error(
                request,
                "Invalid username or password"
                )
        return redirect('login')
    return render(request, 'login.html')
# admin dash views
def dash_admin(request):
    if not 'adminid' in request.session:
        messages.error(
            request, 
            "Login First"
        )
        return redirect('login')
    context = {
    'total_blogs': DailyDraft.objects.count(),
    }
    return render(request, 'dashadmin.html', context)
# admin add views
def add_admin(request):
    if not 'adminid' in request.session:
        messages.error(
            request, 
            "Login First"
        )
        return redirect('login')
    form = BlogForm()
    if request.method == "POST":
        data = BlogForm(request.POST, request.FILES)
        if data.is_valid():
            data.save()
            messages.success(
                request,
                "Blog Added cuccessfully"
            )
            return redirect('showadmin')
    return render(request, 'addadmin.html', {'form':form})    
# admin list show views 
def show_admin(request):
    if not 'adminid' in request.session:
        messages.error(
            request, 
            "Login First"
        )
        return redirect('login')
    alldata = DailyDraft.objects.all()
    query = request.GET.get('query')
    if query:
        alldata = DailyDraft.objects.filter(Q(title__icontains=query))
    return render(request, 'showadmin.html', {'alldata':alldata})
# admib view views
def view_admin(request, id):
    if not 'adminid' in request.session:
        messages.error(
            request, 
            "Login First"
        )
        return redirect('login')
    data = DailyDraft.objects.get(id=id)
    
    return render(request, 'viewadmin.html', {'data':data})
# admin update views
def edit_admin(request, id):
    if not 'adminid' in request.session:
        messages.error(
            request, 
            "Login First"
        )
        return redirect('login')
    data = DailyDraft.objects.get(id=id)
    form = BlogForm(instance=data)
    if request.method == "POST":
        data = BlogForm(request.POST, request.FILES, instance=data)
        if data.is_valid():
            data.save()
            messages.success(
                request,
                'Updated successfully'
            )
            return redirect('showadmin')
    return render(request, 'editadmin.html', {'form':form})
# delete admin
def del_admin(request, id):
    if not 'adminid' in request.session:
        messages.error(
            request, 
            "Login First"
        )
        return redirect('login') 
    data = DailyDraft.objects.get(id=id)
    data.delete()
    messages.success(
        request,
        "Deleted Successfully"
    )
    return redirect('showadmin')
# logout view
def logout_admin(request):
    if 'adminid' in request.session:
        del request.session['adminid']
        messages.success(
            request,
            'Log out Successfully',
            
        )
        return redirect('login')
    return redirect('login')

# user all blog view
def all_blog(request):
    alldata = DailyDraft.objects.all().order_by('-published_at')
    return render(request, 'viewall.html', {'alldata':alldata})

# one blog view

def one_blog(request, id):
    data = DailyDraft.objects.get(id=id)
    return render(request, 'viewone.html', {'data':data})

# aboutus
def about(request):
    return render(request, 'about.html')