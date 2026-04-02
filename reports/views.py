from django.shortcuts import render



def home(request):
    return render(request, 'home.html')

def report_issue(request):
    return render(request, 'report.html')
