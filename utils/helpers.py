import re


def validate_ip(ip):

    pattern = (
        r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$"
    )

    return bool(
        re.match(pattern, ip)
    )