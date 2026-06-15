from django.db import models



class ConstructionCompany(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=255)
    title = models.CharField(null=True,blank=True)
    floors = models.SmallIntegerField()
    created = models.DateTimeField(auto_now_add=True)
    company = models.ForeignKey(ConstructionCompany,on_delete=models.CASCADE)

    def __str__(self):
        return self.name



