from django.contrib import admin
from blog.models import Blog
from django.utils.html import format_html


# admin.site.register(Blog)
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("title", "author","image_preview", "created_at")
    search_fields = ("title", "content")
    list_filter = ("created_at", "author")
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)

    def image_preview(self,obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:50%;" />',obj.image.url
            )
        return "No image"
    
    image_preview.short_description = "Image"

    def has_add_permission(self, request):
        return False  # Disable adding users

    def has_change_permission(self, request, obj=None):
        return False  # Disable editing users

    def has_delete_permission(self, request, obj=None):
        return False  # Disable deleting users

admin.site.site_header = "Blog Management System"
admin.site.site_title = "Blog Admin"
admin.site.index_title = "Welcome to Blog Dashboard"
