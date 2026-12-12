
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from django.contrib import admin
from django import forms
from django.template.response import TemplateResponse
from django.urls import path
from django.utils.safestring import mark_safe

from courses.models import Category, Course, Lesson, Tag, Comment


class LessonForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget)

    class Meta:
        model = Lesson
        fields = '__all__'


class LessonAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'active', 'created_at']
    search_fields = ['subject']
    list_filter = ['id', 'subject', 'created_at']
    readonly_fields = ['image_view']
    form = LessonForm

    def image_view(self, lesson):
        if lesson.image:
            return mark_safe(f"<img src='/static/{lesson.image}' width='200' />")

    class Media:
        css = {
            'all': ('/static/css/styles.css', )
        }


class MyAdminSite(admin.AdminSite):
    site_header = 'eCourseApp'

    def get_urls(self):
        return [
            path('stats/', self.stats_view)
        ] + super().get_urls()

    def stats_view(self, request):
        # ... truy van thong ke
        return TemplateResponse(request, 'admin/stats.html', {
            'stats': Category.objects.all()
        })


admin_site = MyAdminSite()


admin_site.register(Category)
admin_site.register(Course)
admin_site.register(Lesson, LessonAdmin)
admin_site.register(Tag)
admin_site.register(Comment)
