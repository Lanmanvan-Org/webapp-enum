#!/usr/bin/env python3
"""
Web Form Enum Module
Enumerate web forms on a given webpage
"""
import os
import sys
import requests
from bs4 import BeautifulSoup

def find_forms(url, timeout=5):
    """Enumerate forms on the webpage"""
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()  # Raise error for bad status codes
        
        soup = BeautifulSoup(response.text, 'html.parser')
        forms = soup.find_all('form')
        
        form_details = []
        for form in forms:
            details = {
                'action': form.get('action', 'N/A'),
                'method': form.get('method', 'N/A').upper(),
                'inputs': []
            }
            # Find all input fields
            for input_tag in form.find_all('input'):
                input_type = input_tag.get('type', 'N/A')
                input_name = input_tag.get('name', 'N/A')
                input_value = input_tag.get('value', 'N/A')
                details['inputs'].append({
                    'name': input_name,
                    'type': input_type,
                    'value': input_value
                })
            # Also include select and textarea for completeness
            for select_tag in form.find_all('select'):
                select_name = select_tag.get('name', 'N/A')
                details['inputs'].append({
                    'name': select_name,
                    'type': 'select',
                    'value': 'N/A'
                })
            for textarea_tag in form.find_all('textarea'):
                textarea_name = textarea_tag.get('name', 'N/A')
                details['inputs'].append({
                    'name': textarea_name,
                    'type': 'textarea',
                    'value': 'N/A'
                })
            form_details.append(details)
        
        return form_details
    except Exception as e:
        print(f"[!] Error fetching or parsing URL: {e}")
        return []

def main():
    url = os.getenv('ARG_URL')
    
    if not url:
        print("Error: URL required (set ARG_URL environment variable)")
        sys.exit(1)
    
    print(f"[*] Web Form Enumeration")
    print(f"[*] URL: {url}")
    
    forms = find_forms(url)
    
    print(f"\n[*] Found {len(forms)} forms...\n")
    
    if not forms:
        print("[!] No forms found on the page.")
    else:
        for i, form in enumerate(forms, 1):
            print(f"[+] Form {i}:")
            print(f"  Action: {form['action']}")
            print(f"  Method: {form['method']}")
            print("  Inputs/Fields:")
            if not form['inputs']:
                print("    - No inputs found")
            for inp in form['inputs']:
                print(f"    - Name: {inp['name']}, Type: {inp['type']}, Value: {inp['value']}")
            print("\n")

    print(f"\n[+] Complete!")
    print(f"[+] Found {len(forms)} web forms.")

if __name__ == "__main__":
    main()