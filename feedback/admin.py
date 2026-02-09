from django.contrib import admin
from .models import Course, Feedback

# Register your models here.
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'instructor']
    search_fields = ['name', 'code', 'instructor']
    list_filter = ['instructor']

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'course', 'rating', 'created_at']
    search_fields = ['student_name', 'email', 'comment']
    list_filter = ['rating', 'created_at', 'course']
    readonly_fields = ['created_at', 'updated_at']