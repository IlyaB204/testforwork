from django.db import models
from django.urls import reverse, NoReverseMatch

class Menu(models.Model):
    name = models.CharField(max_length=100)
    named_url = models.CharField(max_length=100, blank=True)
    menu_name = models.CharField(max_length=100)
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='parent_children'  # Уникальное имя
    )
        
    
    def __str__(self):
        return self.name

    def get_url(self):
        if self.name:
            url = reverse(self.named_url)
            return url
