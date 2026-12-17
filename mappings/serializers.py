from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator

from doctors.models import Doctor
from patients.models import Patient

from .models import PatientDoctorMapping


class OwnPatientField(serializers.PrimaryKeyRelatedField):
    # Another user's patient is reported as "not found" so its existence is not revealed.
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.context["request"].user)


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient = OwnPatientField(error_messages={"does_not_exist": "Patient {pk_value} not found."})
    doctor = serializers.PrimaryKeyRelatedField(
        queryset=Doctor.objects.all(),
        error_messages={"does_not_exist": "Doctor {pk_value} not found."},
    )

    class Meta:
        model = PatientDoctorMapping
        fields = ("id", "patient", "doctor", "assigned_at")
        validators = [
            UniqueTogetherValidator(
                queryset=PatientDoctorMapping.objects.all(),
                fields=("patient", "doctor"),
                message="This doctor is already assigned to this patient.",
            )
        ]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["patient"] = {"id": instance.patient_id, "name": instance.patient.name}
        data["doctor"] = {
            "id": instance.doctor_id,
            "name": instance.doctor.name,
            "specialization": instance.doctor.specialization,
        }
        return data
