"""email templates"""

from builtins import object
class Email(object):
    """
    Data structure that contains email content data
    """
    msg_plain = """{payload}"""
    msg_html = """{payload}"""
    subject = u''
    salt = ''


class myADSTemplate(Email):
    """
    myADS email template
    """

    msg_plain = """
        SciX: Personal Email Notification Service Results
    
        {payload}
        """
    msg_html = """{payload}"""
    subject = u'SciX Email Notification'
