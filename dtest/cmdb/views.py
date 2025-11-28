from multiprocessing import reducer
from django.shortcuts import render, HttpResponse, redirect
from django.views.decorators.http import require_POST
import json
from django.views.decorators.csrf import csrf_exempt
from .models import Host
from .form import HostForm

# Create your views here.
def index(request):
    hosts = Host.objects.all()
    
    return render(request, "main.html", {"host_list": hosts})  

def add(request):
    if request.method == "POST":
        form = HostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostForm()
    return render(request, 'add.html', {'form': form})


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

@require_POST
def delete(request, pk):
    host = Host.objects.get(pk=pk)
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
                   
    