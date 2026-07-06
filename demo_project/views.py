from django.http import HttpResponse

def home(req):
    return HttpResponse("This is Home Page")

def about(req):
    return HttpResponse("I am Pavan . how created this page")

def contact(req):
    return HttpResponse("mail: pavanbyagari9912@gmail.com \n phone number:9912634731")