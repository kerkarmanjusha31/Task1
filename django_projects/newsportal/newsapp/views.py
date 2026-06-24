from django.shortcuts import render

# Create your views here.
def movie_info(request):
    mydict={
        'head_msg':'MOVIES INFORMATION',
        'sub_msg':'Salaman khan get ready to marriage',
        'sub_msg1':'Bahubali 2 is the best movie in the world',
        'sub_msg2':'Amir kahn is planing to 3rd marriage',
    }

    return render(request, 'news.html',context=mydict)

def sport_info(request):
    mydict={
        'head_msg':'Sports INFORMATION',
        'sub_msg':'Lionel Messi is the best football player in the world',
        'sub_msg1':'Virat Kohli is the best cricket player in the world',
        'sub_msg2':'Rafael Nadal is the best tennis player in the world',
    }

    return render(request, 'news.html',context=mydict)

def politics_info(request):
    mydict={
        'head_msg':'POLITICS INFORMATION',
        'sub_msg':'Narendra Modi is the Prime Minister of India',
        'sub_msg1':'Rahul Gandhi is the President of Congress',
        'sub_msg2':'Arvind Kejriwal is the Chief Minister of Delhi',
        'sub_msg3':'Yogi Adityanath is the Chief Minister of Uttar Pradesh',
    }

    return render(request, 'news.html',context=mydict)

def index(request):
    return render(request, 'index.html')
