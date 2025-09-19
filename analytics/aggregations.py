# ML Preprocessor
from .models import Recommender, MostUsed
from candidates.models import Student

from backend.conns.rds import RDS

from django.db.models import Count, Value, CharField
from django.db.models.functions import Concat, Cast

import numpy as np

from utils.globals import today, new_school_yr


def get_percent(val, total):
    return round((val / total) * 100) if total else 0


def performance_level(scores, total):
    percentiles = []

    percentiles.append({**total})

    bands = [
        {'status': 'excellent', 'range': range(88, 100)},
        {'status': 'satisfactory', 'range': range(70, 87)},
        {'status': 'needs_improvement', 'range': range(55, 69)},
        {'status': 'unsatisfactory', 'range': range(1, 54)},
        {'status': 'no_assessments', 'zero': 0.0},
    ]

    def get_percent(arr):
        n = len(arr)
        t = len(scores)
        if t > 0:
            percent = round((n / t) * 100)
        else:
            percent = round((n) * 100, 2)

        if percent:
            return percent
        else:
            return 0

    for performance in bands:
        temp = []
        for score in scores:
            percent = np.round(
                score * 100) if score and score is not np.nan else 0
            if 'range' in performance and percent in performance['range'] or 'zero' in performance and percent == performance['zero']:
                temp.append(percent)

        p = get_percent(temp)
        percentiles.append(
            {'status': performance['status'], 'count': len(temp), 'value': p})

    return percentiles


def most_used_software(payload):
    # ? This fetches most of year year to date directly from the ROI (CAAP) database
    # * The payload includes keys that separate context (`districtid`, `school_id`, `grade`, `id`: for students)

    # * Copying the payload to apply conditions
    filters = {**payload}

    if 'teachers' in payload:
        students = Student.objects.using('CAAP').filter(**payload).annotate(student=Concat(
            'last_name', Value(', '), 'first_name')).values_list('student', flat=True)

        if students:
            del filters['teachers__icontains']
            filters['student_name__in'] = students

    softwares = []

    # Queryset
    if filters:
        dy_filters = []
        unwanted_categories = ', '.join([0, 11, 12, 27])

        if all(key not in filters for key in ("id", "grade")):
            if 'districtid' in filters:
                dy_filters.append(f"`sa`.`districtid`={filters['districtid']}")

            if 'school_id' in filters:
                dy_filters.append(f"`sa`.`schoolId`={filters['school_id']}")
                dy_filters.append(f"`saad`.`schoolid`={filters['school_id']}")

            sql = f'''SELECT `sa`.`appname` AS app, `sa`.`subject` AS app_subject, sum(`saad`.`usage`) / 60 AS total_usage FROM `students_apps` AS `sa` INNER JOIN `student_apps_analytics_details` AS `saad` ON `saad`.`appid`=`sa`.`id` WHERE {" AND ".join(dy_filters)} AND `sa`.`uType`=2 AND `sa`.`isPaid`=1 AND `sa`.`browser`!=1 AND `sa`.`blacklist`!=1 AND `saad`.`usage` < 8640000 AND date BETWEEN date('2023-07-01') AND date('{today}') AND `sa`.`category_id` not in ({unwanted_categories}) GROUP BY app ORDER BY total_usage DESC LIMIT 4;'''
        else:
            loginid = Student.objects.using('CAAP').filter(
                **filters).annotate(loginid=Cast('studentlogin', output_field=CharField(max_length=256))).values_list('loginid', flat=True)

            if 'id' in filters:
                dy_filters = f"`loginid`={loginid.first()}"

            if 'grade' in filters:
                dy_filters = f'''`loginid` in ({", ".join(list(loginid))})'''

            sql = f'''SELECT `sap`.`appname` AS app, `sap`.`subject` AS app_subject, sum(`totalSpentTime`) / 60 AS total_usage FROM `student_analytics_reporting` AS `sar` LEFT JOIN `students_apps` AS `sap` ON `sap`.id = `sar`.`urlAppId` WHERE `sap`.`blacklist`!=1 AND `sar`.`districtid`={filters['districtid']} AND `sar`.`uType`=2 AND `sar`.`totalSpentTime` < 86400 AND `sar`.`totalSpentTime` > 60 AND `analytics_date` BETWEEN date('{new_school_yr}') AND date('{today}') AND {dy_filters} AND `sap`.`isPaid`=1 AND `sap`.`category_id` not in ({unwanted_categories}) GROUP BY app, app_subject ORDER BY total_usage DESC LIMIT 4;'''

    most_used = []

    results = RDS().query(sql)

    if results:
        softwares = [{
            "software": result[0],
            "subject": f'{result[1][:20]}..',  # trimming
            "usage": result[2],
        } for result in results]

    if all(key in filters for key in ("id", "grade")):
        return softwares
    else:
        for s in softwares:
            # * Here the quersets below return counts based on the payload
            app = MostUsed.objects.filter(
                **payload, software=s["software"])

            most_used.append({
                **s,
                "performance": [
                    {
                        "status": status,
                        "value": get_percent(app.filter(performance=status).count(), app.count())
                    } for status in ["excellent", "satisfactory", "needs improvement", "unsatisfactory"]
                ]
            })

        return most_used


def most_recommended_software(payload):
    filters = {**payload}

    if 'teachers' in payload:
        students = Student.objects.using('CAAP').filter(**payload).annotate(student=Concat(
            'last_name', Value(', '), 'first_name')).values_list('student', flat=True)

        if students:
            del filters['teachers__icontains']
            filters['student_name__in'] = students

    recommended = Recommender.objects.filter(**filters).exclude(software=None).values(
        "software", "subject").annotate(count=Count("software")).order_by("-count")[:4]

    return recommended
