from django.shortcuts import render, redirect, get_object_or_404

from school.models import Course, Trainer, Announcement


# Create your views here.

def school(request):
    courses = Course.objects.all()
    return render(request,'school.html',{'courses':courses})

def add_course(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration = request.POST.get('duration')

        Course.objects.create(title=title,description=description,duration=duration)
        return redirect('school')
    return render(request,'add_course.html')

def delete_course(request, id):
    courses = get_object_or_404(Course,id=id)
    courses.delete()
    return redirect('school')

def trainer(request):
    trainers = Trainer.objects.all()
    return render(request,'trainers.html',{'trainers':trainers})

def add_trainer(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        bio = request.POST.get('bio')
        experience = request.POST.get('experience')

        Trainer.objects.create(name=name,bio=bio,experience=experience)
        return redirect('trainers')
    return render(request,'add_trainer.html')

def delete_trainer(request, id):
    trainers = get_object_or_404(Trainer,id=id)
    trainers.delete()
    return redirect('trainers')

def announcement(request):
    announcements = Announcement.objects.all()
    return render(request, 'announcements.html',{'announcements':announcements})

def add_announcement(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        date_posted = request.POST.get('date_posted')

        Announcement.objects.create(title=title,message=message,date_posted=date_posted)
        return redirect('announcements')
    return render(request,'add_announcement.html')

def delete_announcement(request, id):
    announcements = get_object_or_404(Announcement,id=id)
    announcements.delete()
    return redirect('announcements')
