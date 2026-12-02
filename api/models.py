# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class VivClima(models.Model):
    cli_id = models.AutoField(primary_key=True, db_comment='Id')
    cli_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_clima'


class VivComunidad(models.Model):
    com_id = models.AutoField(primary_key=True, db_comment='Id')
    com_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_comunidad'


class VivCorteza(models.Model):
    cor_id = models.AutoField(primary_key=True, db_comment='Id')
    cor_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_corteza'


class VivFertilizacion(models.Model):
    fer_id = models.AutoField(primary_key=True, db_comment='Id')
    fer_fecha = models.DateField(db_comment='Fecha')
    fer_fkplanta = models.ForeignKey('VivPlanta', models.DO_NOTHING, db_column='fer_fkplanta', db_comment='Planta')
    fer_fertilizante = models.CharField(max_length=255, db_comment='Fertilizante')
    fer_cantidad = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Cantidad')

    class Meta:
        managed = False
        db_table = 'viv_fertilizacion'


class VivHabitat(models.Model):
    hab_id = models.AutoField(primary_key=True, db_comment='Id')
    hab_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_habitat'


class VivInventario(models.Model):
    inv_id = models.AutoField(primary_key=True, db_comment='Id')
    inv_nombre = models.CharField(max_length=255, db_comment='Nombre')
    inv_cantidadmortalidad = models.IntegerField(db_column='inv_cantidadMortalidad', db_comment='CantidadMortalidad')  # Field name made lowercase.
    inv_cantidadsupervivencia = models.IntegerField(db_column='inv_cantidadSupervivencia', db_comment='CantidadSupervivencia')  # Field name made lowercase.
    inv_fecha = models.DateField(db_comment='Fecha')
    inv_fkparcela = models.ForeignKey('VivParcela', models.DO_NOTHING, db_column='inv_fkparcela', db_comment='Parcela')

    class Meta:
        managed = False
        db_table = 'viv_inventario'


class VivLimpieza(models.Model):
    lim_id = models.AutoField(primary_key=True, db_comment='Id')
    lim_fecha = models.DateField(db_comment='Fecha')
    lim_fkplanta = models.ForeignKey('VivPlanta', models.DO_NOTHING, db_column='lim_fkplanta', db_comment='Planta')
    lim_tipolimpieza = models.CharField(db_column='lim_tipoLimpieza', max_length=255, db_comment='TipoLimpieza')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'viv_limpieza'


class VivMaterial(models.Model):
    mat_id = models.AutoField(primary_key=True, db_comment='Id')
    mat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_material'


class VivMonitoreo(models.Model):
    mon_id = models.AutoField(primary_key=True, db_comment='Id')
    mon_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mon_fechatrasplante = models.DateField(db_column='mon_fechaTrasplante', db_comment='FechaTrasplante')  # Field name made lowercase.
    mon_crecimiento = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Crecimiento')
    mon_fechaentrega = models.DateField(db_column='mon_fechaEntrega', db_comment='FechaEntrega')  # Field name made lowercase.
    mon_observacion = models.CharField(max_length=255, db_comment='Observacion')
    mon_fkplanta = models.ForeignKey('VivPlanta', models.DO_NOTHING, db_column='mon_fkplanta', db_comment='Planta')

    class Meta:
        managed = False
        db_table = 'viv_monitoreo'


class VivParcela(models.Model):
    par_id = models.AutoField(primary_key=True, db_comment='Id')
    par_nombre = models.CharField(max_length=255, db_comment='Nombre')
    par_cantidadhectarea = models.IntegerField(db_column='par_cantidadHectarea', db_comment='CantidadHectarea')  # Field name made lowercase.
    par_fksuelo = models.ForeignKey('VivSuelo', models.DO_NOTHING, db_column='par_fksuelo', db_comment='Suelo')
    par_fksembrador = models.ForeignKey('VivSembrador', models.DO_NOTHING, db_column='par_fksembrador', db_comment='Sembrador')
    par_fkcomunidad = models.ForeignKey(VivComunidad, models.DO_NOTHING, db_column='par_fkcomunidad', db_comment='Comunidad')

    class Meta:
        managed = False
        db_table = 'viv_parcela'


