from django.shortcuts import render
from myapp.forms import AdditionForm





def addition(request):
    if(request.method=="POST"):
        print(request.POST)
        form_instance=AdditionForm(request.POST)
        if form_instance.is_valid():
               data=form_instance.cleaned_data
               print(data)
               return render(request,'addition.html',data)
    if(request.method=="GET"):
         form_instance=AdditionForm()
         context={'form':form_instance}
         return render(request,'addition.html',context)

