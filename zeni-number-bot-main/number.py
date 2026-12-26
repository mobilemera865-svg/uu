"""
Number Management Module
Handles all number-related operations
"""

from database import SessionLocal, VirtualNumber, Transaction
from datetime import datetime, timedelta

class NumberManager:
    def __init__(self):
        self.db = SessionLocal()
    
    def get_available_numbers(self, service: str, limit: int = 5):
        """Get available numbers for a service"""
        numbers = self.db.query(VirtualNumber).filter(
            (VirtualNumber.service == service) &
            (VirtualNumber.status == "available")
        ).limit(limit).all()
        return numbers
    
    def get_number_by_id(self, number_id: int):
        """Get specific number"""
        return self.db.query(VirtualNumber).filter(VirtualNumber.id == number_id).first()
    
    def add_number(self, phone_number: str, service: str, country: str, price: float):
        """Add new number to database"""
        new_number = VirtualNumber(
            phone_number=phone_number,
            service=service,
            country=country,
            price=price,
            status="available"
        )
        self.db.add(new_number)
        self.db.commit()
        return new_number
    
    def assign_number(self, number_id: int, user_id: int):
        """Assign number to user"""
        number = self.get_number_by_id(number_id)
        if number:
            number.status = "used"
            number.assigned_to = user_id
            number.assigned_at = datetime.now()
            number.expires_at = datetime.now() + timedelta(days=30)
            self.db.commit()
            return number
        return None
    
    def remove_number(self, number_id: int):
        """Remove number from database"""
        number = self.get_number_by_id(number_id)
        if number:
            self.db.delete(number)
            self.db.commit()
            return True
        return False
    
    def get_stock_stats(self):
        """Get stock statistics"""
        total = self.db.query(VirtualNumber).count()
        available = self.db.query(VirtualNumber).filter(VirtualNumber.status == "available").count()
        used = self.db.query(VirtualNumber).filter(VirtualNumber.status == "used").count()
        return {"total": total, "available": available, "used": used}
    
    def close(self):
        """Close database connection"""
        self.db.close()
