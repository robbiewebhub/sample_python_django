from django.contrib.auth.models import User
from django.db import models


class Candidates(models.Model):
    districtid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    std_id = models.CharField(max_length=200, blank=True, null=True)
    first_name = models.CharField(max_length=200, blank=True, null=True)
    middle_name = models.CharField(max_length=200, blank=True, null=True)
    last_name = models.CharField(max_length=200, blank=True, null=True)
    email = models.CharField(max_length=250, blank=True, null=True)
    grade = models.CharField(max_length=512, blank=True, null=True)
    pword = models.CharField(max_length=200, blank=True, null=True)
    demographics = models.TextField(blank=True, null=True)
    studentlogin = models.IntegerField(blank=True, null=True)
    teachers = models.TextField(blank=True, null=True)
    courses = models.TextField()
    # Field name made lowercase.
    utype = models.IntegerField(db_column='uType')
    last_active = models.BigIntegerField(blank=True, null=True)
    last_app = models.CharField(max_length=512, blank=True, null=True)
    old_email = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'candidates'


class Student(models.Model):
    districtid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    std_id = models.CharField(max_length=200, blank=True, null=True)
    first_name = models.CharField(max_length=200, blank=True, null=True)
    middle_name = models.CharField(max_length=200, blank=True, null=True)
    last_name = models.CharField(max_length=200, blank=True, null=True)
    email = models.CharField(max_length=250, blank=True, null=True)
    grade = models.CharField(max_length=512, blank=True, null=True)
    pword = models.CharField(max_length=200, blank=True, null=True)
    demographics = models.TextField(blank=True, null=True)
    studentlogin = models.IntegerField(blank=True, null=True)
    teachers = models.TextField(blank=True, null=True)
    courses = models.TextField()
    # Field name made lowercase.
    utype = models.IntegerField(db_column='uType')
    user_status = models.CharField(max_length=8)
    last_active = models.BigIntegerField(blank=True, null=True)
    last_app = models.CharField(max_length=512, blank=True, null=True)
    old_email = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'student'
