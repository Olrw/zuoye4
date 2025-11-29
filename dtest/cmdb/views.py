from multiprocessing import reducer
from django.shortcuts import render, HttpResponse, redirect
from django.views.decorators.http import require_POST
import json
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Host
from .form import HostForm

# Create your views here.
@login_required(login_url='login')
def index(request):
    hosts = Host.objects.all()
    
    return render(request, "main.html", {"host_list": hosts})  

@login_required(login_url='login')
def add(request):
    if request.method == "POST":
        form = HostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm()
    return render(request, 'add.html', {'form': form})


@login_required(login_url='login')
def edit(request, pk):
    host = Host.objects.get(pk=pk)
    if request.method == "POST":
        form = HostForm(request.POST, instance=host)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm(instance=host)
    return render(request, 'edit.html', {'form': form,'host':host})

@login_required(login_url='login')
@require_POST
def delete(request, pk):
    try:
        host = Host.objects.get(pk=pk)
    except Host.DoesNotExist:
        return redirect('index')
    host.delete()
    return redirect('index')


@csrf_exempt
def collect (request):
    '''
    资产采集接口
    ：param request: 请求对象
    字典格式为：
    {
        "hostname": "host1",
        "ip": "192.168.1.1",
        "cpu": "Intel Xeon E5-2630",
        "mem": "32GB",
        "disk": "1TB SSD",
        "desc": "web server"
    }
    :return:
    '''
    asset_info= json.loads(request.body)
    print("客户端上传字典:",asset_info)
    if request.method == "POST":
        hostname = asset_info.get("hostname")
        ip = asset_info.get("ip")
        cpu = asset_info.get("cpu")
        mem = asset_info.get("mem")
        disk = asset_info.get("disk")             
        desc = asset_info.get("desc")
        try:
            host = Host.objects.get(hostname=hostname)
        except Host.DoesNotExist:
            host = Host()   
        host.hostname = hostname
        host.ip = ip
        host.cpu = cpu
        host.mem = mem
        host.disk = disk
        host.desc = desc
        host.save()
    return HttpResponse("SUCCESS")
                   
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            next_url = request.POST.get('next') or reverse('index')
            return redirect(next_url)
        return render(request, 'login.html', {'error': '用户名或密码错误'})
    next_url = request.GET.get('next', '')
    return render(request, 'login.html', {'next': next_url})

def logout_view(request):
    auth_logout(request)
    return redirect('login')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        if not username or not password or password != password2:
            return render(request, 'register.html', {'error': '注册信息不合法'})
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': '用户名已存在'})
        user = User.objects.create_user(username=username, password=password)
        auth_login(request, user)
        return redirect('index')
    return render(request, 'register.html')
    
