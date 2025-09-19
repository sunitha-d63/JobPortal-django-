from django.contrib import admin
from .models import User, Job, Applicant

class ApplicantInline(admin.TabularInline): 
    model = Applicant
    extra = 0
    fields = ('user', 'resume', 'applied_at')
    readonly_fields = ('applied_at',)
    show_change_link = True

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'employer', 'location', 'salary', 'posted_at', 'is_active')
    list_filter = ('is_active', 'posted_at')
    search_fields = ('title', 'location', 'employer__username')
    ordering = ('-posted_at',)
    inlines = [ApplicantInline] 

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "employer":
            kwargs["queryset"] = User.objects.filter(role="employer")
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('user', 'job', 'resume', 'applied_at')
    list_filter = ('job', 'applied_at')
    search_fields = ('user__username', 'job__title')
    ordering = ('-applied_at',)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active', 'date_joined')
    search_fields = ('username', 'email')
    ordering = ('-date_joined',)
