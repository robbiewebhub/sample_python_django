# Rest Framework
from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework import status

# Django
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Sum, F, Q, FloatField, Case, When

# Models
from candidates.models import Candidates
from analytics.models import *
from .models import *

# Serializers
from .seriliazers import *

# Utils
from .utils import candidate_row, translate_url_to_appname
from operator import itemgetter
from urllib.parse import urlparse

# Views
from analytics.views import get_model


def pages(data, page):
    return {
        'data': data,
        'page': {
            'hasMore': page.has_next() if page else False,
            'next': page.next_page_number() if page else 1
        }
    }


def paginate_list(list, page):
    return [list[x:x+14] for x in range(0, len(list), 14)][page - 1]


@ csrf_exempt
@ api_view(['GET', 'POST'])
@ parser_classes([JSONParser])
@ permission_classes([IsAuthenticated])
def candidates(request, software, district, page):
    if request.user.is_authenticated:
        '''
            This fetches students as per software selected in software view:

            Chaining queries sometimes throws illegal collation errors if tables used don't have a similar charset to collations settings
            Hence, ensure in Database to set all tables to similar collation settings
        '''
        queryset = []
        if request.method == 'GET':
            queryset = MostUsed.objects.filter(software=software, districtid=district).values(
                'loginid', 'school_id').distinct().order_by('-avescore')

        elif request.method == 'POST':
            Dataframe = get_model(district)
            all_students = Dataframe.objects.filter(loginid__in=list(MostUsed.objects.filter(
                software=software, districtid=district).values_list('loginid', flat=True).distinct()), type=3).annotate(math=Case(When(Q(subject='Math'), then=F('avescore')), default=0, output_field=FloatField()), reading=Case(When(Q(subject='Reading'), then=F('avescore')), default=0, output_field=FloatField()))

            values = ['school_id', 'loginid']

            if request.data['withAssessments']:
                queryset = all_students.filter(Q(math__gt=0) | Q(
                    reading__gt=0)).values(*values).distinct()
            else:
                queryset = all_students.filter(
                    math=None, reading=None).values(*values).distinct()

        pagination = Paginator(queryset, 14)

        try:
            pagination.get_page(page)
        except EmptyPage:
            pagination = Paginator(
                queryset, queryset.count() - 4, orphans=4)

        if page in pagination.page_range:
            data = pagination.get_page(page)

            newlist = [candidate_row(candidate, district, software)
                       for candidate in data]

            serialized = CandidateRowSerializer(
                instance=newlist, many=True)

            if data.has_next():
                data.next_page_number()
                data = pages(serialized.data, data)
            else:
                data = pages(serialized.data, None)

            return Response(data)
    return Response(status=status.HTTP_401_UNAUTHORIZED)


@ csrf_exempt
@ api_view(['POST'])
@ parser_classes([JSONParser])
@ permission_classes([IsAuthenticated])
def search(request, software, page):
    if request.user.is_authenticated:
        if request.data:
            searched = request.data["name"]
            district = request.data["district"]

            try:
                candidates = MostUsed.objects.filter(
                    student_name__icontains=searched, software=software, districtid=district).values("districtid", "school_id", "loginid", "grade").distinct()

                found = [candidate_row(candidate, district, software)
                         for candidate in candidates]

                if found:
                    serialized = CandidateRowSerializer(
                        instance=found, many=True)
                    data = pages(serialized.data, None)
                    return Response(data)
                return Response(status=status.HTTP_204_NO_CONTENT)
            except MostUsed.DoesNotExist:
                return Response(status=status.HTTP_404_NOT_FOUND)

        return Response(status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_401_UNAUTHORIZED)