class VivPlanta(models.Model):
    pla_id = models.AutoField(primary_key=True, db_comment='Id')
    pla_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pla_altura = models.IntegerField(db_comment='Altura')
    pla_desarrollo = models.IntegerField(db_comment='Desarrollo')
    pla_fkhabitat = models.ForeignKey(VivHabitat, models.DO_NOTHING, db_column='pla_fkhabitat', db_comment='Habitat')
    pla_flor = models.CharField(max_length=255, db_comment='Flor')
    pla_fruto = models.CharField(max_length=255, db_comment='Fruto')
    pla_fkclima = models.ForeignKey(VivClima, models.DO_NOTHING, db_column='pla_fkclima', db_comment='Clima')
    pla_fktipoplanta = models.ForeignKey('VivTipoPlanta', models.DO_NOTHING, db_column='pla_fktipoPlanta', db_comment='TipoPlanta')  # Field name made lowercase.
    pla_fkparcela = models.ForeignKey(VivParcela, models.DO_NOTHING, db_column='pla_fkparcela', db_comment='Parcela')
    pla_fksembrador = models.ForeignKey('VivSembrador', models.DO_NOTHING, db_column='pla_fksembrador', db_comment='Sembrador')
    pla_fkcorteza = models.ForeignKey(VivCorteza, models.DO_NOTHING, db_column='pla_fkcorteza', db_comment='Corteza')

    class Meta:
        managed = False
        db_table = 'viv_planta'


class VivRegistroAsistencia(models.Model):
    regasi_id = models.AutoField(primary_key=True, db_comment='Id')
    regasi_fecha = models.DateField(db_comment='Fecha')
    regasi_motivoausencia = models.CharField(db_column='regasi_motivoAusencia', max_length=255, db_comment='MotivoAusencia')  # Field name made lowercase.
    regasi_justificada = models.IntegerField(db_comment='Justificada')
    regasi_pagofalta = models.DecimalField(db_column='regasi_pagoFalta', max_digits=12, decimal_places=2, db_comment='PagoFalta')  # Field name made lowercase.
    regasi_fksembrador = models.ForeignKey('VivSembrador', models.DO_NOTHING, db_column='regasi_fksembrador', db_comment='Sembrador')
    regasi_fktipoactividad = models.ForeignKey('VivTipoActividad', models.DO_NOTHING, db_column='regasi_fktipoActividad', db_comment='TipoActividad')  # Field name made lowercase.
    regasi_fkreemplazo = models.ForeignKey('VivSembrador', models.DO_NOTHING, db_column='regasi_fkreemplazo', related_name='vivregistroasistencia_regasi_fkreemplazo_set', db_comment='Reemplazo')
    regasi_nombrereemplazoexterno = models.CharField(db_column='regasi_nombreReemplazoExterno', max_length=255, db_comment='NombreReemplazoExterno')  # Field name made lowercase.
    regasi_asistio = models.IntegerField(db_comment='Asistio')

    class Meta:
        managed = False
        db_table = 'viv_registro_asistencia'


class VivRiego(models.Model):
    rie_id = models.AutoField(primary_key=True, db_comment='Id')
    rie_fecha = models.DateField(db_comment='Fecha')
    rie_fkplanta = models.ForeignKey(VivPlanta, models.DO_NOTHING, db_column='rie_fkplanta', db_comment='Planta')

    class Meta:
        managed = False
        db_table = 'viv_riego'


class VivSembrador(models.Model):
    sem_id = models.AutoField(primary_key=True, db_comment='Id')
    sem_nombre = models.CharField(max_length=255, db_comment='Nombre')
    sem_apellidopaterno = models.CharField(db_column='sem_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    sem_apellidomaterno = models.CharField(db_column='sem_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    sem_cantidadplanta = models.IntegerField(db_column='sem_cantidadPlanta', db_comment='CantidadPlanta')  # Field name made lowercase.
    sem_costomaterial = models.DecimalField(db_column='sem_costoMaterial', max_digits=12, decimal_places=2, db_comment='CostoMaterial')  # Field name made lowercase.
    sem_fkmaterial = models.ForeignKey(VivMaterial, models.DO_NOTHING, db_column='sem_fkmaterial', db_comment='Material')
    sem_fkcomunidad = models.ForeignKey(VivComunidad, models.DO_NOTHING, db_column='sem_fkcomunidad', db_comment='Comunidad')
    sem_fkparcela = models.ForeignKey(VivParcela, models.DO_NOTHING, db_column='sem_fkparcela', db_comment='Parcela')

    class Meta:
        managed = False
        db_table = 'viv_sembrador'


class VivSuelo(models.Model):
    sue_id = models.AutoField(primary_key=True, db_comment='Id')
    sue_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_suelo'


class VivTipoActividad(models.Model):
    tipact_id = models.AutoField(primary_key=True, db_comment='Id')
    tipact_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_tipo_actividad'


class VivTipoPlanta(models.Model):
    tippla_id = models.AutoField(primary_key=True, db_comment='Id')
    tippla_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'viv_tipo_planta'
