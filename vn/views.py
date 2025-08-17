from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import *
from django.db.models import Q
from django.contrib import messages
from django.conf import settings
from django.http import HttpResponseRedirect


# Create your views here.
def homeIndex(request):
    # # The code snippet you provided is querying data from different models in your Django
    # application. Each line is fetching all the records from a specific model and converting them
    # into a dictionary of field values for each record using the `values()` method.
    lw = LangWeb.objects.all().values()
    # lw1 = LangType.objects.all().values()
    # lw2 = LangOrgan.objects.all().values()
    # lw3 = LangSur.objects.all().values()
    # lw4 = LangName.objects.all().values()
    # lw5 = LangGender.objects.all().values()
    # lw6 = LangNation.objects.all().values()
    # lw7 = Organization.objects.all().values()
    # lw8 = Person.objects.all().values()
    # lw9 = Marry.objects.all().values()
    # lw10 = MarryRegi.objects.all().values()
    lw11 = Born.objects.all()
    
    # lw1 = LangWeb.objects.exclude(id="2")

    context = {
        "lw": lw,
        # "lw1": lw1,
        # "lw2": lw2,
        # "lw3": lw3,
        # "lw4": lw4,
        # "lw5": lw5,
        # "lw6": lw6,
        # "lw7": lw7,
        # "lw8": lw8,
        # "lw9": lw9,
        # "lw10": lw10,
        "lw11": lw11,
    }
    return render(request, "vn/home.html", context)


def search(request):
    if request.method == "POST":
        searched = request.POST['searched']

        searched = Born.objects.filter(Q(number__icontains=searched))

        if not searched:
            messages.success(request, "No")
            return render(request, "vn/search.html", {})
        else:
            return render(request, "vn/search.html", {'searched': searched})
    else:
        return render(request, "vn/search.html", {})
