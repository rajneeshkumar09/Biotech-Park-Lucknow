from django.shortcuts import render, redirect
from myApp.models import Course, Branch, Session
from .models import Student, Login, Admin
import datetime
from django.conf import settings
from django.core.mail import send_mail
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

# Create your views here.

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def adlogin(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        ad = Admin.objects.get(email=email)
        if (ad and ad.password == password):
            # admin = Admin.objects.get(email=email)
            # request.session['admin'] = admin.id
            return redirect('myApp:adhome')
        else:
            return redirect('adlogin')
    return render(request, 'adlogin.html')

def logout(request):
    request.session.flush()
    return redirect('mainapp:index')

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        fname = request.POST['fname']
        mname = request.POST['mname']
        number = request.POST['number']
        email = request.POST['email']
        password = request.POST['password']
        gender = request.POST['gender']
        course = request.POST['course']
        branch = request.POST['branch']
        session = request.POST['session']
        address = request.POST['address']
        picture = request.FILES['picture']
        stu = Student()
        stu.username = username
        stu.fname = fname
        stu.mname = mname
        stu.number = number
        stu.email = email
        stu.password = password
        stu.gender = gender
        stu.course = course
        stu.branch = branch
        stu.session = session
        stu.address = address
        stu.picture = picture
        log = Login.objects.create(email=email, password=password)
        stu.save()
        #send email after successful registertion
        context = {
            'name': username,
            'email': email,
            'password': password,
            'year': datetime.datetime.now().year
        }
        html_content = render_to_string('email.html', context)
        subject = "Welcome to Biotech Park OLP"
        from_email = settings.EMAIL_HOST_USER
        to = [email]

        msg = EmailMultiAlternatives(subject, '', from_email, to)
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        return redirect('mainapp:stlogin')
    course = Course.objects.all()
    branch = Branch.objects.all()
    session = Session.objects.all()
    return render(request, 'reg.html', locals())

def stlogin(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        log = Login.objects.get(email=email)
        if (log and log.password == password):
            stu = Student.objects.get(email=email)
            request.session['student'] = stu.id
            return redirect('studentapp:sthome')
        else:
            return redirect('mainapp:stlogin')
    return render(request,'stlogin.html')

def pnf(request):
    return render(request, 'pnf.html')

def upskilldev(request):
    return render(request, 'upskilldevelopment.html')

def whybpark(request):
    return render(request, 'whyBiotechPark.html')

def vocation(request):
    return render(request, 'vocationalTraning.html')

def certificate(request):
    return render(request, 'bsbsauniversity.html')

def sdTrain(request):
    return render(request, 'sdTraningProgram.html')

def parkLabs(request):
    return render(request, 'parks-labs.html')

def fservice(request):
    return render(request, 'facalityservices.html')

def organization(request):
    return render(request, 'organization.html')

def location(request):
    return render(request, 'location.html')

def certification(request):
    return render(request, 'certification.html')

def collabroate(request):
    return render(request, 'collabroters.html')

def outreach(request):
    return render(request, 'outreach.html')

def ceo(request):
    return render(request, 'ceo.html')

def distmember(request):
    return render(request, 'distScienceMember.html')

def scientificstaff(request):
    return render(request, 'scientificstaff.html')

def administrator(request):
    return render(request, 'administrator.html')

def knowledgenetwork(request):
    return render(request, 'knowladgeNet.html')