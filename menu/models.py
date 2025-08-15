from django.db import models
from django.urls import reverse, NoReverseMatch

class Menu(models.Model):
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True)
    named_url = models.CharField(max_length=100, blank=True)
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='parent_children'  # Уникальное имя
    )
    child = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='child_parent'  # Уникальное имя
    )
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.parent:
            self.parent.child = self
            self.parent.save(update_fields=['child'])
        
    
    def __str__(self):
        return self.name