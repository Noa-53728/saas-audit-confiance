import os
from dotenv import load_dotenv
load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY', 'dev_secret_change_me')
JWT_EXP_DAYS = int(os.getenv('JWT_EXP_DAYS', '7'))
SENDGRID_API_KEY = os.getenv('SENDGRID_API_KEY')
EMAIL_FROM = os.getenv('EMAIL_FROM', 'hello@example.com')
SMTP_HOST = os.getenv('SMTP_HOST')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587')) if os.getenv('SMTP_PORT') else None
SMTP_USER = os.getenv('SMTP_USER')
SMTP_PASS = os.getenv('SMTP_PASS')
BING_API_KEY = os.getenv('BING_API_KEY')
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./test.db')
DEV_MAGIC_BYPASS = os.getenv('DEV_MAGIC_BYPASS', 'true').lower() in ('1','true','yes')
