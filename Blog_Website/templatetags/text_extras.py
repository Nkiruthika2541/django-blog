import re
from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter
def highlight_headings(value):
    if not value:
        return value

    # Normalize whitespace first
    value = value.replace('\r\n', '\n').replace('\r', '\n')

    # Match Title-Case headings followed by multiple spaces
    pattern = r'(?<!\w)([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z\-]+)+)(?=\s{4,})'

    result = re.sub(
        pattern,
        r'<span class="font-weight-bold text-success">\1</span>',
        value
    )

    return mark_safe(result)