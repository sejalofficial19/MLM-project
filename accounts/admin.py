from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.models import User, Group
from django.conf import settings
from .models import UserProfile, Commission

# Customize admin site
admin.site.site_header = getattr(settings, 'ADMIN_SITE_HEADER', 'MLM Network Admin')
admin.site.site_title = getattr(settings, 'ADMIN_SITE_TITLE', 'MLM Admin Portal')
admin.site.index_title = getattr(settings, 'ADMIN_INDEX_TITLE', 'Welcome to MLM Network Administration')

# Unregister default User and Group admin
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    change_list_template = 'admin/userprofile_changelist.html'
    add_form_template = 'admin/userprofile_add.html'
    change_form_template = 'admin/userprofile_add.html'
    list_display = ['user', 'referral_code', 'referrer', 'get_tier_display', 'wallet_balance', 'created_at']
    list_filter = ['tier', 'created_at']
    search_fields = ['user__username', 'user__email', 'user__first_name', 'user__last_name', 'referral_code']
    readonly_fields = ['referral_code', 'created_at']
    list_per_page = 25
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'phone_number')
        }),
        ('MLM Details', {
            'fields': ('referral_code', 'referrer', 'tier', 'wallet_balance')
        }),
        ('Timestamps', {
            'fields': ('created_at',)
        }),
    )
    
    def get_tier_display(self, obj):
        return obj.get_tier_display_name()
    get_tier_display.short_description = 'Tier'


@admin.register(Commission)
class CommissionAdmin(admin.ModelAdmin):
    change_list_template = 'admin/commission_changelist.html'
    add_form_template = 'admin/commission_add.html'
    change_form_template = 'admin/commission_add.html'
    list_display = ['from_user', 'to_user', 'amount', 'level', 'created_at']
    list_filter = ['level', 'created_at']
    readonly_fields = ['created_at']
    list_per_page = 25
    
    fieldsets = (
        ('Commission Details', {
            'fields': ('from_user', 'to_user', 'amount', 'level')
        }),
        ('Timestamp', {
            'fields': ('created_at',)
        }),
    )


# Custom User Admin with modern template
class CustomUserAdmin(BaseUserAdmin):
    change_list_template = 'admin/users_changelist.html'
    add_form_template = 'admin/user_add.html'
    change_form_template = 'admin/user_add.html'
    
    def get_fieldsets(self, request, obj=None):
        if not obj:
            return self.add_fieldsets
        return super().get_fieldsets(request, obj)


# Custom Group Admin with modern template
class CustomGroupAdmin(BaseGroupAdmin):
    change_list_template = 'admin/groups_changelist.html'
    add_form_template = 'admin/group_add.html'
    change_form_template = 'admin/group_add.html'


# Register custom admin classes
admin.site.register(User, CustomUserAdmin)
admin.site.register(Group, CustomGroupAdmin)