from django.shortcuts import render

# Create your views here.
def aboutus(request):
    mydict = {
        'head_msg': 'About Us',

        'sub_msg': '''
        Yashwantrao Bhonsale Institute of Technology, Sawantwadi, established in 2014,
        is a comprehensive Technical Institute located at Charathe (Vazarwadi), Sawantwadi,
        enjoying a picturesque setting that is unique among the educational set-up of this
        region of Maharashtra. Having a distance of about 2.5 km from city of Sawantwadi,
        it is a quiet and peaceful place maintaining an atmosphere where faculty and students
        would take the process of teaching and learning seriously.
        ''',

        'sub_msg1': '''
        The Diploma Engineering courses in this institute prepare students for courses in
        technical education and professional programme in Civil, Mechanical, Electrical and
        Computer Engineering through teaching of theory, training in drawing and required
        practical skills for three years.
        ''',

        'sub_msg2': '''
        The Infrastructure and facilities available in campus are amongst the very best.
        The YBIT campus spreads over 8.5 acres in beautiful and serene atmosphere ideally
        suited for technical education. The Infrastructure and facilities available in
        campus are amongst the very best. It is a wholly self-contained campus comprising
        of everything that students on campus would ever require. Come; see it to believe it.''',
    }

    return render(request, 'aboutus.html', context=mydict)

def contacts(request):
    mydict1 = {
        'head_msg': 'Contact Us',
        'sub_head':'Phone',
        'sub_msg': '''Please feel free to call us at. 
                940 509 9968''',
        'sub_head1': 'Email',
        'sub_msg1': '''Please feel free to mail us at.
                    ybpolytechnic@gmail.com''',
        'sub_head2': 'Location',
        'sub_msg2': '''Please feel free to visit us at.
                    Yashwantrao Bhonsale Institute of Technology,
                    Charathe (Vazarwadi), Sawantwadi.''',

    }
    return render(request, 'contacts.html',context=mydict1)


def computer(request):
    return render(request, 'computer.html')

def mechanical(request):
    return render(request, 'mechanical.html')

def electrical(request):
    return render(request, 'electrical.html')


def index(request):
    return render(request, 'index.html')