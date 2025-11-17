from django.http import HttpResponse

def home(request):
    return HttpResponse("<center> <h1> Mother folder Home page </h1> </center>")

def dashboard(request):
    return HttpResponse("<center> <h1> Mother folder Dashboard </h1> </center>")

