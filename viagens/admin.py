from django.contrib import admin
from .models import Viagem, Dia, Roteiro


class RoteiroInline(admin.TabularInline):
    model = Roteiro
    extra = 3
    fields = ["turno", "descricao"]


class DiaInline(admin.TabularInline):
    model = Dia
    extra = 3
    fields = ["data", "cidade"]
    show_change_link = True


@admin.register(Viagem)
class ViagemAdmin(admin.ModelAdmin):
    list_display = ["titulo", "data_inicio", "data_fim", "criado_em"]
    search_fields = ["titulo"]
    inlines = [DiaInline]


@admin.register(Dia)
class DiaAdmin(admin.ModelAdmin):
    list_display = ["data", "cidade", "viagem"]
    list_filter = ["viagem"]
    search_fields = ["cidade", "viagem__titulo"]
    inlines = [RoteiroInline]


@admin.register(Roteiro)
class RoteiroAdmin(admin.ModelAdmin):
    list_display = ["dia", "turno", "descricao"]
    list_filter = ["turno", "dia__viagem"]
    search_fields = ["descricao"]
