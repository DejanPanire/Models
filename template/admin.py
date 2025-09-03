from django.contrib import admin
from template.models import employee

class employeeadmin(admin.ModelAdmin):
    list_display= ['nombre','email','fono']
# Register your models here.
admin.site.register(employee,employeeadmin)
