from datetime import datetime
from django.shortcuts import render
from .models import StudentProfile


def index(request):
    context = {
        'first_name': 'yasmeena',
        'last_name': ' Abutaha',
        'student_id': 220232798,
        'address': 'rafah, palestine',
        'email': '',
        'birth_date': datetime(2004, 9, 28),
        'major': 'web',
    }
    return render(request, 'pages/index.html', context)

def home_view(request):
    student = StudentProfile.objects.last()
    return render(request, 'home.html', {'student': student})
