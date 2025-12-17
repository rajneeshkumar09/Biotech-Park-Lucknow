from django.shortcuts import render, redirect
from .models import News, Course, Session, Branch, Study
from mainapp.models import Student
from studentapp.models import Feedback

def adhome(request):
    st = Study.objects.all()
    stl = len(st)
    stu = Student.objects.all()
    stul = len(stu)
    ns = News.objects.all()
    nsl = len(ns)
    fe = Feedback.objects.filter(feedtype = "Feedback")
    fel = len(fe)
    comp = Feedback.objects.filter(feedtype = 'Complaint')
    compl = len(comp)
    sug = Feedback.objects.filter(feedtype = 'Suggestion')
    sugl = len(sug)
    return render(request, 'adhome.html', locals())

def adbranch(request):
    if request.method == "POST":
        branch = request.POST['branch']
        branches = Branch.objects.create(branch=branch)
        return redirect('myApp:adbranch')
    branches = Branch.objects.all()
    return render(request, 'adbranch.html', {"branches": branches})

def editbranch(request, id):
    if request.method == "POST":
        name = request.POST['branch']
        branches = Branch.objects.filter(id=id).update(branch=name)
        return redirect('myApp:adbranch')
    branches = Branch.objects.all()
    b = Branch.objects.get(id=id)
    return render(request, 'adbranch.html', {"b":b,"branch":branches})

def trashbranch(request, id):
    Branch.objects.filter(id=id).delete()
    return redirect('myApp:adbranch')

def adviewstudy(request):
    st = Study.objects.all()
    return render(request, 'adviewstudy.html', locals())

def adcourse(request):
    if request.method == "POST":
        course = request.POST['course']
        courses = Course.objects.create(course=course)
        return redirect('myApp:adcourse')
    courses = Course.objects.all()
    return render(request, 'adcourse.html', {"courses":courses})

def editcourse(request, id):
    if request.method == "POST":
        course = request.POST['course']
        Course.objects.filter(id=id).update(course=course)
        return redirect('myApp:adcourse')
    courses = Course.objects.all()
    curs = Course.objects.get(id=id)
    return render(request, 'adcourse.html', {'curs':curs, 'courses':courses})

def trashcourse(request, id):
    Course.objects.filter(id=id).delete()
    return redirect('myApp:adcourse')

def adsession(request):
    if request.method == "POST":
        session = request.POST['session']
        sessions = Session.objects.create(session=session)
        return redirect('myApp:adsession')
    sessions = Session.objects.all()
    return render(request, 'adsession.html', {"sessions": sessions})

def editsession(request, id):
    if request.method == "POST":
        session = request.POST['session']
        Session.objects.filter(id=id).update(session=session)
        return redirect('myApp:adsession')
    s = Session.objects.get(id=id)
    sessions = Session.objects.all()
    return render(request, 'adsession.html', {'s':s, 'sessions':sessions})

def trashsession(request, id):
    Session.objects.filter(id=id).delete()
    return redirect('myApp:adsession')

def adstudy(request):
    if request.method == "POST":
        course = request.POST['course']
        branch = request.POST['branch']
        session = request.POST['session']
        subject = request.POST['subject']
        fileName = request.POST['file-name']
        file = request.FILES['file']
        stu = Study()
        stu.course = course
        stu.branch = branch
        stu.session = session
        stu.subject = subject
        stu.fileName = fileName
        stu.file = file 
        stu.save()
        return redirect('myApp:adstudy')
    course = Course.objects.all()
    branch = Branch.objects.all()
    session = Session.objects.all()
    return render(request, 'adstudy.html', locals())

def editstudy(request, id):
    if request.method == "POST":
        course = request.POST['course']
        branch = request.POST['branch']
        session = request.POST['session']
        subject = request.POST['subject']
        fileName = request.POST['file-name']
        study = Study.objects.get(id=id)
        study.course = course
        study.branch = branch
        study.session = session
        study.subject = subject
        study.fileName = fileName
        try:
            if(request.FILES['file']):
                study.file=request.Files['file']
        except:
            pass
        study.save()
        return redirect('myApp:adviewstudy')
    st = Study.objects.get(id=id)
    cr = Course.objects.all()
    br = Branch.objects.all()
    se = Session.objects.all()
    return render(request, 'adstudy.html', locals())

def trashstudy(request,id):
    Study.objects.filter(id=id).delete()
    return redirect('myApp:adviewstudy')

def adstudent(request):
    stu = Student.objects.all()
    return render(request, 'adstudent.html', locals())

def demo(request):
    return render(request, 'demo.html')

def adnews(request):
    if request.method == 'POST':
        title = request.POST['title']
        desc = request.POST['desc']
        news = News.objects.create(title=title, desc=desc)
        return redirect('myApp:adnews')
    news = News.objects.all()
    return render(request, 'adnews.html', {"news": news})

def editnews(request, id):
    if request.method == "POST":
        title = request.POST['title']
        desc = request.POST['desc']
        News.objects.filter(id=id).update(title=title, desc=desc)
        return redirect('myApp:adnews')
    news = News.objects.all()
    td = News.objects.get(id=id)
    return render(request, 'adnews.html', {'td':td, 'news':news})

def trashnews(request, id):
    News.objects.filter(id=id).delete()
    return redirect('myApp:adnews')

