from django.shortcuts import render,redirect
from . models import To_Do_ListInfo
from . forms import listform

def create(request):
    if request.POST:
     frm=listform(request.POST)

     if frm.is_valid():
            frm.save()
            return redirect('list')
    else:
        frm=listform()
       
    return render(request,'create.html',{'frm':frm})

def list(request):
    list_set=To_Do_ListInfo.objects.all()

    print(list_set)
    return render(request,'list.html',{'lists':list_set})

def edit(request,pk):
    instance_edited=To_Do_ListInfo.objects.get(pk=pk)
    if request.POST:
        note=request.POST.get("note")
        time=request.POST.get("time")
        status=request.POST.get("status")
        instance_edited.note=note
        instance_edited.time=time
        instance_edited.status=status
        instance_edited.save()

    frm=listform(instance=instance_edited)

    return render(request,"create.html",{"frm":frm})



def delete(request,pk):
    instance=To_Do_ListInfo.objects.get(pk=pk)
    instance.delete()
    list_set=To_Do_ListInfo.objects.all()

    return render(request,"list.html",{"list":list_set})












