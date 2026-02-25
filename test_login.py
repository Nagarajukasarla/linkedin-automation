#!/usr/bin/env python3
# test_login.py - Test script for LinkedIn login functionality

"""
Test script to verify the LinkedIn login functionality.
This script will test the login process without running the full automation.
"""

import sys
import os
import time

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_login_only():
    """Test only the login functionality."""
    try:
        print("🧪 TESTING LINKEDIN LOGIN FUNCTIONALITY")
        print("="*50)
        
        # Import required modules
        from utils import get_browser_driver
        from linkedin_bot import navigate_to_linkedin, handle_login_process, check_login_status
        
        print("🔧 Initializing browser...")
        driver = get_browser_driver()
        driver.maximize_window()
        
        try:
            print("🌐 Navigating to LinkedIn...")
            if not navigate_to_linkedin(driver):
                print("❌ Failed to navigate to LinkedIn")
                return False
            
            print("🔐 Testing login process...")
            if handle_login_process(driver):
                print("✅ Login process completed successfully!")
                
                # Verify login status one more time
                if check_login_status(driver):
                    print("✅ Login verification successful!")
                    print("🎉 You are now logged into LinkedIn!")
                    
                    # Keep browser open for user to see
                    input("\n⏳ Press Enter to close browser and exit...")
                    return True
                else:
                    print("❌ Login verification failed")
                    return False
            else:
                print("❌ Login process failed")
                return False
                
        finally:
            print("🔄 Closing browser...")
            driver.quit()
            
    except Exception as e:
        print(f"❌ Error during login test: {e}")
        return False


def main():
    """Main function."""
    print("🚀 LinkedIn Login Test")
    print("This will test the automatic login functionality.")
    print("The browser will open and attempt to log you into LinkedIn.")
    print()
    
    response = input("Do you want to proceed? (y/n): ").lower().strip()
    if response not in ['y', 'yes']:
        print("Test cancelled.")
        return
    
    print("\nStarting login test...")
    success = test_login_only()
    
    if success:
        print("\n🎉 Login test completed successfully!")
        print("The main application should work correctly now.")
    else:
        print("\n❌ Login test failed.")
        print("Please check your credentials in config.py")
        print("Or try running the full application for manual login fallback.")


if __name__ == "__main__":
    main()