@ csrf_exempt
@ api_view(['GET', 'POST'])
@ parser_classes([JSONParser])
@ permission_classes([IsAuthenticated])
def sort(request, software, district, school, type, field, page):
    bands = {
        "elementary": [1, 2, 3, 4, 5],
        "middle": [6, 7, 8, 9],
        "high": [10, 11, 12]
    }

    filters = {
        "districtid": district,
        "software": software
    }

    if school > 0:
        filters['school_id'] = school

    if request.method == 'GET':
        if request.user.is_authenticated:
            query = MostUsed.objects.filter(
                **filters).values_list('grade', flat=True).distinct().order_by('grade')

            # * convert into list of number values
            grades = [int(g) for g in query]

            if type == 'selectors':
                if field == "gradebands":
                    available = []

                    for grade in grades:
                        if grade in bands['elementary']:
                            available.append('elementary')

                        if grade in bands['middle']:
                            available.append('middle')

                        if grade in bands['high']:
                            available.append('high')

                    # * Returns unique list of values
                    gradebands = sorted(set(available))
                    return Response(gradebands)

                else:
                    # ** Return Grades per selected gradeband, will add more filters if required
                    if field in [key for key in bands]:
                        gradelist = [g for g in grades if g in bands[field]]
                        return Response(gradelist)
                return Response(status=status.HTTP_303_SEE_OTHER)

            elif type == 'sorters':
                queryset = []
                values = ['school_id', 'loginid', 'grade']

                if field in ['math', '-math', 'reading', '-reading']:
                    subject = field.replace('-', '').capitalize()

                    values = ['school_id', 'loginid']

                    Dataframe = get_model(district)
                    subject = field.replace('-', '').capitalize()
                    queryset = Dataframe.objects.filter(loginid__in=MostUsed.objects.filter(
                        **filters).values_list('loginid', flat=True).distinct(), type=3, subject=subject).values(
                        'school_id', 'loginid').distinct().order_by(f"{'-' if '-' in field else ''}avescore")
                else:
                    if field not in values:
                        values.append(field.replace('-', ''))

                    print(field)
                    queryset = MostUsed.objects.filter(
                        **filters).annotate(campus=F('school_id'), total_usage=Sum('usage')).values(*values).distinct().order_by(field)

                pagination = Paginator(queryset, 16, orphans=8)

                try:
                    pagination.get_page(page)
                except EmptyPage:
                    pagination = Paginator(
                        queryset, queryset.count() - 4, orphans=4)

                if page in pagination.page_range:
                    data = pagination.get_page(page)

                    newlist = [candidate_row(
                        candidate, district, software) for candidate in data]

                    serialized = CandidateRowSerializer(
                        instance=newlist, many=True)

                    if data.has_next():
                        data.next_page_number()
                        data = pages(serialized.data, data)
                    else:
                        data = pages(serialized.data, None)

                    return Response(data)
                return Response(status=status.HTTP_411_LENGTH_REQUIRED)
            return Response(status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_401_UNAUTHORIZED)

    # Get field values
    elif request.method == 'POST':
        if request.user.is_authenticated:
            queryset = []
            values = ['school_id', 'loginid', 'grade']
            try:
                if 'values' in request.data:
                    for filt in request.data['values']:
                        if 'grades' in filt['key']:
                            del filters['grade__in']
                            filters['grade'] = filt['value']

                        elif 'gradebands' in filt['key']:
                            filters['grade__in'] = bands[filt['value']]

                        elif 'performance' in filt['key']:
                            filters['performance'] = filt['value']

                    if 'performance' in filters:
                        payload = {}
                        payload['performance'] = filters['performance']
                        del filters['performance']

                        payload['loginid__in'] = list(MostUsed.objects.filter(
                            **filters).values_list('loginid', flat=True).distinct())

                        payload['type'] = 3

                        # Returning performance to global
                        filters['performance'] = payload['performance']

                        Dataframe = get_model(district)
                        queryset = Dataframe.objects.filter(**payload).values(
                            'school_id', 'loginid').distinct().order_by('-avescore')
                    else:
                        queryset = MostUsed.objects.filter(
                            **filters).values(*values).distinct().order_by('avescore', 'subject')

                    if 'sort' in request.data:
                        sorting = request.data['sort']

                        if sorting in ['math', '-math', 'reading', '-reading']:
                            payload = {}

                            values = ['school_id', 'loginid']

                            if 'performance' in filters:
                                payload['performance'] = filters['performance']
                                del filters['performance']

                            payload['loginid__in'] = list(MostUsed.objects.filter(
                                **filters).values_list('loginid', flat=True).distinct())

                            payload['subject'] = sorting.replace(
                                '-', '').capitalize()
                            payload['type'] = 3

                            Dataframe = get_model(district)
                            queryset = Dataframe.objects.annotate(math=Case(When(Q(subject='Math'), then=F('avescore')), default=0, output_field=FloatField()), reading=Case(When(Q(subject='Reading'), then=F('avescore')), default=0, output_field=FloatField())).filter(**payload).values(
                                'school_id', 'loginid', 'avescore', 'performance').distinct().order_by(f"{sorting}")

                        else:
                            queryset = MostUsed.objects.filter(
                                **filters).annotate(campus=F('school_id'), total_usage=Sum('usage')).values(*values).distinct().order_by(sorting)

            except Candidates.DoesNotExist:
                queryset = None

            pagination = Paginator(queryset, 14)

            try:
                pagination.get_page(page)
            except EmptyPage:
                pagination = Paginator(
                    queryset, queryset.count() - 4, orphans=4)

            if page in pagination.page_range:
                data = pagination.get_page(page)

                newlist = [candidate_row(candidate, district, software)
                           for candidate in data]

                serialized = CandidateRowSerializer(
                    instance=newlist, many=True)

                if data.has_next():
                    data.next_page_number()
                    data = pages(serialized.data, data)
                else:
                    data = pages(serialized.data, None)

                return Response(data)
            return Response(status=status.HTTP_411_LENGTH_REQUIRED)
        return Response(status=status.HTTP_401_UNAUTHORIZED)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@ csrf_exempt
