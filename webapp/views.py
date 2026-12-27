from django.shortcuts import render, redirect
from .models import ContactMessage

from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Register, Attendance, Marks, Fee, FeePayment, Notice
from decimal import Decimal

def home(request):
    return render(request,'Home.html')

def aboutus(request):
    return render(request,'AboutUs.html')

def branches(request):
    return render(request, 'Branch.html')

def gallery(request):
    return render(request,'Gallery.html')

def noticeboard(request):
    return render(request,'NoticeBoard.html')

def register(request):


    if request.method == "POST":

        name = request.POST.get("name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")
        branch = request.POST.get('branch')
        year = request.POST.get("year")
        semester = request.POST.get("semester")
        confirm_password = request.POST.get("confirm_password")

        # Password check
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, "Register.html")

        # Username check
        if Register.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return render(request, "Register.html")

        # Email check
        if Register.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, "Register.html")

        # Save student
        student = Register(
            name=name,
            username=username,
            email=email,
            mobile=mobile,
            branch=branch,
            branch_approved=False,
            year=year,
            semester=semester,
            password=make_password(password)
        )

        student.save()
        request.session["student_id"] = student.id

        messages.success(request, "Registration successful!")

        return redirect("student_dashboard")
    return render(request, "Register.html")
        
        

def loginform(request):
    

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            student = Register.objects.get(username=username)

        except Register.DoesNotExist:
            messages.error(request, "Username or password is incorrect.")
            return render(request, "loginform.html")

        if check_password(password, student.password):

            request.session["student_id"] = student.id

            return redirect("student_dashboard")

        else:
            messages.error(request, "Username or password is incorrect.")
            return render(request, "loginform.html")


    return render(request,'loginform.html')


def student_dashboard(request):


    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    student = Register.objects.get(id=student_id)

    return render(
        request,
        "Dashboard/Dashboard.html",
        {
            "student": student
        }
    )

def student_profile(request):
    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)
    except Register.DoesNotExist:
        request.session.flush()
        return redirect("loginform")

    return render(
        request,
        "Dashboard/Profile.html",
        {"student": student}
    )

def student_branch(request):
    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)

        return render(
            request,
            "Dashboard/branch.html",
            {"student": student}
        )

    except Register.DoesNotExist:
        request.session.flush()
        return redirect("loginform")

    except Exception as e:
        print("COURSE PAGE ERROR:", repr(e))
        raise    

def student_attendance(request):

    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)
    except Register.DoesNotExist:
        return redirect("loginform")

    # Student ke attendance records
    attendance_records = Attendance.objects.filter(
        student_username=student.username
    ).order_by("-date")

    # Month filter
    month_filter = request.GET.get("month", "")
    if month_filter.isdigit() and 1 <= int(month_filter) <= 12:
        attendance_records = attendance_records.filter(
            date__month=int(month_filter)
        )
    else:
        month_filter = ""

    # Subject filter
    subject_filter = request.GET.get("subject", "")

    if subject_filter:
        attendance_records = attendance_records.filter(
            subject=subject_filter
        )

    # Student ke available subjects
    subjects = Attendance.objects.filter(
        student_username=student.username
    ).values_list("subject", flat=True).distinct()

    # Attendance summary
    total_classes = attendance_records.count()

    present_count = attendance_records.filter(
        status="Present"
    ).count()

    absent_count = attendance_records.filter(
        status="Absent"
    ).count()

    leave_count = attendance_records.filter(
        status="Leave"
    ).count()

    if total_classes > 0:
        attendance_percentage = round(
            (present_count / total_classes) * 100, 2
        )
    else:
        attendance_percentage = 0

    context = {
        "student": student,
        "attendance_records": attendance_records,
        "subjects": subjects,
        "month_filter": month_filter,
        "subject_filter": subject_filter,
        "total_classes": total_classes,
        "present_count": present_count,
        "absent_count": absent_count,
        "leave_count": leave_count,
        "attendance_percentage": attendance_percentage,
    }

    return render(
        request,
        "Dashboard/Attendance.html",
        context
    )

def student_marks(request):

    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)
    except Register.DoesNotExist:
        return redirect("loginform")

    marks_records = Marks.objects.filter(
        student_username=student.username
    ).order_by("subject")

    total_subjects = marks_records.values("subject").distinct().count()

    obtained_marks = sum(
        record.obtained_marks for record in marks_records
    )

    maximum_marks = sum(
        record.total_marks for record in marks_records
    )

    if maximum_marks > 0:
        average_percentage = round(
            (obtained_marks / maximum_marks) * 100, 2
        )
    else:
        average_percentage = 0

    branch_names = {
        "IT": "Information Technology",
        "Electronics": "Electronics Engineering",
        "FD": "Fashion Design",
        "TD": "Textile Design",
    }

    branch_name = branch_names.get(
        student.branch,
        student.branch or "Not Added"
    )

    context = {
        "student": student,
        "marks_records": marks_records,
        "total_subjects": total_subjects,
        "obtained_marks": obtained_marks,
        "maximum_marks": maximum_marks,
        "average_percentage": average_percentage,
        "branch_name": branch_name,
    }

    return render(request, "Dashboard/Marks.html", context)
    


