from django.shortcuts import render


def home(request):
    return render(request, "toppage.html")


def access_map(request):
    return render(request, "access-map.html")


def kanko_detail(request):
    return render(request, "kanko-shosai.html")


def tosu_gaiyo(request):
    return render(request, "tosu-gaiyo.html")