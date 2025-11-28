from multiprocessing import reducer
from django.shortcuts import render, HttpResponse, redirect
from django.views.decorators.http import require_POST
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
