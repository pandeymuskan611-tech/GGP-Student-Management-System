from django.contrib import admin
from .models import ContactMessage, Register, Attendance, Marks, Fee, FeePayment, Notice

# Contact Message Admin
admin.site.register(ContactMessage)


# Student Registration Admin
@admin.register(Register)
class RegisterAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'username',
        'email',
        'mobile',
        'branch',
        'branch_approved',
    )

    list_filter = ('branch', 'branch_approved')
    search_fields = ('name', 'username', 'email')

    # Admin Panel se branch approve kar sakte hain
    list_editable = ('branch_approved',)


# Attendance Admin
@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = (
        'student_username',
        'date',
        'subject',
        'status',
    )

    list_filter = ('date', 'subject', 'status')
    search_fields = ('student_username', 'subject')
    date_hierarchy = 'date'


# Marks Admin
@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = (
        'student_username',
        'subject',
        'exam_type',
        'obtained_marks',
        'total_marks',
        'grade',
        'result',
    )

    list_filter = ('exam_type', 'result')
    search_fields = ('student_username', 'subject')
# Fee Admin
@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):
    list_display = (
        'student_username',
        'fee_type',
        'total_amount',
    )
    list_filter = ('fee_type',)
    search_fields = ('student_username',)


# Fee Payment Admin
@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = (
        'receipt_number',
        'fee',
        'amount',
        'payment_date',
        'transaction_id',
        'status',
    )
    list_filter = ('status', 'payment_date')
    search_fields = ('receipt_number', 'transaction_id')
@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):

    list_display = ('title', 'created_at', 'is_active')

    list_filter = ('is_active', 'created_at')

    search_fields = ('title', 'message')

    list_editable = ('is_active',)