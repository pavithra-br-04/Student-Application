from django.shortcuts import render
# Create your views here.
from student_crm.models import Studentmodel
from django.views.generic import View

#create
class CreateView(View):
    
    def get(self,request):
        
        return render(request,'add_stud.html')

    def post(self,request):
        
        print(request.POST)
        
        Studentmodel.objects.create(name=request.POST.get('sname'),
                               roll_no=request.POST.get('sroll'),
                               dept=request.POST.get('sdept'),
                               email=request.POST.get('semail'),
                               marks=request.POST.get('smarks'))
        
        return render(request,'add_stud.html')
#view       
class ViewStudent(View):
    
    def get(self,request):
        
        data=Studentmodel.objects.all()
        
        return render(request,'view_list.html',{'data':data})
         
#update
class UpdateStudent(View):
    
    def get(self,request,**kwargs):
        
        update_id=kwargs.get('pk')
        
        data=Studentmodel.objects.get(id=update_id)      
        
        return render(request,'update_stud.html',{'data':data}) 
    
    def post(self,request,**kwargs):
        
        update_id=kwargs.get('pk')
        
        data=Studentmodel.objects.get(id=update_id)        
        print(request.POST)       
        data.name=request.POST.get('sname')
        data.roll_no=request.POST.get('sroll')
        data.dept=request.POST.get('sdept')
        data.email=request.POST.get('semail')
        data.marks=request.POST.get('smarks')
        
        data.save()       
        return render(request,'update_stud.html')
 
#delete
class DeleteStudent(View):
    
    def get(self,request,**kwargs):
        
        delete_id=kwargs.get('pk')
        
        data=Studentmodel.objects.get(id=delete_id) 
        
        data.delete()
        
        return render(request,'add_stud.html')      
    
    
#retrieve

class RetrieveStudent(View):
    
    def get(self,request,**kwargs):
        
        retrieve_id=kwargs.get('pk')
        
        data=Studentmodel.objects.get(id=retrieve_id)
        
        return render(request,'retrieve_data.html',{'data':data})
        