from django.contrib import admin
from .models import *

# Register your models here.


class LangWebAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangWeb, LangWebAdmin)


class LangAccAdmin(admin.ModelAdmin):
    list_display = ("id", "name",)


admin.site.register(LangAcc, LangAccAdmin)


class LangAccountAdmin(admin.ModelAdmin):
    list_display = ("id", "name",)


admin.site.register(LangAccount, LangAccountAdmin)


class LangTypeAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangType, LangTypeAdmin)


class LangOrganAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangOrgan, LangOrganAdmin)


class LangSurAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangSur, LangSurAdmin)


class LangNameAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangName, LangNameAdmin)


class LangGenderAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangGender, LangGenderAdmin)


class LangNationAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(LangNation, LangNationAdmin)


class AccAdmin(admin.ModelAdmin):
    list_display = ("id", "debit", "credit")


class AccountAdmin(admin.ModelAdmin):
    list_display = ("id", "acc", "provision")


admin.site.register(Account, AccountAdmin)

admin.site.register(Acc, AccAdmin)


class PersonAdmin(admin.ModelAdmin):
    list_display = ("surname", "name", "nation",)


admin.site.register(Person, PersonAdmin)


class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("type", "name", "nation",)


admin.site.register(Organization, OrganizationAdmin)


class MarryAdmin(admin.ModelAdmin):
    list_display = ("name", "wife",)


admin.site.register(Marry, MarryAdmin)


class MarryRegiAdmin(admin.ModelAdmin):
    list_display = ("issued_by", "name",)


admin.site.register(MarryRegi, MarryRegiAdmin)


class BornAdmin(admin.ModelAdmin):
    list_display = ("number", "full_name", "parent",)


admin.site.register(Born, BornAdmin)

