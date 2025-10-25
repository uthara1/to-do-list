from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render


# Create your views here.

def print_hello(request):
  TO_DO_LIST={
    "list" : [
     
       {
        'title':'  To Do List',
       'subtitle':' ',
       'subtitle2':' ',
       'subtitle3':' ',
       'success':False
       }
    ]}
  return render(request,"hello.html",TO_DO_LIST)













