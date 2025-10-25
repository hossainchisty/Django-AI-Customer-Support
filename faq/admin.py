from django.contrib import admin

admin.site.site_header = "FAQ Administration"
admin.site.site_title = "FAQ Admin Portal"
admin.site.index_title = "Welcome to the FAQ Administration Portal"
from .models import FAQ


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "answer")
    search_fields = ("question", "answer")
