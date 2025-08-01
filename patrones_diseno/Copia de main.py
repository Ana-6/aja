from singleton import DatabaseConnection
from observer import NotificationSystem, EmailNotifier, SMSNotifier

def demo_singleton():
    print("\n=== Demostración del patrón Singleton ===")
    db1 = DatabaseConnection()
    print(db1)
    db2 = DatabaseConnection()
    print(db2)
    print(f"¿db1 y db2 son la misma instancia? {db1 is db2}")
    print(db1.query("SELECT * FROM users"))

def demo_observer():
    print("\n=== Demostración del patrón Observer ===")
    notification_system = NotificationSystem()
    email_notifier = EmailNotifier()
    sms_notifier = SMSNotifier()
    
    notification_system.attach(email_notifier)
    notification_system.attach(sms_notifier)
    notification_system.send_notification("El servidor se reiniciará a las 3 AM")
    
    notification_system.detach(sms_notifier)
    notification_system.send_notification("Backup completado exitosamente")

if __name__ == "__main__":
    demo_singleton()
    demo_observer()