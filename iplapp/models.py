from django.db import models


class Player(models.Model):
    BATSMAN = "BAT"
    BOWLER = "BWL"
    ALLROUNDER = "ALL"

    SPECIALIZATION_CHOICES = [
        (BATSMAN, "Batsman"),
        (BOWLER, "Bowler"),
        (ALLROUNDER, "Allrounder"),
    ]

    p_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=120)
    jersey_number = models.PositiveIntegerField()
    wickets = models.PositiveIntegerField(default=0)
    runs = models.PositiveIntegerField(default=0)
    tname = models.CharField(max_length=120)
    specialization = models.CharField(
        max_length=3,
        choices=SPECIALIZATION_CHOICES,
        default=BATSMAN,
    )
    image_url = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.tname})"
 