from django.contrib import admin
from .models import Profile, OrderRequest


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'full_name', 'phone', 'email')
    search_fields = ('user__username', 'full_name', 'phone', 'email')


@admin.register(OrderRequest)
class OrderRequestAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'user',
        'category',
        'event_date',
        'payment_method',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'payment_method',
        'category',
        'event_date',
        'created_at',
    )

    search_fields = (
        'title',
        'category',
        'description',
        'admin_comment',
        'user__username',
    )

    list_editable = (
        'status',
        'event_date',
        'payment_method',
    )

    readonly_fields = ('created_at',)

    fieldsets = (
        ('Основная информация', {
            'fields': ('user', 'title', 'category', 'description')
        }),
        ('Дата', {
            'fields': ('event_date',)
        }),
        ('Оплата и статус', {
            'fields': ('payment_method', 'status')
        }),
        ('Комментарий администратора', {
            'fields': ('admin_comment',)
        }),
        ('Служебная информация', {
            'fields': ('created_at',)
        }),
    )