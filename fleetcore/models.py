from django.db import models

class Conducteur(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    permis = models.CharField(max_length=50)
    telephone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nom} {self.prenom}"


class Vehicule(models.Model):
    immatriculation = models.CharField(max_length=20)
    marque = models.CharField(max_length=50)
    modele = models.CharField(max_length=50)
    annee = models.IntegerField()
    kilometrage = models.IntegerField()
    statut = models.CharField(max_length=50)  # disponible, en maintenance...

    def __str__(self):
        return self.immatriculation


class Affectation(models.Model):
    conducteur = models.ForeignKey(Conducteur, on_delete=models.CASCADE)
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField(null=True, blank=True)


class Maintenance(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE)
    description = models.TextField()
    date = models.DateField()
    cout = models.FloatField()