from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Issue
import uuid

def home(request):
    # Get recent issues for homepage display
    recent_issues = Issue.objects.all().order_by('-created_at')[:5]
    context = {
        'recent_issues': recent_issues,
    }
    return render(request, 'home.html', context)

def report_issue(request):
    if request.method == 'POST':
        # Get form data
        issue_type = request.POST.get('issue_type')
        location = request.POST.get('location')
        description = request.POST.get('description')
        priority = request.POST.get('priority', 'Normal')
        
        # Validate data
        if not issue_type or not description:
            messages.error(request, 'Please fill in all required fields')
            return render(request, 'report.html')
        
        # Create new issue in database
        new_issue = Issue.objects.create(
            type=issue_type,
            location=location,
            description=description,
            status='Pending',
            priority=priority  # Note: Add priority field to model if you want
        )
        
        # Show success message with tracking info
        messages.success(request, f'Issue #{new_issue.id} reported successfully! Use this ID to track your issue.')
        
        # Redirect to success page or back to form
        return redirect('report_success', issue_id=new_issue.id)
    
    # GET request - show empty form
    return render(request, 'report.html')

def report_success(request, issue_id):
    """Show success page with tracking information"""
    issue = Issue.objects.get(id=issue_id)
    return render(request, 'success.html', {'issue': issue})
