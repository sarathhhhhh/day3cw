from django.shortcuts import render

# Create your views here.
def classwork(request):

    employees = [
        {"name": "John", "job": "Manager", "salary": 50000, "fulltime": True},
        {"name": "Sara", "job": "Developer", "salary": 45000, "fulltime": False},
        {"name": "Mike", "job": "Designer", "salary": 40000, "fulltime": True}
    ]

    return render(request, 'employee_list.html', {"employees": employees})