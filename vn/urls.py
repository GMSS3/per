from django.urls import path
from vn.views import *

from . import views

app_name = "vn"
urlpatterns = [
    path("", homeIndex, name="home"),
    path("search/", search, name="search"),
    # path("select/", select, name="select"),
    # path("search/", views.search, name="search"),
]
