from multiprocessing import reducer
from django.shortcuts import render, HttpResponse, redirect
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