def student_fee(request):

    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)

    except Register.DoesNotExist:
        request.session.flush()
        return redirect("loginform")

    # Student ki Fees
    fees = Fee.objects.filter(
        student_username=student.username
    )

    total_fees = sum(
        (fee.total_amount for fee in fees),
        Decimal("0.00")
    )

    fee_records = []
    total_paid = Decimal("0.00")
    total_pending = Decimal("0.00")

    for fee in fees:

        # Successful payments
        payments = fee.payments.filter(
            status="Successful"
        )

        paid_amount = sum(
            (payment.amount for payment in payments),
            Decimal("0.00")
        )

        pending_amount = max(
            fee.total_amount - paid_amount,
            Decimal("0.00")
        )

        total_paid += min(paid_amount, fee.total_amount)
        total_pending += pending_amount

        fee_records.append({
            "fee": fee,
            "total_amount": fee.total_amount,
            "paid_amount": paid_amount,
            "pending_amount": pending_amount,
            "status": "Paid" if pending_amount == 0 else "Pending",
        })

    # Payment History - All payment statuses
    payment_history = FeePayment.objects.filter(
        fee__student_username=student.username
    ).select_related("fee").order_by("-payment_date", "-id")

    if total_fees > 0:
        paid_percentage = round(
            (total_paid / total_fees) * 100
        )
    else:
        paid_percentage = 0

    context = {
        "student": student,
        "fee_records": fee_records,
        "payment_history": payment_history,
        "total_fees": total_fees,
        "total_paid": total_paid,
        "total_pending": total_pending,
        "paid_percentage": paid_percentage,
    }

    return render(
        request,
        "Dashboard/Fee.html",
        context
    )

def student_hostelfee(request):

    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)

    except Register.DoesNotExist:
        request.session.flush()
        return redirect("loginform")

    # Sirf Hostel Fee
    fees = Fee.objects.filter(
        student_username=student.username,
        fee_type="Hostel Fee"
    )

    total_fees = sum(
        (fee.total_amount for fee in fees),
        Decimal("0.00")
    )

    fee_records = []
    total_paid = Decimal("0.00")
    total_pending = Decimal("0.00")

    for fee in fees:

        payments = fee.payments.filter(
            status="Successful"
        )

        paid_amount = sum(
            (payment.amount for payment in payments),
            Decimal("0.00")
        )

        pending_amount = max(
            fee.total_amount - paid_amount,
            Decimal("0.00")
        )

        total_paid += min(paid_amount, fee.total_amount)
        total_pending += pending_amount

        fee_records.append({
            "fee": fee,
            "total_amount": fee.total_amount,
            "paid_amount": paid_amount,
            "pending_amount": pending_amount,
            "status": "Paid" if pending_amount == 0 else "Pending",
        })

    payment_history = FeePayment.objects.filter(
        fee__student_username=student.username,
        fee__fee_type="Hostel Fee"
    ).select_related("fee").order_by("-payment_date", "-id")

    if total_fees > 0:
        paid_percentage = round(
            (total_paid / total_fees) * 100
        )
    else:
        paid_percentage = 0

    context = {
        "student": student,
        "fee_records": fee_records,
        "payment_history": payment_history,
        "total_fees": total_fees,
        "total_paid": total_paid,
        "total_pending": total_pending,
        "paid_percentage": paid_percentage,
    }

    return render(
        request,
        "Dashboard/Hostelfee.html",
        context
    )

def student_notice(request):
    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)
    except Register.DoesNotExist:
        request.session.flush()
        return redirect("loginform")

    notices = Notice.objects.filter(
        is_active=True
    ).order_by("-created_at")

    total_notices = Notice.objects.count()

    return render(request, "Dashboard/Notice.html", {
        "student": student,
        "notices": notices,
        "total_notices": total_notices
    })

def student_logout(request):

    if request.method == "POST":
        request.session.flush()
        return redirect("loginform")

    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("loginform")

    try:
        student = Register.objects.get(id=student_id)
    except Register.DoesNotExist:
        request.session.flush()
        return redirect("loginform")

    return render(request, "Dashboard/Logout.html", {
        "student": student
    })

def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return redirect("home")

    return redirect("home")

    #data show


