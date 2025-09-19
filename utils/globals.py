from datetime import datetime, date, timedelta


def find_first_monday(year, month):
    d = date(year, int(month), 6)
    offset = -d.weekday()
    m = d + timedelta(offset)
    return m


today = date.today()

# Years
cur_year = int(today.strftime("%Y"))
school_yr = cur_year if today >= find_first_monday(
    cur_year, 7) else cur_year - 1

# full date
new_school_yr = find_first_monday(school_yr, 7)


def get_date_from_week(week, year):
    # get the date for the Monday of the given week number and year
    monday_date = datetime.strptime(
        f"{year}-W{week}-1", "%Y-W%W-%w").date().strftime(f"%m-%d-%Y")

    return monday_date


def get_month_from_week(week, year):
    # get the date for the Monday of the given week number and year
    monday_date = datetime.strptime(
        f"{year}-W{week}-1", "%Y-W%W-%w").date()
    # get the month name from the date
    return monday_date.strftime("%B")


def performance_lvls(s):
    if s > 0:
        bands = [{'status': 'excellent', 'range': range(88, 101)}, {'status': 'satisfactory', 'range': range(70, 88)}, {
            'status': 'needs_improvement', 'range': range(55, 70)}, {'status': 'unsatisfactory', 'range': range(0, 55)}]
        return [band['status'] for band in bands if int(s * 10**2) in band['range']][0]
    return 'unsatisfactory'
