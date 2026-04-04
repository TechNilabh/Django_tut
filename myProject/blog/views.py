
from django.http import HttpResponse
# Create your views here.

def home(request):
    return HttpResponse("This is the Home Page")
def post_details(request,post_id):
    return HttpResponse(f"<h1>Show Blog Post {post_id}</h1>")
def user_profile(request,username):
    return HttpResponse(f"<h1>Profile of user: {username}")
def article_by_year(request,year):
    return HttpResponse(f"Year of article is: {year}")
def article_details(request,**kwargs):
    return HttpResponse(f"Time is : {kwargs}")