from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings) : 

    APP_NAME : str = "FastAPI Revenue Core"
    ENV :str = "local"



    SECRET_KEY : str = "your-secret-key"
    ALGORITHM : str = "HS256"

    DATABASE_URL : str = "sqlite:///./test.db"


    STRIPE_SECRET_KEY : str = "your-stripe-secret-key"
    STRIPE_WEBHOOK_SECRET : str = "your-stripe-webhook"
    STRIPE_PRICE_ID  :str = "your-stripe-price-id"



    model_config  = {
        "env_file" : ".env",
        "case_sensitive" : True,
        "extra" : "ignore"
    }



@lru_cache() 
def get_settings() ->Settings : 
    return Settings()


