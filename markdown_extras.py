import markdown
from django import template
from django.template.defaultfilters import stringfilter

register = template.Library()


@register.filter(name='markdown')
@stringfilter
def markdown_format(text):
    return markdown.markdown(text)