
from django.db import models


class Dataframes14085(models.Model):
    local_key = models.CharField(max_length=200)
    loginid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    avescore = models.FloatField(blank=True, null=True)
    predscore = models.FloatField(blank=True, null=True)
    type = models.IntegerField(blank=True, null=True)
    performance = models.CharField(max_length=100, blank=True, null=True)
    grade = models.IntegerField(blank=True, null=True)
    week = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    no_courses = models.IntegerField(blank=True, null=True)
    no_teachers = models.IntegerField(blank=True, null=True)
    ethnicity = models.IntegerField(blank=True, null=True)
    bilingual = models.IntegerField(blank=True, null=True)
    atrisk = models.IntegerField(blank=True, null=True)
    esl = models.IntegerField(blank=True, null=True)
    rti = models.IntegerField(blank=True, null=True)
    specialeducation = models.IntegerField(blank=True, null=True)
    economic_disadvantage = models.IntegerField(blank=True, null=True)
    migrant_status = models.IntegerField(blank=True, null=True)
    homeless_status = models.IntegerField(blank=True, null=True)
    section_504 = models.IntegerField(blank=True, null=True)
    gifted_talented = models.IntegerField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    abcya = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    accelerated_reader = models.FloatField(
        db_column='accelerated reader', blank=True, null=True)
    amplify = models.FloatField(blank=True, null=True)
    beable = models.FloatField(blank=True, null=True)
    bfwpub = models.FloatField(blank=True, null=True)
    brainpop = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    carnegie_learning = models.FloatField(
        db_column='carnegie learning', blank=True, null=True)
    discoveryeducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    college_board = models.FloatField(
        db_column='college board', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    decker_associates_real_life_math = models.FloatField(
        db_column='decker & associates real life math', blank=True, null=True)
    edmentum = models.FloatField(blank=True, null=True)
    educationgalaxy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    freckle_math = models.FloatField(
        db_column='freckle math', blank=True, null=True)
    generationgenius = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    hmh_ed = models.FloatField(db_column='hmh ed', blank=True, null=True)
    icev = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_learning_edgenuity = models.FloatField(
        db_column='imagine learning - edgenuity', blank=True, null=True)
    istation = models.FloatField(blank=True, null=True)
    ixl = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    ixl_math = models.FloatField(db_column='ixl math', blank=True, null=True)
    khanacademy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    lexia_core5 = models.FloatField(
        db_column='lexia core5', blank=True, null=True)
    membean = models.FloatField(blank=True, null=True)
    prodigygame = models.FloatField(blank=True, null=True)
    readworks = models.FloatField(blank=True, null=True)
    renaissance = models.FloatField(blank=True, null=True)
    scratch = models.FloatField(blank=True, null=True)
    shmoop = models.FloatField(blank=True, null=True)
    springboard = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    star_360 = models.FloatField(db_column='star 360', blank=True, null=True)
    stemscopes = models.FloatField(blank=True, null=True)
    coolmathgames = models.FloatField(blank=True, null=True)
    zearn = models.FloatField(blank=True, null=True)
    legendsoflearning = models.FloatField(blank=True, null=True)
    nitrotype = models.FloatField(blank=True, null=True)
    mathsisfun = models.FloatField(blank=True, null=True)
    getepic = models.FloatField(blank=True, null=True)
    happynumbers = models.FloatField(blank=True, null=True)
    studiesweekly = models.FloatField(blank=True, null=True)
    xtramath = models.FloatField(blank=True, null=True)
    storylineonline = models.FloatField(blank=True, null=True)
    quill = models.FloatField(blank=True, null=True)
    # Field renamed because it wasn't a valid Python identifier.
    number_99math = models.FloatField(
        db_column='99math', blank=True, null=True)
    studysync = models.FloatField(blank=True, null=True)
    mathplayground = models.FloatField(blank=True, null=True)
    edready = models.FloatField(blank=True, null=True)
    code = models.FloatField(blank=True, null=True)
    spellingcity = models.FloatField(blank=True, null=True)
    classhero = models.FloatField(blank=True, null=True)
    activelylearn = models.FloatField(blank=True, null=True)
    extrememath = models.FloatField(blank=True, null=True)
    mapmygrad = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    amplify_reading = models.FloatField(
        db_column='amplify reading', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    st_math = models.FloatField(db_column='st math', blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    accelerated_reader_renaissance_field = models.FloatField(
        db_column='accelerated reader (renaissance)', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    icev_online = models.FloatField(
        db_column='icev online', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    no_red_ink = models.FloatField(
        db_column='no red ink', blank=True, null=True)
    prodigy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    stemscopes_accelerate_learning_field = models.FloatField(
        db_column='stemscopes (accelerate learning)', blank=True, null=True)
    starfall = models.FloatField(blank=True, null=True)
    epic = models.FloatField(blank=True, null=True)
    greatminds = models.FloatField(blank=True, null=True)
    mheducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    renaissance_go = models.FloatField(
        db_column='renaissance-go', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_mypath = models.FloatField(
        db_column='imagine mypath', blank=True, null=True)
    edgenuity = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    really_great_reading = models.FloatField(
        db_column='really great reading', blank=True, null=True)
    imaginelearning = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_language_and_literacy = models.FloatField(
        db_column='imagine language and literacy', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_math_facts = models.FloatField(
        db_column='imagine math facts', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dataframes_14085'
        unique_together = (('id', 'loginid', 'school_id',
                           'subject', 'type', 'week', 'year'),)


class Dataframes14089(models.Model):
    local_key = models.CharField(max_length=200)
    loginid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    avescore = models.FloatField(blank=True, null=True)
    predscore = models.FloatField(blank=True, null=True)
    type = models.IntegerField(blank=True, null=True)
    performance = models.CharField(max_length=100, blank=True, null=True)
    grade = models.IntegerField(blank=True, null=True)
    week = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    no_courses = models.IntegerField(blank=True, null=True)
    no_teachers = models.IntegerField(blank=True, null=True)
    ethnicity = models.IntegerField(blank=True, null=True)
    bilingual = models.IntegerField(blank=True, null=True)
    atrisk = models.IntegerField(blank=True, null=True)
    esl = models.IntegerField(blank=True, null=True)
    rti = models.IntegerField(blank=True, null=True)
    specialeducation = models.IntegerField(blank=True, null=True)
    economic_disadvantage = models.IntegerField(blank=True, null=True)
    migrant_status = models.IntegerField(blank=True, null=True)
    homeless_status = models.IntegerField(blank=True, null=True)
    section_504 = models.IntegerField(blank=True, null=True)
    gifted_talented = models.IntegerField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    abcya = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    accelerated_reader = models.FloatField(
        db_column='accelerated reader', blank=True, null=True)
    amplify = models.FloatField(blank=True, null=True)
    beable = models.FloatField(blank=True, null=True)
    bfwpub = models.FloatField(blank=True, null=True)
    brainpop = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    carnegie_learning = models.FloatField(
        db_column='carnegie learning', blank=True, null=True)
    discoveryeducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    college_board = models.FloatField(
        db_column='college board', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    decker_associates_real_life_math = models.FloatField(
        db_column='decker & associates real life math', blank=True, null=True)
    edmentum = models.FloatField(blank=True, null=True)
    educationgalaxy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    freckle_math = models.FloatField(
        db_column='freckle math', blank=True, null=True)
    generationgenius = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    hmh_ed = models.FloatField(db_column='hmh ed', blank=True, null=True)
    icev = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_learning_edgenuity = models.FloatField(
        db_column='imagine learning - edgenuity', blank=True, null=True)
    istation = models.FloatField(blank=True, null=True)
    ixl = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    ixl_math = models.FloatField(db_column='ixl math', blank=True, null=True)
    khanacademy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    lexia_core5 = models.FloatField(
        db_column='lexia core5', blank=True, null=True)
    membean = models.FloatField(blank=True, null=True)
    prodigygame = models.FloatField(blank=True, null=True)
    readworks = models.FloatField(blank=True, null=True)
    renaissance = models.FloatField(blank=True, null=True)
    scratch = models.FloatField(blank=True, null=True)
    shmoop = models.FloatField(blank=True, null=True)
    springboard = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    star_360 = models.FloatField(db_column='star 360', blank=True, null=True)
    stemscopes = models.FloatField(blank=True, null=True)
    coolmathgames = models.FloatField(blank=True, null=True)
    zearn = models.FloatField(blank=True, null=True)
    legendsoflearning = models.FloatField(blank=True, null=True)
    nitrotype = models.FloatField(blank=True, null=True)
    mathsisfun = models.FloatField(blank=True, null=True)
    getepic = models.FloatField(blank=True, null=True)
    happynumbers = models.FloatField(blank=True, null=True)
    studiesweekly = models.FloatField(blank=True, null=True)
    xtramath = models.FloatField(blank=True, null=True)
    storylineonline = models.FloatField(blank=True, null=True)
    quill = models.FloatField(blank=True, null=True)
    # Field renamed because it wasn't a valid Python identifier.
    number_99math = models.FloatField(
        db_column='99math', blank=True, null=True)
    studysync = models.FloatField(blank=True, null=True)
    mathplayground = models.FloatField(blank=True, null=True)
    edready = models.FloatField(blank=True, null=True)
    code = models.FloatField(blank=True, null=True)
    spellingcity = models.FloatField(blank=True, null=True)
    classhero = models.FloatField(blank=True, null=True)
    activelylearn = models.FloatField(blank=True, null=True)
    extrememath = models.FloatField(blank=True, null=True)
    mapmygrad = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    amplify_reading = models.FloatField(
        db_column='amplify reading', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    st_math = models.FloatField(db_column='st math', blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    accelerated_reader_renaissance_field = models.FloatField(
        db_column='accelerated reader (renaissance)', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    icev_online = models.FloatField(
        db_column='icev online', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    no_red_ink = models.FloatField(
        db_column='no red ink', blank=True, null=True)
    prodigy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    stemscopes_accelerate_learning_field = models.FloatField(
        db_column='stemscopes (accelerate learning)', blank=True, null=True)
    starfall = models.FloatField(blank=True, null=True)
    epic = models.FloatField(blank=True, null=True)
    greatminds = models.FloatField(blank=True, null=True)
    mheducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    renaissance_go = models.FloatField(
        db_column='renaissance-go', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_mypath = models.FloatField(
        db_column='imagine mypath', blank=True, null=True)
    edgenuity = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    really_great_reading = models.FloatField(
        db_column='really great reading', blank=True, null=True)
    imaginelearning = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_language_and_literacy = models.FloatField(
        db_column='imagine language and literacy', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_math_facts = models.FloatField(
        db_column='imagine math facts', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dataframes_14089'
        unique_together = (('id', 'loginid', 'school_id',
                           'subject', 'type', 'week', 'year'),)


class Dataframes14094(models.Model):
    local_key = models.CharField(max_length=200)
    loginid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    avescore = models.FloatField(blank=True, null=True)
    predscore = models.FloatField(blank=True, null=True)
    type = models.IntegerField(blank=True, null=True)
    performance = models.CharField(max_length=100, blank=True, null=True)
    grade = models.IntegerField(blank=True, null=True)
    week = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    no_courses = models.IntegerField(blank=True, null=True)
    no_teachers = models.IntegerField(blank=True, null=True)
    ethnicity = models.IntegerField(blank=True, null=True)
    bilingual = models.IntegerField(blank=True, null=True)
    atrisk = models.IntegerField(blank=True, null=True)
    esl = models.IntegerField(blank=True, null=True)
    rti = models.IntegerField(blank=True, null=True)
    specialeducation = models.IntegerField(blank=True, null=True)
    economic_disadvantage = models.IntegerField(blank=True, null=True)
    migrant_status = models.IntegerField(blank=True, null=True)
    homeless_status = models.IntegerField(blank=True, null=True)
    section_504 = models.IntegerField(blank=True, null=True)
    gifted_talented = models.IntegerField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    abcya = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    accelerated_reader = models.FloatField(
        db_column='accelerated reader', blank=True, null=True)
    amplify = models.FloatField(blank=True, null=True)
    beable = models.FloatField(blank=True, null=True)
    bfwpub = models.FloatField(blank=True, null=True)
    brainpop = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    carnegie_learning = models.FloatField(
        db_column='carnegie learning', blank=True, null=True)
    discoveryeducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    college_board = models.FloatField(
        db_column='college board', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    decker_associates_real_life_math = models.FloatField(
        db_column='decker & associates real life math', blank=True, null=True)
    edmentum = models.FloatField(blank=True, null=True)
    educationgalaxy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    freckle_math = models.FloatField(
        db_column='freckle math', blank=True, null=True)
    generationgenius = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    hmh_ed = models.FloatField(db_column='hmh ed', blank=True, null=True)
    icev = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_learning_edgenuity = models.FloatField(
        db_column='imagine learning - edgenuity', blank=True, null=True)
    istation = models.FloatField(blank=True, null=True)
    ixl = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    ixl_math = models.FloatField(db_column='ixl math', blank=True, null=True)
    khanacademy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    lexia_core5 = models.FloatField(
        db_column='lexia core5', blank=True, null=True)
    membean = models.FloatField(blank=True, null=True)
    prodigygame = models.FloatField(blank=True, null=True)
    readworks = models.FloatField(blank=True, null=True)
    renaissance = models.FloatField(blank=True, null=True)
    scratch = models.FloatField(blank=True, null=True)
    shmoop = models.FloatField(blank=True, null=True)
    springboard = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    star_360 = models.FloatField(db_column='star 360', blank=True, null=True)
    stemscopes = models.FloatField(blank=True, null=True)
    coolmathgames = models.FloatField(blank=True, null=True)
    zearn = models.FloatField(blank=True, null=True)
    legendsoflearning = models.FloatField(blank=True, null=True)
    nitrotype = models.FloatField(blank=True, null=True)
    mathsisfun = models.FloatField(blank=True, null=True)
    getepic = models.FloatField(blank=True, null=True)
    happynumbers = models.FloatField(blank=True, null=True)
    studiesweekly = models.FloatField(blank=True, null=True)
    xtramath = models.FloatField(blank=True, null=True)
    storylineonline = models.FloatField(blank=True, null=True)
    quill = models.FloatField(blank=True, null=True)
    # Field renamed because it wasn't a valid Python identifier.
    number_99math = models.FloatField(
        db_column='99math', blank=True, null=True)
    studysync = models.FloatField(blank=True, null=True)
    mathplayground = models.FloatField(blank=True, null=True)
    edready = models.FloatField(blank=True, null=True)
    code = models.FloatField(blank=True, null=True)
    spellingcity = models.FloatField(blank=True, null=True)
    classhero = models.FloatField(blank=True, null=True)
    activelylearn = models.FloatField(blank=True, null=True)
    extrememath = models.FloatField(blank=True, null=True)
    mapmygrad = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    amplify_reading = models.FloatField(
        db_column='amplify reading', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    st_math = models.FloatField(db_column='st math', blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    accelerated_reader_renaissance_field = models.FloatField(
        db_column='accelerated reader (renaissance)', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    icev_online = models.FloatField(
        db_column='icev online', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    no_red_ink = models.FloatField(
        db_column='no red ink', blank=True, null=True)
    prodigy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    stemscopes_accelerate_learning_field = models.FloatField(
        db_column='stemscopes (accelerate learning)', blank=True, null=True)
    starfall = models.FloatField(blank=True, null=True)
    epic = models.FloatField(blank=True, null=True)
    greatminds = models.FloatField(blank=True, null=True)
    mheducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    renaissance_go = models.FloatField(
        db_column='renaissance-go', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_mypath = models.FloatField(
        db_column='imagine mypath', blank=True, null=True)
    edgenuity = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    really_great_reading = models.FloatField(
        db_column='really great reading', blank=True, null=True)
    imaginelearning = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_language_and_literacy = models.FloatField(
        db_column='imagine language and literacy', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_math_facts = models.FloatField(
        db_column='imagine math facts', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dataframes_14094'
        unique_together = (('id', 'loginid', 'school_id',
                           'subject', 'type', 'week', 'year'),)


class Dataframes14095(models.Model):
    local_key = models.CharField(max_length=200)
    loginid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    avescore = models.FloatField(blank=True, null=True)
    predscore = models.FloatField(blank=True, null=True)
    type = models.IntegerField(blank=True, null=True)
    performance = models.CharField(max_length=100, blank=True, null=True)
    grade = models.IntegerField(blank=True, null=True)
    week = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    no_courses = models.IntegerField(blank=True, null=True)
    no_teachers = models.IntegerField(blank=True, null=True)
    ethnicity = models.IntegerField(blank=True, null=True)
    bilingual = models.IntegerField(blank=True, null=True)
    atrisk = models.IntegerField(blank=True, null=True)
    esl = models.IntegerField(blank=True, null=True)
    rti = models.IntegerField(blank=True, null=True)
    specialeducation = models.IntegerField(blank=True, null=True)
    economic_disadvantage = models.IntegerField(blank=True, null=True)
    migrant_status = models.IntegerField(blank=True, null=True)
    homeless_status = models.IntegerField(blank=True, null=True)
    section_504 = models.IntegerField(blank=True, null=True)
    gifted_talented = models.IntegerField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    abcya = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    accelerated_reader = models.FloatField(
        db_column='accelerated reader', blank=True, null=True)
    amplify = models.FloatField(blank=True, null=True)
    beable = models.FloatField(blank=True, null=True)
    bfwpub = models.FloatField(blank=True, null=True)
    brainpop = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    carnegie_learning = models.FloatField(
        db_column='carnegie learning', blank=True, null=True)
    discoveryeducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    college_board = models.FloatField(
        db_column='college board', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    decker_associates_real_life_math = models.FloatField(
        db_column='decker & associates real life math', blank=True, null=True)
    edmentum = models.FloatField(blank=True, null=True)
    educationgalaxy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    freckle_math = models.FloatField(
        db_column='freckle math', blank=True, null=True)
    generationgenius = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    hmh_ed = models.FloatField(db_column='hmh ed', blank=True, null=True)
    icev = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_learning_edgenuity = models.FloatField(
        db_column='imagine learning - edgenuity', blank=True, null=True)
    istation = models.FloatField(blank=True, null=True)
    ixl = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    ixl_math = models.FloatField(db_column='ixl math', blank=True, null=True)
    khanacademy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    lexia_core5 = models.FloatField(
        db_column='lexia core5', blank=True, null=True)
    membean = models.FloatField(blank=True, null=True)
    prodigygame = models.FloatField(blank=True, null=True)
    readworks = models.FloatField(blank=True, null=True)
    renaissance = models.FloatField(blank=True, null=True)
    scratch = models.FloatField(blank=True, null=True)
    shmoop = models.FloatField(blank=True, null=True)
    springboard = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    star_360 = models.FloatField(db_column='star 360', blank=True, null=True)
    stemscopes = models.FloatField(blank=True, null=True)
    coolmathgames = models.FloatField(blank=True, null=True)
    zearn = models.FloatField(blank=True, null=True)
    legendsoflearning = models.FloatField(blank=True, null=True)
    nitrotype = models.FloatField(blank=True, null=True)
    mathsisfun = models.FloatField(blank=True, null=True)
    getepic = models.FloatField(blank=True, null=True)
    happynumbers = models.FloatField(blank=True, null=True)
    studiesweekly = models.FloatField(blank=True, null=True)
    xtramath = models.FloatField(blank=True, null=True)
    storylineonline = models.FloatField(blank=True, null=True)
    quill = models.FloatField(blank=True, null=True)
    # Field renamed because it wasn't a valid Python identifier.
    number_99math = models.FloatField(
        db_column='99math', blank=True, null=True)
    studysync = models.FloatField(blank=True, null=True)
    mathplayground = models.FloatField(blank=True, null=True)
    edready = models.FloatField(blank=True, null=True)
    code = models.FloatField(blank=True, null=True)
    spellingcity = models.FloatField(blank=True, null=True)
    classhero = models.FloatField(blank=True, null=True)
    activelylearn = models.FloatField(blank=True, null=True)
    extrememath = models.FloatField(blank=True, null=True)
    mapmygrad = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    amplify_reading = models.FloatField(
        db_column='amplify reading', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    st_math = models.FloatField(db_column='st math', blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    accelerated_reader_renaissance_field = models.FloatField(
        db_column='accelerated reader (renaissance)', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    icev_online = models.FloatField(
        db_column='icev online', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    no_red_ink = models.FloatField(
        db_column='no red ink', blank=True, null=True)
    prodigy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    stemscopes_accelerate_learning_field = models.FloatField(
        db_column='stemscopes (accelerate learning)', blank=True, null=True)
    starfall = models.FloatField(blank=True, null=True)
    epic = models.FloatField(blank=True, null=True)
    greatminds = models.FloatField(blank=True, null=True)
    mheducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    renaissance_go = models.FloatField(
        db_column='renaissance-go', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_mypath = models.FloatField(
        db_column='imagine mypath', blank=True, null=True)
    edgenuity = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    really_great_reading = models.FloatField(
        db_column='really great reading', blank=True, null=True)
    imaginelearning = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_language_and_literacy = models.FloatField(
        db_column='imagine language and literacy', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_math_facts = models.FloatField(
        db_column='imagine math facts', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dataframes_14095'
        unique_together = (('id', 'loginid', 'school_id',
                           'subject', 'type', 'week', 'year'),)


class Dataframes14096(models.Model):
    local_key = models.CharField(max_length=200)
    loginid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    avescore = models.FloatField(blank=True, null=True)
    predscore = models.FloatField(blank=True, null=True)
    type = models.IntegerField(blank=True, null=True)
    performance = models.CharField(max_length=100, blank=True, null=True)
    grade = models.IntegerField(blank=True, null=True)
    week = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    no_courses = models.IntegerField(blank=True, null=True)
    no_teachers = models.IntegerField(blank=True, null=True)
    ethnicity = models.IntegerField(blank=True, null=True)
    bilingual = models.IntegerField(blank=True, null=True)
    atrisk = models.IntegerField(blank=True, null=True)
    esl = models.IntegerField(blank=True, null=True)
    rti = models.IntegerField(blank=True, null=True)
    specialeducation = models.IntegerField(blank=True, null=True)
    economic_disadvantage = models.IntegerField(blank=True, null=True)
    migrant_status = models.IntegerField(blank=True, null=True)
    homeless_status = models.IntegerField(blank=True, null=True)
    section_504 = models.IntegerField(blank=True, null=True)
    gifted_talented = models.IntegerField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    abcya = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    accelerated_reader = models.FloatField(
        db_column='accelerated reader', blank=True, null=True)
    amplify = models.FloatField(blank=True, null=True)
    beable = models.FloatField(blank=True, null=True)
    bfwpub = models.FloatField(blank=True, null=True)
    brainpop = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    carnegie_learning = models.FloatField(
        db_column='carnegie learning', blank=True, null=True)
    discoveryeducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    college_board = models.FloatField(
        db_column='college board', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    decker_associates_real_life_math = models.FloatField(
        db_column='decker & associates real life math', blank=True, null=True)
    edmentum = models.FloatField(blank=True, null=True)
    educationgalaxy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    freckle_math = models.FloatField(
        db_column='freckle math', blank=True, null=True)
    generationgenius = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    hmh_ed = models.FloatField(db_column='hmh ed', blank=True, null=True)
    icev = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_learning_edgenuity = models.FloatField(
        db_column='imagine learning - edgenuity', blank=True, null=True)
    istation = models.FloatField(blank=True, null=True)
    ixl = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    ixl_math = models.FloatField(db_column='ixl math', blank=True, null=True)
    khanacademy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    lexia_core5 = models.FloatField(
        db_column='lexia core5', blank=True, null=True)
    membean = models.FloatField(blank=True, null=True)
    prodigygame = models.FloatField(blank=True, null=True)
    readworks = models.FloatField(blank=True, null=True)
    renaissance = models.FloatField(blank=True, null=True)
    scratch = models.FloatField(blank=True, null=True)
    shmoop = models.FloatField(blank=True, null=True)
    springboard = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    star_360 = models.FloatField(db_column='star 360', blank=True, null=True)
    stemscopes = models.FloatField(blank=True, null=True)
    coolmathgames = models.FloatField(blank=True, null=True)
    zearn = models.FloatField(blank=True, null=True)
    legendsoflearning = models.FloatField(blank=True, null=True)
    nitrotype = models.FloatField(blank=True, null=True)
    mathsisfun = models.FloatField(blank=True, null=True)
    getepic = models.FloatField(blank=True, null=True)
    happynumbers = models.FloatField(blank=True, null=True)
    studiesweekly = models.FloatField(blank=True, null=True)
    xtramath = models.FloatField(blank=True, null=True)
    storylineonline = models.FloatField(blank=True, null=True)
    quill = models.FloatField(blank=True, null=True)
    # Field renamed because it wasn't a valid Python identifier.
    number_99math = models.FloatField(
        db_column='99math', blank=True, null=True)
    studysync = models.FloatField(blank=True, null=True)
    mathplayground = models.FloatField(blank=True, null=True)
    edready = models.FloatField(blank=True, null=True)
    code = models.FloatField(blank=True, null=True)
    spellingcity = models.FloatField(blank=True, null=True)
    classhero = models.FloatField(blank=True, null=True)
    activelylearn = models.FloatField(blank=True, null=True)
    extrememath = models.FloatField(blank=True, null=True)
    mapmygrad = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    amplify_reading = models.FloatField(
        db_column='amplify reading', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    st_math = models.FloatField(db_column='st math', blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    accelerated_reader_renaissance_field = models.FloatField(
        db_column='accelerated reader (renaissance)', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    icev_online = models.FloatField(
        db_column='icev online', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    no_red_ink = models.FloatField(
        db_column='no red ink', blank=True, null=True)
    prodigy = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    stemscopes_accelerate_learning_field = models.FloatField(
        db_column='stemscopes (accelerate learning)', blank=True, null=True)
    starfall = models.FloatField(blank=True, null=True)
    epic = models.FloatField(blank=True, null=True)
    greatminds = models.FloatField(blank=True, null=True)
    mheducation = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    renaissance_go = models.FloatField(
        db_column='renaissance-go', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_mypath = models.FloatField(
        db_column='imagine mypath', blank=True, null=True)
    edgenuity = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    really_great_reading = models.FloatField(
        db_column='really great reading', blank=True, null=True)
    imaginelearning = models.FloatField(blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_language_and_literacy = models.FloatField(
        db_column='imagine language and literacy', blank=True, null=True)
    # Field renamed to remove unsuitable characters.
    imagine_math_facts = models.FloatField(
        db_column='imagine math facts', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dataframes_14096'
        unique_together = (('id', 'loginid', 'school_id',
                           'subject', 'type', 'week', 'year'),)


class MostUsed(models.Model):
    districtid = models.IntegerField(blank=True, null=True)
    school_id = models.IntegerField(blank=True, null=True)
    student_name = models.CharField(max_length=100, blank=True, null=True)
    loginid = models.IntegerField(blank=True, null=True)
    grade = models.IntegerField(blank=True, null=True)
    avescore = models.FloatField(blank=True, null=True)
    performance = models.CharField(max_length=100, blank=True, null=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    software_i = models.IntegerField(blank=True, null=True)
    software = models.CharField(max_length=100, blank=True, null=True)
    software_subject = models.CharField(max_length=100, blank=True, null=True)
    usage = models.FloatField(blank=True, null=True)
    week = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'most_used'
        unique_together = (('districtid', 'school_id', 'student_name',
                           'grade', 'subject', 'software_i', 'week', 'year'),)


class Recommender(models.Model):
    districtid = models.IntegerField()
    school_id = models.IntegerField(blank=True, null=True)
    student_name = models.CharField(max_length=150)
    loginid = models.IntegerField(blank=True, null=True)
    grade = models.IntegerField()
    subject = models.CharField(max_length=100, blank=True, null=True)
    software_i = models.IntegerField(blank=True, null=True)
    software = models.CharField(max_length=100, blank=True, null=True)
    usage = models.FloatField(blank=True, null=True)
    predscore = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'recommender'
        unique_together = (('districtid', 'school_id', 'student_name',
                           'grade', 'subject', 'software_i', 'software', 'usage'),)


class StudentsApps(models.Model):
    districtid = models.PositiveIntegerField()
    appname = models.CharField(max_length=1024, blank=True, null=True)
    category_id = models.PositiveIntegerField()
    parent_id = models.CharField(max_length=200, blank=True, null=True)
    applogo = models.TextField(blank=True, null=True)
    appversion = models.CharField(max_length=255, blank=True, null=True)
    # Field name made lowercase. This field type is a guess.
    ispaid = models.TextField(db_column='isPaid')
    details = models.TextField(blank=True, null=True)
    purchase_price = models.BigIntegerField(blank=True, null=True)
    total_students = models.PositiveIntegerField(blank=True, null=True)
    cost_per_students = models.CharField(max_length=255, blank=True, null=True)
    anticipated_usage = models.CharField(max_length=255, blank=True, null=True)
    software_start_date = models.CharField(
        max_length=255, blank=True, null=True)
    software_end_date = models.CharField(max_length=255, blank=True, null=True)
    school_start_time = models.CharField(max_length=255, blank=True, null=True)
    school_end_time = models.CharField(max_length=255, blank=True, null=True)
    subject = models.TextField(blank=True, null=True)
    # Field name made lowercase.
    use = models.TextField(db_column='Use', blank=True, null=True)
    browser = models.PositiveIntegerField(blank=True, null=True)
    tunnel = models.PositiveIntegerField(blank=True, null=True)
    # Field name made lowercase.
    tunneldate = models.DateTimeField(
        db_column='tunnelDate', blank=True, null=True)
    # Field name made lowercase.
    emailnotifications = models.CharField(
        db_column='Emailnotifications', max_length=500, blank=True, null=True)
    blacklist = models.PositiveIntegerField(blank=True, null=True)
    webapp = models.PositiveIntegerField(blank=True, null=True)
    # Field name made lowercase.
    schoolid = models.PositiveIntegerField(db_column='schoolId')
    # Field name made lowercase.
    utype = models.PositiveIntegerField(db_column='uType')
    # Field name made lowercase.
    isprocesseddata = models.PositiveIntegerField(db_column='isProcessedData')
    has_usage = models.TextField()  # This field type is a guess.

    class Meta:
        managed = False
        db_table = 'students_apps'


class StudentAppsAnalyticsDetails(models.Model):
    appid = models.PositiveIntegerField()
    analytics_oldappid = models.IntegerField()
    date = models.DateField()
    usage = models.IntegerField()
    districtid = models.PositiveIntegerField()
    schoolid = models.PositiveIntegerField()
    # Field name made lowercase.
    utype = models.PositiveIntegerField(db_column='uType')
    # Field name made lowercase.
    browserappid = models.PositiveIntegerField(db_column='browserAppId')

    class Meta:
        managed = False
        db_table = 'student_apps_analytics_details'
