from django.shortcuts import render
from .forms import PingForm
import subprocess

# Create your views here.
def index(req) :
    result = None
    if req.method == "POST" :
        form = PingForm(req.POST)
        if form.is_valid() :
            addr = form.cleaned_data['addr']
            result = subprocess.run(f'ping -c 5 {addr}', text=True, capture_output=True, shell=True)
            result = result.stdout

    else :
        form = PingForm()
    return render(req, 'code_index.html', {
        'form': form,
        'result': result,
    })

def secure(req) :
    result = None
    if req.method == "POST" :
        form = PingForm(req.POST)
        if form.is_valid() :
            addr = form.cleaned_data['addr']
            result = subprocess.run(['ping', addr, '-c', '5'], text=True, capture_output=True)
            result = result.stdout
    else :
        form = PingForm()
    return render(req, 'code_index.html', {
        'form': form,
        'result': result,
    })