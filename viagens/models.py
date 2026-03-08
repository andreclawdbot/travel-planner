from django.db import models


class Viagem(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título")
    data_inicio = models.DateField(verbose_name="Data de Início")
    data_fim = models.DateField(verbose_name="Data de Fim")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Viagem"
        verbose_name_plural = "Viagens"
        ordering = ["-data_inicio"]

    def __str__(self):
        return f"{self.titulo} ({self.data_inicio} → {self.data_fim})"


class Dia(models.Model):
    viagem = models.ForeignKey(
        Viagem, on_delete=models.CASCADE, related_name="dias", verbose_name="Viagem"
    )
    data = models.DateField(verbose_name="Data")
    cidade = models.CharField(max_length=200, verbose_name="Cidade")

    class Meta:
        verbose_name = "Dia"
        verbose_name_plural = "Dias"
        ordering = ["data"]

    def __str__(self):
        return f"{self.data} — {self.cidade}"


class Roteiro(models.Model):
    TURNO_CHOICES = [
        ("manha", "🌅 Manhã"),
        ("tarde", "☀️ Tarde"),
        ("noite", "🌙 Noite"),
    ]
    dia = models.ForeignKey(
        Dia, on_delete=models.CASCADE, related_name="roteiros", verbose_name="Dia"
    )
    turno = models.CharField(
        max_length=10, choices=TURNO_CHOICES, verbose_name="Turno"
    )
    descricao = models.TextField(verbose_name="Descrição")

    class Meta:
        verbose_name = "Item do Roteiro"
        verbose_name_plural = "Roteiro"
        ordering = ["turno"]

    def __str__(self):
        return f"{self.get_turno_display()} — {self.descricao[:60]}"
