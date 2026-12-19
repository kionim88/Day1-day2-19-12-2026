# tests/test_manager.py
import pytest
from taskflow.exceptions import ValidationError, 
TaskNotFoundError
class FakeStorage:
def __init__(self, fail_on_save: bool = 
False):
self.data, self.fail = [], fail_on_save
def load_all(self): return list(self.data)
def save_all(self, tasks):
if self.fail: raise StorageError("Disk 
full")
self.data = list(tasks); return True
@pytest.mark.parametrize("bad_title", ["", "  ", 
"ab"])
def test_add_invalid_title_raises(bad_title):
mgr = TaskManager(FakeStorage(), EventBus())
with pytest.raises(ValidationError):
mgr.add_task(bad_title, 2)