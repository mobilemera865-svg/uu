"""
Admin Management Module
Handles all admin-related operations
"""

from database import SessionLocal, User, VirtualNumber, Transaction, Broadcast
from datetime import datetime

class AdminManager:
    def __init__(self):
        self.db = SessionLocal()
    
    def get_statistics(self):
        """Get bot statistics"""
        total_users = self.db.query(User).count()
        total_numbers = self.db.query(VirtualNumber).count()
        available_numbers = self.db.query(VirtualNumber).filter(VirtualNumber.status == "available").count()
        total_transactions = self.db.query(Transaction).count()
        
        today_transactions = self.db.query(Transaction).filter(
            Transaction.created_at >= datetime.now().replace(hour=0, minute=0, second=0)
        ).count()
        
        return {
            "total_users": total_users,
            "total_numbers": total_numbers,
            "available_numbers": available_numbers,
            "total_transactions": total_transactions,
            "today_transactions": today_transactions
        }
    
    def get_active_numbers(self):
        """Get all active (used) numbers"""
        return self.db.query(VirtualNumber).filter(VirtualNumber.status == "used").all()
    
    def create_broadcast(self, message: str, admin_id: int):
        """Create broadcast message"""
        broadcast = Broadcast(
            message=message,
            created_by=admin_id
        )
        self.db.add(broadcast)
        self.db.commit()
        return broadcast
    
    def get_all_users(self):
        """Get all users"""
        return self.db.query(User).all()
    
    def promote_vip(self, user_id: int):
        """Promote user to VIP"""
        user = self.db.query(User).filter(User.telegram_id == user_id).first()
        if user:
            user.is_vip = True
            self.db.commit()
            return True
        return False
    
    def close(self):
        """Close database connection"""
        self.db.close()
