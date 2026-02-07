from django.contrib import admin
from Blog_Website.models import Writer,Content,Category

# Register your models here.

admin.site.register(Writer)
admin.site.register(Content)
admin.site.register(Category)