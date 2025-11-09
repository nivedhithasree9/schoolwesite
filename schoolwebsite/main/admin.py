from django.contrib import admin
from .models import Admission

@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'student_class', 'phone', 'email', 'address')
    search_fields = ('name', 'email', 'phone', 'student_class')
    list_filter = ('student_class',)
    from django.contrib import admin

admin.site.site_header = "SSEM School Name Administration"
admin.site.site_title = "SSEM School Admin Portal"
admin.site.index_title = "Welcome to the School Management System"