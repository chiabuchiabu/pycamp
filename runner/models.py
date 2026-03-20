from django.db import models

# Create your models here.
class Lesson(models.Model):
    title = models.CharField(max_length=200)
    objective = models.TextField()      # 學習目標
    explanation = models.TextField()    # 知識說明
    example_code = models.TextField()   # 範例
    task = models.TextField()           # 練習
    summary = models.TextField()        # 小結
    order = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.id} - {self.title}"