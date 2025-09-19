from .views import *

from django.urls import path

app_name = 'predictor'

urlpatterns = [
    path('page/<int:page>', softwares, name='softwares'),
    path('details', software, name='software'),
    path('<str:software>/candidates/<int:district>/page/<int:page>',
         candidates, name='candidates'),

    path('<str:software>/search/page/<int:page>', search, name='search'),
    path('<str:software>/<int:district>/<int:school>/sort/<str:type>/<str:field>/page/<int:page>',
         sort, name='sort_candidates'),
]
