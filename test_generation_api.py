#!/usr/bin/env python3
"""
Test script to verify the generation API works correctly
"""
import requests
import time
import json

BASE_URL = "http://localhost:8000/api/v1"

def test_generation_flow():
    print("=" * 60)
    print("Testing Generation API Flow")
    print("=" * 60)
    
    # Step 1: Check health
    print("\n1. Checking backend health...")
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"   ✓ Backend is healthy: {response.json()}")
    except Exception as e:
        print(f"   ✗ Backend health check failed: {e}")
        return False
    
    # Step 2: Check Ollama status
    print("\n2. Checking Ollama status...")
    try:
        response = requests.get(f"{BASE_URL}/ollama/status")
        status = response.json()
        print(f"   Running: {status.get('running', False)}")
        print(f"   Available models: {status.get('available_models', [])}")
    except Exception as e:
        print(f"   ✗ Ollama check failed: {e}")
    
    # Step 3: Start generation
    print("\n3. Starting generation...")
    try:
        data = {
            'website_type': 'blog',
            'selected_words': json.dumps(['responsive', 'dark-mode']),
            'expectations': '',
            'model': 'llama3.2:3b'
        }
        
        response = requests.post(f"{BASE_URL}/generate/start", data=data)
        response.raise_for_status()
        
        result = response.json()
        generation_id = result['generation_id']
        print(f"   ✓ Generation started: {generation_id}")
        print(f"   Status: {result['status']}")
        
    except Exception as e:
        print(f"   ✗ Failed to start generation: {e}")
        if hasattr(e, 'response'):
            print(f"   Response: {e.response.text}")
        return False
    
    # Step 4: Check store immediately
    print("\n4. Checking generation store...")
    try:
        response = requests.get(f"{BASE_URL}/generate/debug/store")
        store = response.json()
        print(f"   Store size: {store['store_size']}")
        print(f"   Generations: {list(store['generations'].keys())}")
        
        if generation_id in store['generations']:
            print(f"   ✓ Generation {generation_id} found in store!")
        else:
            print(f"   ✗ Generation {generation_id} NOT in store!")
            print(f"   Available IDs: {list(store['generations'].keys())}")
            return False
            
    except Exception as e:
        print(f"   ✗ Failed to check store: {e}")
        return False
    
    # Step 5: Check status
    print(f"\n5. Checking generation status...")
    try:
        response = requests.get(f"{BASE_URL}/generate/{generation_id}/status")
        response.raise_for_status()
        
        status = response.json()
        print(f"   ✓ Status check successful:")
        print(f"   Status: {status['status']}")
        print(f"   Progress: {status['progress']}%")
        print(f"   Current step: {status['current_step']}")
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print(f"   ✗ 404 Not Found - Generation not in store!")
            print(f"   This is the bug we're trying to fix.")
            return False
        else:
            print(f"   ✗ Status check failed: {e}")
            return False
    except Exception as e:
        print(f"   ✗ Status check failed: {e}")
        return False
    
    # Step 6: Poll status
    print(f"\n6. Polling status (max 30 seconds)...")
    max_polls = 30
    for i in range(max_polls):
        try:
            response = requests.get(f"{BASE_URL}/generate/{generation_id}/status")
            status = response.json()
            
            progress = status['progress']
            current_status = status['status']
            
            print(f"   Poll {i+1}: {progress}% - {current_status} - {status['current_step']}")
            
            if current_status == 'completed':
                print(f"   ✓ Generation completed!")
                return True
            elif current_status == 'failed':
                print(f"   ✗ Generation failed: {status.get('error_message')}")
                return False
            
            time.sleep(1)
            
        except Exception as e:
            print(f"   ✗ Poll {i+1} failed: {e}")
            return False
    
    print(f"   ✗ Generation did not complete within {max_polls} seconds")
    return False

if __name__ == "__main__":
    print("\n⚡ Generation API Test")
    print("Make sure backend is running on http://localhost:8000")
    print("Make sure Ollama is running with llama3.2:3b model\n")
    
    input("Press Enter to start test...")
    
    success = test_generation_flow()
    
    print("\n" + "=" * 60)
    if success:
        print("✓ ALL TESTS PASSED!")
    else:
        print("✗ TESTS FAILED - See errors above")
    print("=" * 60)
