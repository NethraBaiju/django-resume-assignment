from django.shortcuts import render

# Create your views here.

def resume_view(request):
    resume_data = {
        "name": "Nethra Baiju",
        "age": 18,
        "gender": "female",
        "email": "nethra@example.com",
        "skills": ["Python", "Django", "HTML", "CSS"],
        "education": {
            "High School": "CBSE – Science",
            "Bachelor Degree": "BBA (Ongoing)"
        }
    }

    return render(request,"resume.html", resume_data)
