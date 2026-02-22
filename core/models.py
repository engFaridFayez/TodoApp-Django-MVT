from django.db import models
import datetime

from users.models import CustomUser
STATUS_VALUES = (
    ('Done', 'Done'),
    ('Not Done', 'Not Done'),
)
# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    status = models.CharField(choices=STATUS_VALUES,default='Not Done')
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True, blank=True)


    def __str__(self):
        return self.title