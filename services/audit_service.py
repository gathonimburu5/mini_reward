from apps.audit.models import AuditLog

class AuditServices:
    @staticmethod
    def log(user, action, description, metadata=None):
        AuditLog.objects.create(
            user=user,
            action=action,
            description=description,
            metadata=metadata or {}
        )