import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'smarthire-secret-key-2024'
    # MySQL via XAMPP — create database 'smarthire' in phpMyAdmin first
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+pymysql://root:@localhost/smarthire'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
