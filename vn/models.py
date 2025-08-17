from django.db import models


# Create your models here.
class LangWeb(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return str(self.name)


class LangAcc(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.id} {self.name}"


class LangAccount(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return str(self.name)


class LangType(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return str(self.name)


class LangOrgan(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return str(self.name)


class LangSur(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return str(self.name)


class LangName(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return str(self.name)


class LangGender(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return str(self.name)


class LangNation(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return str(self.name)


class Acc(models.Model):
    debit = models.ForeignKey(LangAcc, null=True, on_delete=models.SET_NULL)
    credit = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return f"{self.debit} {self.credit}"


class Account(models.Model):
    acc = models.ForeignKey(LangAccount, null=True, on_delete=models.SET_NULL)
    provision = models.ForeignKey(Acc, null=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.acc} {self.provision}"


class Organization(models.Model):
    type = models.ForeignKey(LangType, null=True, on_delete=models.SET_NULL)
    name = models.ForeignKey(LangOrgan, null=True, on_delete=models.SET_NULL)
    nation = models.ForeignKey(LangNation, null=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.type} {self.name}"


class Person(models.Model):
    surname = models.ForeignKey(LangSur, null=True, on_delete=models.SET_NULL)
    name = models.ForeignKey(LangName, null=True, on_delete=models.SET_NULL)
    gender = models.ForeignKey(LangGender, null=True, on_delete=models.SET_NULL)
    born_day = models.DateField(null=True, blank=True)
    die_day = models.DateField(null=True, blank=True)
    nation = models.ForeignKey(LangNation, null=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.surname} {self.name} {self.gender} {self.born_day}"


class Marry(models.Model):
    # number = models.CharField(max_length=50, null=True)
    # date_issued = models.DateField(null=True, blank=True)
    # issued_by = models.ForeignKey(Organization, null=True, on_delete=models.SET_NULL)
    name = models.ForeignKey(Person, null=True, on_delete=models.SET_NULL)
    wife = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return f"{self.name} {self.wife}"


class MarryRegi(models.Model):
    number = models.CharField(max_length=50, null=True)
    date_issued = models.DateField(null=True, blank=True)
    issued_by = models.ForeignKey(Organization, null=True, on_delete=models.SET_NULL)
    name = models.OneToOneField(Marry, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.issued_by} {self.name}"


class Born(models.Model):
    number = models.CharField(max_length=50, null=True)
    date_issued = models.DateField(null=True, blank=True)
    issued_by = models.ForeignKey(Organization, null=True, on_delete=models.SET_NULL)
    full_name = models.OneToOneField(Person, null=True, on_delete=models.CASCADE)
    parent = models.ForeignKey(Marry, null=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.number} {self.full_name} {self.parent}"

