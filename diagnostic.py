#!/usr/bin/env python3
"""
Diagnostic Tool - Check why bot isn't working
"""

import socket
import requests
import sys
import os
import time

def check_internet():
    """Check internet connection"""
    print("\n🔍 CHECKING INTERNET CONNECTION...")
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        print("✅ Internet is working")
        return True
    except OSError:
        print("❌ No internet connection")
        return False

def check_telegram_api():
    """Check Telegram API access"""
    print("\n🔍 CHECKING TELEGRAM API ACCESS...")
    
    # Try different Telegram API endpoints
    endpoints = [
        "https://api.telegram.org",
        "https://149.154.167.220",
        "https://149.154.167.221",
        "https://api.telegram.org/bot"
    ]
    
    for endpoint in endpoints:
        try:
            response = requests.get(endpoint, timeout=5)
            print(f"✅ {endpoint} - Status: {response.status_code}")
        except Exception as e:
            print(f"❌ {endpoint} - Error: {str(e)[:50]}")

def check_bot_token(token):
    """Check if bot token is valid"""
    print("\n🔍 CHECKING BOT TOKEN...")
    
    url = f"https://api.telegram.org/bot{token}/getMe"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        if data.get('ok'):
            bot_info = data['result']
            print(f"✅ Bot token is valid!")
            print(f"   Bot name: {bot_info.get('first_name')}")
            print(f"   Username: @{bot_info.get('username')}")
        else:
            print(f"❌ Invalid token: {data.get('description')}")
            
    except requests.exceptions.Timeout:
        print("❌ Connection timeout - Server slow")
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Telegram")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def check_python_packages():
    """Check required packages"""
    print("\n🔍 CHECKING PYTHON PACKAGES...")
    
    packages = ['telebot', 'requests']
    
    for package in packages:
        try:
            if package == 'telebot':
                import telebot
                print(f"✅ telebot is installed")
                print(f"   Version: {telebot.__version__ if hasattr(telebot, '__version__') else 'Unknown'}")
            elif package == 'requests':
                import requests
                print(f"✅ requests is installed")
                print(f"   Version: {requests.__version__}")
        except ImportError:
            print(f"❌ {package} is NOT installed")

def check_firewall():
    """Check if firewall is blocking"""
    print("\n🔍 CHECKING FIREWALL...")
    
    # Try to connect to common ports
    ports = [80, 443, 53, 8080]
    
    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex(("8.8.8.8", port))
            if result == 0:
                print(f"✅ Port {port} is open")
            else:
                print(f"❌ Port {port} is blocked (code: {result})")
            sock.close()
        except:
            print(f"❌ Cannot check port {port}")

def main():
    """Main diagnostic function"""
    
    print("="*60)
    print("🔧 BOT DIAGNOSTIC TOOL")
    print("="*60)
    
    # Your bot token
    BOT_TOKEN = "8596206650:AAGBWbIYrOO7WzGjH9uFD2RXJviHMzKk4tc"
    
    # Run checks
    internet = check_internet()
    
    if internet:
        check_telegram_api()
        check_bot_token(BOT_TOKEN)
        check_python_packages()
        check_firewall()
    
    print("\n" + "="*60)
    print("✅ DIAGNOSTIC COMPLETE")
    print("="*60)

if __name__ == "__main__":
    main()