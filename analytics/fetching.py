# Internal
from .models import Recommender, MostUsed

# Django
from django.db.models.functions import Round
from django.db.models import F

from utils.globals import school_yr

subjects = ['Math', 'Reading']


def get_recommendations(object):

    try:
        recom = Recommender.objects.filter(loginid=object['loginid']).values(
            "subject", "software", "usage", "predscore").order_by("subject", "-usage")[:4]
    except Recommender.DoesNotExist:
        recom = None

    if recom:
        return recom
    return [0, 0, 0, 0]


def get_recommended_software(object):
    softwares = {}
    for subject in subjects:
        software = None
        try:
            software = Recommender.objects.annotate(score=Round(F('predscore') * 100)).filter(
                loginid=object['loginid'], subject=subject).values("subject", "software", "usage", "score").order_by("-usage").first()

        except Recommender.DoesNotExist:
            software

        if software:
            softwares[subject.lower()] = software

    return softwares


def get_most_used_software(object, **kwargs):
    softwares = {}

    for subject in subjects:
        params = {
            'loginid': object['loginid'],
        }

        software = None

        if 'avescore' in kwargs:
            params['software_i'] = 1
        else:
            params['software_i'] = 2

        try:
            software = MostUsed.objects.filter(**params, subject=subject, week__gte=27, year__gte=school_yr).values(
                "subject", "software", "usage").order_by('-usage').first()
        except MostUsed.DoesNotExist:
            software = None

        if software:
            softwares[subject.lower()] = software

    return softwares
