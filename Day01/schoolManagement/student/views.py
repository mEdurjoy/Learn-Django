from django.http import HttpResponse

# Create your views here.


def home(request):
    return HttpResponse("<center> <h1> Home page of student app </h1> </center>")

def dashboard(request):
    return HttpResponse("<center> <h1> Dashboard of student app </h1> </center>")

