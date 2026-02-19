from django.shortcuts import *
from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework.views import APIView


# Create your views here.

def add(request):
    return render(request,'add_employee.html')


class EmployeeApi(APIView):

    # Get all employees
    def get(self, request):
        employees = Employee.objects.all()
        return render(request, 'index.html', {'employees': employees})
        
    # Create a new employee
    def post(self, request):
        delete_id = request.POST.get('delete_id')
        if delete_id:
            try:
                employee = Employee.objects.get(id=delete_id)
                employee.delete()
            except Employee.DoesNotExist:
                pass
            return redirect('employee_list')





        emp_id = request.POST.get('id')
        print("Employee ID:", emp_id)  
        if emp_id:
            try:
                employee = Employee.objects.get(id=emp_id)
            except Employee.DoesNotExist:
                return redirect('employee_list')
            serializer = EmployeeSerializer(employee, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return redirect('employee_list')
        else:
            serializer = EmployeeSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return redirect('employee_list')
        
    