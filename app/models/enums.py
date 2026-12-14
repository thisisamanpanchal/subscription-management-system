from enum import Enum 


class SubscriptionStatus(str, Enum) : 
    FREE = "free"
    PRO = "pro"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    