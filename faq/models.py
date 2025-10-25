from django.db import models

class FAQ(models.Model):
    question = models.TextField()
    answer = models.TextField()
    embedding = models.JSONField(null=True, blank=True)

    def __str__(self):
        return self.question[:50]

