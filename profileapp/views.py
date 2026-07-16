from django.shortcuts import render, get_object_or_404
from .models import Student
from django.shortcuts import render


def home(request):

    if request.method == "POST":

        student = Student.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            phone=request.POST["phone"],
            about=request.POST["about"],
            skills=request.POST["skills"],
            photo=request.FILES["photo"],
            resume=request.FILES["resume"],
            college=request.POST["college"],
            department=request.POST["department"],
            github=request.POST["github"],
            linkedin=request.POST["linkedin"],
            project_title=request.POST['project_title'],

            project_description=request.POST['project_description'],

            project_link=request.POST['project_link'],
            project2_title=request.POST['project2_title'],

            project2_description=request.POST['project2_description'],

            project2_link=request.POST['project2_link'],

            project3_title=request.POST['project3_title'],

            project3_description=request.POST['project3_description'],

            project3_link=request.POST['project3_link'],  

            career_goal=request.POST['career_goal'],

            location=request.POST['location'],
        )

        return render(request, "profileapp/profile.html", {
            "student": student
        })

    return render(request, "profileapp/home.html")



def profile(request, id):

    student = get_object_or_404(Student, id=id)

    return render(request, "profileapp/profile.html", {
        "student": student
    })