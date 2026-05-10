from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
import os
from .validators import validate_file_security
from django.conf import settings

def get_unique_path(instance, filename):
    "Генерирует случайное имя файла, чтобы избежать конфликтов и XSS"
    ext = filename.split('.')[-1]
    new_filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('projects/uploads/', new_filename)

class User(AbstractUser):
    #кортеж с ролями
    ROLE_CHOICES = (
        ('student','студент'),
        ('teacher','преподаватель'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    bio = models.TextField(max_length=500, blank=True, verbose_name="о себе")
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="номер телефона")
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    def __str__ (self):
        return f"{self.username}({self.get_role_display()})"
    
class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название проекта")
    description = models.TextField(verbose_name="Описание")
    # файл будет загружаттся в папку /projects
    file = models.FileField(
        upload_to=get_unique_path, 
        validators=[validate_file_security],
        help_text="Разрешены PDF, DOCX, JPG, PNG, ZIP до 500 МБ")
    preview_image = models.ImageField(upload_to='previews/', blank=True, null=True, verbose_name="превью (фото)")
    contact_info = models.CharField(max_length=100, help_text="тг или почта", blank=True)
    saved_by = models.ManyToManyField(User, related_name='saved_projects', blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    source_code_preview = models.TextField(blank=True, help_text='вставьте основной фрагмент кода сюда')
    created_at = models.DateTimeField(auto_now_add=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    def __str__ (self):
        return self.title
    
class Comment(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(verbose_name="текст комментария")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        
    def __str__ (self):
        return f"комментарий от {self.author} к {self.project}"
    
class Activity(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='Activities')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True)
    verb = models.CharField(max_length=255)#что произошло например: "опубликовал проект" 
    target_name = models.CharField(max_length=255, blank=True)#название объекта
    target_url = models.CharField(max_length=255, blank=True)#ссылка на этот объект
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created',)
        verbose_name_plural = "Activities"