@ api_view(['POST'])
@ parser_classes([JSONParser])
@ permission_classes([IsAuthenticated])
def softwares(request, page):
    if request.data:
        if request.user.is_authenticated:
            software = request.data["app"]
            district = request.data["district"]

            queryset = StudentsApps.objects.using('CAAP').annotate(appname_mod=translate_url_to_appname(F('appname'))).values("appname", "appname_mod").filter(
                appname__icontains=software, districtid=district).order_by('districtid')[:3]

            pagination = Paginator(queryset, 10)

            try:
                pagination.get_page(page)
            except EmptyPage:
                pagination = Paginator(
                    queryset, queryset.count() - 4, orphans=4)

            if page in pagination.page_range:
                data = pagination.get_page(page)
                serialized = SoftwareRowSerializer(instance=data, many=True)

                if data.has_next():
                    data.next_page_number()
                    data = pages(serialized.data, data)
                else:
                    data = pages(serialized.data, None)
                return Response(data)
        return Response(status=status.HTTP_401_UNAUTHORIZED)
    return Response(status=status.HTTP_400_BAD_REQUEST)


@ csrf_exempt
@ api_view(['POST'])
@ parser_classes([JSONParser])
@ permission_classes([IsAuthenticated])
def software(request):
    if request.user.is_authenticated and request.data:
        software = request.data["app"]
        district = request.data["district"]

        try:
            software = translate_url_to_appname(software)
            query = StudentsApps.objects.using('CAAP').filter(
                districtid=district, appname__icontains=software, ispaid=1).values("id", "appname", "use", "subject").distinct().first()

            if query:
                payload = {
                    'districtid': district,
                    'software': query['appname']
                }

                usage = StudentAppsAnalyticsDetails.objects.using('CAAP').filter(appid=query['id'], districtid=district).aggregate(total_usage=Sum(
                    'usage') / 3600)

                Dataframe = get_model(district)

                all_students = Dataframe.objects.filter(loginid__in=MostUsed.objects.filter(
                    **payload).values_list('loginid', flat=True).distinct(), type=3).annotate(math=Case(When(Q(subject='Math'), then=F(
                        'avescore')), default=0, output_field=FloatField()), reading=Case(When(Q(subject='Reading'), then=F('avescore')), default=0, output_field=FloatField()))

                total_with_assessments = all_students.filter(Q(math__gt=0) | Q(
                    reading__gt=0)).values_list('loginid', flat=True).distinct().count()

                total_without_assessments = all_students.filter(
                    math=None, reading=None).values_list('loginid', flat=True).distinct().count()

        except StudentsApps.DoesNotExist:
            query = None

        if query:
            import os
            import json
            import requests
            from dotenv import load_dotenv

            load_dotenv

            # your base64 encoded email:api_key
            AUTH_KEY = os.getenv("URLMETA_AUTH_KEY")

            applink = ""

            # * Verify if appname is valid url
            if urlparse(query['appname']).scheme:
                applink = query["appname"].lower()
            else:
                applink = f'{query["appname"].lower()}.com'

            url = "https://api.urlmeta.org"

            querystring = {
                "url": f"https://{applink}"}

            headers = {
                'accept': "application/json",
                'content-type': "application/json",
                'Authorization': "Basic " + AUTH_KEY
            }

            # Get extra app details
            response = requests.request(
                "GET", url, headers=headers, params=querystring)

            # print(response.text) Un-mute to debug api

            def validate_json(obj):
                try:
                    json.loads(obj)
                except ValueError as err:
                    return False
                return True

            obj = json.loads(response.text) if validate_json(
                response.text) else ""

            image = ''
            details = ''

            if 'meta' in obj:
                meta = obj['meta']

                # Extrating details
                if 'description' in meta:
                    details = meta['description']
                elif 'title' in meta:
                    details = meta['title']
                else:
                    details = ''

                # Extrating image
                if 'image' in meta:
                    image = meta['image']
                elif 'favicon' in meta:
                    image = meta['favicon']
                else:
                    image = ''
            else:
                details = ''

            data = {
                "software": software,
                "image": image,
                "details": details,
                "purpose": query["use"],
                "subject": query["subject"],
                "total_usage": usage['total_usage'],
                "total_with_assessments": total_with_assessments,
                "total_without_assessments": total_without_assessments,
            }

            serialized = SoftwareDetailsSerializer(
                instance=data, many=False)
            return Response(serialized.data)
        else:
            return Response({"message": "No app found.."}, status=status.HTTP_404_NOT_FOUND)
    return Response(status=status.HTTP_400_BAD_REQUEST)
