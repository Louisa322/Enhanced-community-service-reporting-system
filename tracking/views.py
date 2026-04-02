from django.shortcuts import render

def track_issue(request):
    # Sample data for testing (no database needed)
    issues = [
        {'id': 1, 'type': 'Water Leak', 'status': 'Pending'},
        {'id': 2, 'type': 'Pothole', 'status': 'In Progress'},
        {'id': 3, 'type': 'Electricity Fault', 'status': 'Resolved'},
        {'id': 4, 'type': 'Waste Collection', 'status': 'Pending'},
        {'id': 5, 'type': 'Street Light Out', 'status': 'In Progress'},
    ]
    
    context = {
        'issues': issues,
    }
    return render(request, 'track.html', context)
    
    
