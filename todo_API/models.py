from django.db import models

# Create your models here.


class todo_table(models.Model):
    subject = models.CharField(max_length= 50)
    description = models.TextField(blank=True , null=True)
    status = models.CharField(max_length= 50,default="Pending")
    created_date = models.DateTimeField(auto_now_add= True)


    def __str__(self):
        return self.subject

