"""
Persistent generation store using file system
This survives backend restarts
Cross-platform compatible (Windows, macOS, Linux)
"""
import json
from pathlib import Path
from typing import Dict, Any, Optional
import platform
from datetime import datetime
import os

# Import settings for proper path resolution
# We'll use lazy import to avoid circular dependency
def get_storage_path():
    """Get the storage path relative to backend directory"""
    # Get the directory where this file is located
    current_file = Path(__file__).resolve()
    # Go up to backend/app/services, then to backend
    backend_dir = current_file.parent.parent.parent
    return backend_dir / "generation_store.json"

# Platform-specific imports
IS_WINDOWS = platform.system() == 'Windows'

if not IS_WINDOWS:
    import fcntl
else:
    # Windows doesn't have fcntl, we'll use a different locking mechanism
    import msvcrt


class PersistentStore:
    """File-based persistent store for generation status"""
    
    def __init__(self, storage_path: Optional[str] = None):
        # Use provided path or auto-detect
        if storage_path:
            self.storage_path = Path(storage_path).resolve()
        else:
            self.storage_path = get_storage_path()
        
        self._ensure_store_exists()
    
    def _ensure_store_exists(self):
        """Create store file if it doesn't exist"""
        # Create parent directory if needed
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        
        if not self.storage_path.exists():
            self._write_store({})
    
    def _lock_file(self, file_handle, exclusive=False):
        """Lock file (cross-platform)"""
        if IS_WINDOWS:
            # Windows file locking
            try:
                if exclusive:
                    msvcrt.locking(file_handle.fileno(), msvcrt.LK_NBLCK, 1)
                # Note: Windows doesn't have shared locks in msvcrt
            except Exception:
                pass  # Continue even if locking fails
        else:
            # Unix file locking
            lock_type = fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH
            fcntl.flock(file_handle.fileno(), lock_type)
    
    def _unlock_file(self, file_handle):
        """Unlock file (cross-platform)"""
        if IS_WINDOWS:
            try:
                msvcrt.locking(file_handle.fileno(), msvcrt.LK_UNLCK, 1)
            except Exception:
                pass
        else:
            fcntl.flock(file_handle.fileno(), fcntl.LOCK_UN)
    
    def _read_store(self) -> Dict[str, Any]:
        """Read the entire store from disk with file locking"""
        try:
            with open(self.storage_path, 'r') as f:
                # Lock file for reading
                self._lock_file(f, exclusive=False)
                try:
                    data = json.load(f)
                finally:
                    self._unlock_file(f)
                return data
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
    
    def _write_store(self, data: Dict[str, Any]):
        """Write the entire store to disk with file locking"""
        with open(self.storage_path, 'w') as f:
            # Lock file for writing
            self._lock_file(f, exclusive=True)
            try:
                json.dump(data, f, indent=2)
            finally:
                self._unlock_file(f)
    
    def get(self, key: str) -> Optional[Dict[str, Any]]:
        """Get a generation by ID"""
        store = self._read_store()
        return store.get(key)
    
    def set(self, key: str, value: Dict[str, Any]):
        """Set a generation status"""
        store = self._read_store()
        value['last_updated'] = datetime.now().isoformat()
        store[key] = value
        self._write_store(store)
    
    def delete(self, key: str) -> bool:
        """Delete a generation"""
        store = self._read_store()
        if key in store:
            del store[key]
            self._write_store(store)
            return True
        return False
    
    def exists(self, key: str) -> bool:
        """Check if a generation exists"""
        store = self._read_store()
        return key in store
    
    def list_all(self) -> Dict[str, Any]:
        """List all generations"""
        return self._read_store()
    
    def clear(self):
        """Clear all generations (use with caution)"""
        self._write_store({})
    
    def cleanup_old(self, max_age_hours: int = 24):
        """Remove generations older than specified hours"""
        store = self._read_store()
        now = datetime.now()
        
        to_remove = []
        for key, value in store.items():
            try:
                last_updated = datetime.fromisoformat(value.get('last_updated', '1970-01-01'))
                age_hours = (now - last_updated).total_seconds() / 3600
                
                if age_hours > max_age_hours:
                    to_remove.append(key)
            except Exception:
                # If we can't parse the date, skip this entry
                continue
        
        for key in to_remove:
            del store[key]
        
        if to_remove:
            self._write_store(store)
        
        return len(to_remove)


# Global instance - will automatically find backend directory
persistent_store = PersistentStore()
