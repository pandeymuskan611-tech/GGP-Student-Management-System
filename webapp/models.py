from django.db import models


class Register(models.Model):
    name = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)

    branch = models.CharField(max_length=100, blank=True, default="")
    branch_approved = models.BooleanField(default=False)
   
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    year = models.CharField(
    max_length=20,
    choices=[
        ('1st Year', '1st Year'),
        ('2nd Year', '2nd Year'),
        ('3rd Year', '3rd Year'),
    ],
    blank=True,
    default=""
)

    semester = models.CharField(
    max_length=20,
    choices=[
        ('1st Semester', '1st Semester'),
        ('2nd Semester', '2nd Semester'),
        ('3rd Semester', '3rd Semester'),
        ('4th Semester', '4th Semester'),
        ('5th Semester', '5th Semester'),
        ('6th Semester', '6th Semester'),
    ],
    blank=True,
    default=""
)

    def __str__(self):
        return self.username

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Leave', 'Leave'),
    ]

    student_username = models.CharField(max_length=150)
    date = models.DateField()
    subject = models.CharField(max_length=100)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Present'
    )
    remarks = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.student_username} - {self.subject} - {self.date}"

class Marks(models.Model):

    EXAM_CHOICES = [
        ('Internal', 'Internal Examination'),
        ('Practical', 'Practical Examination'),
        ('Semester', 'Semester Examination'),
    ]

    RESULT_CHOICES = [
        ('Pass', 'Pass'),
        ('Fail', 'Fail'),
    ]

    student_username = models.CharField(max_length=150)
    subject = models.CharField(max_length=100)

    exam_type = models.CharField(
        max_length=20,
        choices=EXAM_CHOICES
    )

    obtained_marks = models.PositiveIntegerField()
    total_marks = models.PositiveIntegerField()

    grade = models.CharField(max_length=5, default='N/A')

    result = models.CharField(
        max_length=10,
        choices=RESULT_CHOICES,
        default='Pass'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def percentage(self):
        if self.total_marks > 0:
            return round(
                (self.obtained_marks / self.total_marks) * 100, 2
            )
        return 0

    class Meta:
        ordering = ['subject']

    def __str__(self):
        return f"{self.student_username} - {self.subject}"


class Fee(models.Model):
    FEE_CHOICES = [
        ('Tuition Fee', 'Tuition Fee'),
        ('Hostel Fee', 'Hostel Fee'),
        ('P.L.A', 'P.L.A'),
        ('Exam Fee', 'Exam Fee'),
    ]

    student_username = models.CharField(max_length=150)
    fee_type = models.CharField(max_length=50, choices=FEE_CHOICES)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.student_username} - {self.fee_type}"


class FeePayment(models.Model):
    STATUS_CHOICES = [
        ('Successful', 'Successful'),
        ('Pending', 'Pending'),
    ]

    fee = models.ForeignKey(
        Fee,
        on_delete=models.CASCADE,
        related_name='payments'
    )
    receipt_number = models.CharField(max_length=50, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    transaction_id = models.CharField(max_length=100, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Successful'
    )

    def __str__(self):
        return self.receipt_number


class Notice(models.Model):

    title = models.CharField(max_length=200)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
