from django.shortcuts import render,redirect
from myApp.models import Study, News
from studentapp.models import Feedback
from mainapp.models import Student

# Create your views here.

def sthome(request):    
    stu = Student.objects.get(id = request.session['student'])
    st = Study.objects.filter(course=stu.course,branch=stu.branch,session=stu.session)
    stl=len(st)
    fe = Feedback.objects.filter(sid = stu.id,feedtype="Feedback")
    fel = len(fe)
    co = Feedback.objects.filter(sid = stu.id,feedtype="Complaint")
    col=len(co)
    su = Feedback.objects.filter(sid = stu.id,feedtype="Suggestion")
    sul = len(su)
    n = News.objects.all()
    nl = len(n)
    return render(request,'sthome.html',locals())

# def stedithome(request, id):
    if request.method == "POST":
        course = request.POST['course']
        branch = request.POST['branch']
        session = request.POST['session']
        address = request.POST['address']
        st = Study.objects.get(id=id)
        st.course = course
        st.branch = branch
        st.session = session
        st.address = address
        st.save()
        return redirect('studentapp:sthome')
    st = Study.objects.get(id=id)
    return render(request, 'sthome.html', locals())

def stnews(request):
    if request.method == 'POST':
        title = request.POST['title']
        desc = request.POST['desc']
        news = News.objects.create(title=title, desc=desc)
        return redirect('studentapp:stnews')
    news = News.objects.all()
    return render(request, 'stnews.html', {'news':news})

def ststudy(request):
    st = Study.objects.all()
    # st = Study.objects.filter(branch=Student().branch,session=Student().session,course=Student().course) 
    return render(request, 'ststudy.html', locals())

def stfeedback(request):
    if request.method == "POST":
        title = request.POST['title']
        desc = request.POST['desc']
        feedtype = request.POST['feedtype']
        sid = request.session['student']
        Feedback.objects.create(title=title, desc=desc, feedtype=feedtype, sid=sid)
        return redirect('studentapp:stfeedback')
    feedbacks = Feedback.objects.all()
    return render(request, 'stfeedback.html', {'feedbacks':feedbacks})

def stviewfeedback(request):
    feedbacks = Feedback.objects.all()
    return render(request, 'stviewfeedback.html', locals())

def sttrashfeedback(request, id):
    Feedback.objects.filter(id=id).delete()
    return redirect('studentapp:sttrashfeedback')