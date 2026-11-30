import cv2
import numpy as np
from django.shortcuts import render, get_object_or_404
from .models import Student, AttendanceLog, BookRecord

def verify_face_from_upload(image_file):
    """Uses OpenCV Haar Cascade to detect a human face in the uploaded image."""
    file_bytes = np.frombuffer(image_file.read(), np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if img is None:
        return False
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    return len(faces) > 0

def dashboard(request):
    message = ""
    if request.method == "POST":
        action = request.POST.get("action")

        if action == "register_and_checkin":
            name = request.POST.get("name", "").strip()
            roll_number = request.POST.get("roll_number", "").strip()
            photo = request.FILES.get("face_image")

            if photo and verify_face_from_upload(photo):
                student, _ = Student.objects.get_or_create(
                    roll_number=roll_number, defaults={"name": name}
                )
                AttendanceLog.objects.create(student=student)
                message = f"Face verified! Attendance logged for {student.name}."
            else:
                message = "No face detected. Please upload a clear front-facing photo."

        elif action == "add_book":
            title = request.POST.get("title", "").strip()
            author = request.POST.get("author", "").strip()
            if title and author:
                BookRecord.objects.create(title=title, author=author)
                message = f"Book '{title}' added to inventory."

        elif action == "toggle_book":
            book_id = request.POST.get("book_id")
            book = get_object_or_404(BookRecord, id=book_id)
            book.is_available = not book.is_available
            book.save()
            message = f"Updated status for '{book.title}'."

    context = {
        "logs": AttendanceLog.objects.select_related("student").order_by("-timestamp")[:10],
        "books": BookRecord.objects.all(),
        "message": message,
    }
    return render(request, "tracker/dashboard.html", context)
