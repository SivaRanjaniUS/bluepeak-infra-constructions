from django.contrib import admin
from .models import Consultation


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'phone',
        'email',
        'project_type',
        'location',
        'source',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'source',
        'project_type',
        'location',
        'created_at',
    )

    search_fields = (
        'name',
        'phone',
        'email',
        'message',
    )

    list_editable = ('status',)

    readonly_fields = (
        'created_at',
        'source',
    )

    ordering = ('-created_at',)