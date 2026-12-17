import uuid
from django.db import models


class CodeScanSubmission(models.Model):
    class Language(models.TextChoices):
        PYTHON = "python", "Python"
        JAVA = "java", "Java"
        JAVASCRIPT = "javascript", "JavaScript"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project_name = models.CharField(max_length=120)
    language = models.CharField(max_length=16, choices=Language.choices)
    filename = models.CharField(max_length=255)
    source_code = models.TextField()
    status = models.CharField(max_length=40, default="PENDING")
    report_json = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
