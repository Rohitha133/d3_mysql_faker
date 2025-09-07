from django.shortcuts import render
from testapp.models import Student
def student_view(request):
    student_list=Student.objects.all()
    # student_list=Student.objects.filter(marks__lt=35)
    # student_list=Student.objects.filter(marks__lt=5)
    # student_list=Student.objects.filter(name__startswith='S')
    # student_list=Student.objects.order_by('-marks')
    my_dict={'student_list':student_list}
    return render(request,'testapp/index.html',my_dict)