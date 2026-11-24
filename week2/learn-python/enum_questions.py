# Question --- Today's date

# from datetime import date
# import datetime

# print(f"Report for {date.today()}")
# print(f"Report for {datetime.date.today()}")

# Question --- Payment methods

# from enum import StrEnum, auto

# class PaymentMethod(StrEnum):
#     CASH = auto()
#     CARD = auto()
#     BANK_Transfer = auto()

# for option in PaymentMethod:
#     print(option)

# print(PaymentMethod.CARD == "card")

# Question 3 ---- Checking orders

# from enum import StrEnum, auto

# class OrderStatus(StrEnum):
#     PENDING = auto()
#     DELIVERED = auto()
#     CANCELLED = auto()

# statuses = ["pending", "delivered", "lost", "Cancelled", "cancelled"]

# for status in statuses:
#     if status == "Cancelled":
#         status = status.lower()
#     try:
#         OrderStatus(status)
#         print(f"Valid: {status}")
#     except ValueError:
#         print(f"Skipping {status!r}: not a valid status")

# Question 4 ---Counting tickets by priority

# from enum import StrEnum


# class TaskPriority(StrEnum):
#     LOW = "low"
#     MEDIUM = "medium"
#     HIGH = "high"
#     URGENT = "urgent"


# tickets = [
#     {"id": "T1", "priority": "high"},
#     {"id": "T2", "priority": "low"},
#     {"id": "T3", "priority": "urgent"},
#     {"id": "T4", "priority": "critical"},
#     {"id": "T5", "priority": "high"},
#     {"id": "T6", "priority": "medium"},
# ]

# counts = {}
# for priority in TaskPriority:
#     counts[priority] = 0

# for ticket in tickets:
#     try:
#         ticket_priority = TaskPriority(ticket["priority"])
#         counts[ticket_priority] += 1
#     except ValueError:
#         print(f"{ticket['id']}: unknown priority {ticket['priority']!r}")

# for ticket, count in counts.items():
#     print(f"{ticket}: {count}")

# Question 5 ---Overdue tasks

# tasks = [
#     {"name": "Send invoices", "status": "done", "due": "2026-10-28"},
#     {"name": "Update price list", "status": "in_progress", "due": "2026-10-30"},
#     {"name": "Call Noor Foods", "status": "planned", "due": "2026-11-05"},
#     {"name": "Fix delivery report", "status": "blocked", "due": "2026-10-31"},
# ]

# from enum import StrEnum
# from datetime import date

# class TaskStatus(StrEnum):
#     PLANNED = "planned"
#     IN_PROGRESS = "in_progress"
#     BLOCKED = "blocked"
#     DONE = "done"

# for task in tasks:
#     if task["status"] == TaskStatus.IN_PROGRESS or task["status"] == TaskStatus.BLOCKED:
#         due_date = date.fromisoformat(task['due'])
#         todays_date = date(2026, 11, 2)
# todays_date = date.today()
# overdue = todays_date - due_date
# print(f"Overdue by {overdue.days} days: {task['name']} ({task['status']})")
