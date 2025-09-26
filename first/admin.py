from django.contrib import admin
from .models import posts, entryForm,comment, Tags
# Register your models here.

#this postsadmin class is for more decoration on the admin posts data columns and lists are the property of it.
class postsadmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'published_date']
    list_display_links = ['id', 'title']
    list_filter = ['published_date']
    # in search filter only string can accept no int.
    search_fields = ['title']
class EntryFormAdmin(admin.ModelAdmin):                                                                                                                                                         
     list_display = ['name']

admin.site.register(posts, postsadmin)
admin.site.register(entryForm,EntryFormAdmin)
admin.site.register(comment)
admin.site.register(Tags)