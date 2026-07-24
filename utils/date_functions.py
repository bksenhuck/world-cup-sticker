from datetime import datetime as dt


def get_current_date(spacer="_"):
    """
    Returns the current date in the format YYYY-MM-DD.
    """
    return dt.now().strftime(f"%Y{spacer}%m{spacer}%d{spacer}%H{spacer}%M{spacer}%S{spacer}%f")