from django.shortcuts import render
from datetime import datetime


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