from django.db import IntegrityError
from django.test import TestCase

from .models import Class, Student, Subject, Teacher


class SubjectAndTeacherModelTests(TestCase):
    def setUp(self) -> None:
        self.math = Subject.objects.create(
            name="Математика",
            description="Алгебра та геометрія",
        )
        self.teacher = Teacher.objects.create(
            first_name="Олена",
            last_name="Коваленко",
            subject=self.math,
        )

    def test_subject_str(self) -> None:
        self.assertEqual(str(self.math), "Математика")

    def test_subject_name_is_unique(self) -> None:
        with self.assertRaises(IntegrityError):
            Subject.objects.create(name="Математика")

    def test_teacher_foreign_key_relation(self) -> None:
        self.assertEqual(self.teacher.subject, self.math)
        self.assertIn(self.teacher, self.math.teachers.all())
        self.assertEqual(str(self.teacher), "Олена Коваленко (Математика)")

    def test_deleting_subject_cascades_to_teachers(self) -> None:
        self.math.delete()
        self.assertEqual(Teacher.objects.count(), 0)


class ClassAndStudentModelTests(TestCase):
    def setUp(self) -> None:
        self.school_class = Class.objects.create(name="8-А", year=8)
        self.student = Student.objects.create(
            first_name="Дмитро",
            last_name="Шевченко",
            school_class=self.school_class,
        )

    def test_class_str(self) -> None:
        self.assertEqual(str(self.school_class), "8-А")

    def test_class_name_is_unique(self) -> None:
        with self.assertRaises(IntegrityError):
            Class.objects.create(name="8-А", year=8)

    def test_student_foreign_key_relation(self) -> None:
        self.assertEqual(self.student.school_class, self.school_class)
        self.assertIn(self.student, self.school_class.students.all())
        self.assertEqual(str(self.student), "Дмитро Шевченко (8-А)")

    def test_deleting_class_cascades_to_students(self) -> None:
        self.school_class.delete()
        self.assertEqual(Student.objects.count(), 0)
