from ckeditor_uploader import forms
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from django.contrib import admin
from django.utils.safestring import mark_safe

from courses.models import Category, Course, Lesson, Tag

class BaseAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'active', 'created_at', 'updated_at']
    search_fields = ['subject', 'content']
    list_filter = ['id', 'subject', 'created_at']
    readonly_fields = ['image_view']

    def image_view(self, lesson):
        return mark_safe(f'<img src="/static/{lesson.image.name}" width="200"/>')

class CourseAdmin(BaseAdmin):

    class Media:
        pass
        # css ={
        #     'all': ('/static/css/styles.css',)
        # }

class LessonForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget)
    class Meta:
        model=Lesson
        fields = '__all__'

class LessonAdmin(BaseAdmin):
    form = LessonForm

admin.site.register(Category)
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Tag)

