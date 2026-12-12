from ckeditor.fields import RichTextField
from django.contrib.auth.models import AbstractUser
from django.db import models
from cloudinary.models import CloudinaryField

class User(AbstractUser):
    avatar = CloudinaryField(null=True)

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    class Meta:
        abstract = True

class Category(BaseModel):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Course(BaseModel):
    subject = models.CharField(max_length=200)
    description = models.TextField(null=True)
    # image = models.ImageField(upload_to='courses/%Y/%m')
    image = CloudinaryField(null=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    def __str__(self):
        return self.subject

    class Meta:
        unique_together = ('subject', 'category')

class Lesson(BaseModel):
    subject = models.CharField(max_length=200)
    content = RichTextField()
    # image = models.ImageField(upload_to='lessons/%Y/%m')
    image = CloudinaryField(null=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    tags = models.ManyToManyField('Tag')
    def __str__(self):
        return self.subject

class Tag(BaseModel):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name


class Interaction(BaseModel):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    class Meta:
        abstract = True

class Comment(Interaction):
    content = models.TextField(null=False)

    def __str__(self):
        return self.content

class Like(Interaction):
    class Meta:
        unique_together = ('lesson','user')