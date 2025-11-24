# Observable System Guide

## 1. Overview

The Observable system in Agent C provides a powerful event-driven architecture that allows objects to notify listeners when their state changes. The system supports both synchronous and asynchronous callbacks, making it ideal for building reactive data structures and managing state changes in async contexts.

### Key Features

- **Dual Mode Support**: Handle both sync and async callbacks seamlessly
- **Batching Operations**: Group multiple changes and trigger a single event
- **Weak References**: Automatically clean up dead callbacks to prevent memory leaks
- **Drop-in Replacements**: `ObservableDict` and `ObservableList` work as regular dicts and lists
- **Pydantic Compatible**: Integrate seamlessly with Pydantic models
- **Dot Notation Access**: `ObservableDict` supports attribute-style access

## 2. Architecture

```
┌──────────────────────────┐
│  AsyncObservableMixin    │  ← Base mixin providing event system
└────────────┬─────────────┘
             │
             ├────────────────────┐
             │                    │
┌────────────▼─────────┐  ┌───────▼───────────┐
│   ObservableDict     │  │  ObservableList   │
│   (+ dict)           │  │  (+ list)         │
└──────────────────────┘  └───────────────────┘
```

### Components

- **AsyncObservableMixin**: Core event system with sync/async callback support
- **ObservableDict**: Dictionary that fires events on item changes
- **ObservableList**: List that fires events on item changes

## 3. AsyncObservableMixin

The base mixin that provides the observable pattern to any class.

### Basic Usage

```python
from agent_c.util.observable import AsyncObservableMixin

class MyModel(AsyncObservableMixin):
    def __init__(self):
        super().__init__()
        self.data = {}
    
    def set_value(self, key, value):
        old_value = self.data.get(key)
        self.data[key] = value
        self.trigger('value_changed', key, old_value, value)

# Create instance and register callbacks
model = MyModel()

# Sync callback
def on_change(model, key, old, new):
    print(f"{key} changed from {old} to {new}")

model.on('value_changed', on_change)

# Async callback
async def async_on_change(model, key, old, new):
    await some_async_operation()
    print(f"Processed change: {key}")

model.on('value_changed', async_on_change)

# Trigger events
model.set_value('name', 'Alice')  # Both callbacks fire
```

### Methods

#### `on(event: str, callback: CallbackType) -> None`
Register a callback for an event. Automatically detects if callback is sync or async.

```python
# Sync callback
def sync_handler(source, *args):
    print(f"Event from {source}")

obj.on('my_event', sync_handler)

# Async callback
async def async_handler(source, *args):
    await do_something()

obj.on('my_event', async_handler)
```

#### `off(event: str, callback: CallbackType) -> None`
Unregister a callback.

```python
obj.off('my_event', sync_handler)
```

#### `trigger(event: str, *args, **kwargs) -> None`
Fire an event synchronously. The first argument passed to callbacks is always the source object.

```python
obj.trigger('data_updated', additional_arg)
# Callbacks receive: (obj, additional_arg)
```

**Important**: Async callbacks are scheduled but not awaited with `trigger()`. If there's no running event loop, a warning is logged.

#### `async atrigger(event: str, *args, **kwargs) -> None`
Fire an event and await all async callbacks.

```python
await obj.atrigger('data_updated', additional_arg)
# All async callbacks complete before this returns
```

### Batching Operations

Group multiple changes to trigger a single event at the end.

#### Context Manager (Sync)

```python
with obj.batch():
    obj.set_value('a', 1)
    obj.set_value('b', 2)
    obj.set_value('c', 3)
# Single 'batch_change' event fires here
```

#### Async Context Manager

```python
async with obj.abatch():
    obj.set_value('a', 1)
    await obj.async_set_value('b', 2)
    obj.set_value('c', 3)
# Single 'batch_changed' event fires here (awaited)
```

#### Manual Control

```python
obj.begin_batch()
# Make changes...
obj.end_batch()  # Triggers 'batch_change'

# Or suppress the trigger
obj.end_batch(trigger=False)
```

## 4. ObservableDict

A dictionary that fires events when items are added, updated, or removed.

### Events

- **`item_added`**: `(key, value)` - Fired when a new key is added
- **`item_updated`**: `(key, old_value, new_value)` - Fired when an existing key is updated
- **`item_removed`**: `(key, old_value)` - Fired when a key is removed

### Basic Usage

```python
from agent_c.util.observable import ObservableDict

# Create and observe
data = ObservableDict()

def on_item_added(source, key, value):
    print(f"Added {key}={value}")

def on_item_updated(source, key, old, new):
    print(f"Updated {key}: {old} → {new}")

data.on('item_added', on_item_added)
data.on('item_updated', on_item_updated)

# Operations trigger events
data['name'] = 'Alice'     # → Added name=Alice
data['name'] = 'Bob'       # → Updated name: Alice → Bob
del data['name']           # → Fires item_removed
```

### Dot Notation Access

```python
data = ObservableDict()
data.username = 'alice'    # Same as data['username'] = 'alice'
print(data.username)       # Same as data['username']
del data.username          # Same as del data['username']
```

**Note**: Dot notation is a "last resort" - it only works for keys that aren't already attributes or methods of the dict class.

### Async Example

```python
data = ObservableDict()

async def async_handler(source, key, value):
    # Perform async operations when data changes
    await save_to_database(key, value)
    await notify_subscribers(key, value)

data.on('item_added', async_handler)
data.on('item_updated', async_handler)

# With sync trigger - async handlers are scheduled
data['status'] = 'active'

# With async trigger - await completion
await data.atrigger('item_added', 'manual_key', 'manual_value')
```

### Batching Dictionary Updates

```python
config = ObservableDict()

# Monitor all changes
def on_batch_change(source):
    print(f"Config updated: {len(source)} items")
    sync_to_file(source)

config.on('batch_change', on_batch_change)

# Update multiple keys with single notification
with config.batch():
    config['host'] = 'localhost'
    config['port'] = 8080
    config['debug'] = True
# Single batch_change event fires here
```

### Pydantic Integration

```python
from pydantic import BaseModel
from agent_c.util.observable import ObservableDict

class Config(BaseModel):
    settings: ObservableDict

# Works seamlessly
config = Config(settings={'key': 'value'})
config.settings['new_key'] = 'new_value'  # Events fire normally
```

## 5. ObservableList

A list that fires events when items are added, removed, or updated.

### Events

- **`item_added`**: `(item, index)` - Fired when an item is added
- **`item_removed`**: `(item, index)` - Fired when an item is removed
- **`item_set`**: `(old_item, new_item, index)` - Fired when an item is replaced
- **`list_extended`**: `(list, start_index, end_index)` - Fired when list is extended

### Basic Usage

```python
from agent_c.util.observable import ObservableList

tasks = ObservableList()

def on_task_added(source, item, index):
    print(f"Task added at {index}: {item}")

def on_task_removed(source, item, index):
    print(f"Task removed from {index}: {item}")

tasks.on('item_added', on_task_added)
tasks.on('item_removed', on_task_removed)

# Operations trigger events
tasks.append('Write docs')        # → Task added at 0: Write docs
tasks.insert(0, 'Review code')    # → Task added at 0: Review code
tasks[0] = 'Review PR'            # → Fires item_set
tasks.pop()                        # → Fires item_removed
```

### Helper Method: `add_observers`

Convenience method to register multiple callbacks at once:

```python
tasks = ObservableList()

def added(source, item, idx):
    print(f"Added: {item}")

def removed(source, item, idx):
    print(f"Removed: {item}")

def updated(source, old, new, idx):
    print(f"Updated: {old} → {new}")

def extended(source, start, end):
    print(f"Extended from {start} to {end}")

# Register all at once
tasks.add_observers(
    item_added=added,
    item_removed=removed,
    item_set=updated,
    list_extended=extended
)
```

### Async Operations

`ObservableList` provides async versions of mutating methods that properly await async callbacks:

```python
tasks = ObservableList()

async def async_handler(source, item, index):
    await save_to_database(item)
    await update_ui()

tasks.on('item_added', async_handler)

# Async methods that await callbacks
await tasks.aappend('New task')
await tasks.ainsert(0, 'Urgent task')
await tasks.asetitem(0, 'Modified task')
await tasks.adelitem(0)
await tasks.apop()
await tasks.aextend(['Task 1', 'Task 2'])
```

**When to use async methods:**
- When you need to ensure async callbacks complete before continuing
- When you're already in an async context
- When the callback operations are critical (e.g., database saves)

**When to use sync methods:**
- For fire-and-forget updates
- When you don't need to wait for async callbacks
- When performance is critical and callbacks can run in background

### Batching List Operations

```python
items = ObservableList()

def on_batch_change(source):
    print(f"List updated: now {len(source)} items")
    refresh_display(source)

items.on('batch_change', on_batch_change)

with items.batch():
    items.append('Item 1')
    items.append('Item 2')
    items.append('Item 3')
    items.extend(['Item 4', 'Item 5'])
# Single batch_change event here
```

## 6. Practical Patterns

### Pattern 1: State Management

Track model changes for dirty state tracking:

```python
class Document(AsyncObservableMixin):
    def __init__(self):
        super().__init__()
        self.content = ObservableDict()
        self.is_dirty = False
        
        # Track any changes
        self.content.on('item_added', lambda *args: self._mark_dirty())
        self.content.on('item_updated', lambda *args: self._mark_dirty())
        self.content.on('item_removed', lambda *args: self._mark_dirty())
    
    def _mark_dirty(self):
        self.is_dirty = True
        self.trigger('document_modified')
    
    async def save(self):
        if self.is_dirty:
            await save_to_disk(self.content)
            self.is_dirty = False
```

### Pattern 2: Validation Chain

Validate changes before they're committed:

```python
class ValidatedConfig(ObservableDict):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.on('item_added', self._validate)
        self.on('item_updated', self._validate)
    
    def _validate(self, source, key, *args):
        value = args[-1]  # Last arg is always the new value
        if key == 'port' and not (1024 <= value <= 65535):
            raise ValueError(f"Invalid port: {value}")
        if key == 'host' and not isinstance(value, str):
            raise ValueError("Host must be a string")
```

### Pattern 3: Change History

Track all changes for undo/redo:

```python
class HistoryList(ObservableList):
    def __init__(self):
        super().__init__()
        self.history = []
        
        self.on('item_added', self._record_add)
        self.on('item_removed', self._record_remove)
        self.on('item_set', self._record_set)
    
    def _record_add(self, source, item, index):
        self.history.append(('add', index, item))
    
    def _record_remove(self, source, item, index):
        self.history.append(('remove', index, item))
    
    def _record_set(self, source, old, new, index):
        self.history.append(('set', index, old, new))
    
    def undo(self):
        if not self.history:
            return
        
        action, index, *args = self.history.pop()
        with self.batch(trigger=False):  # Suppress events during undo
            if action == 'add':
                super().pop(index)
            elif action == 'remove':
                super().insert(index, args[0])
            elif action == 'set':
                super().__setitem__(index, args[0])
```

### Pattern 4: Cascade Updates

React to changes in nested structures:

```python
class User:
    def __init__(self, name):
        self.name = name
        self.preferences = ObservableDict()
        self.tasks = ObservableList()
        
        # Cascade events up
        self.preferences.on('item_updated', self._on_pref_changed)
        self.tasks.on('item_added', self._on_task_added)
    
    async def _on_pref_changed(self, source, key, old, new):
        print(f"User {self.name} changed {key}")
        await self.sync_to_server()
    
    async def _on_task_added(self, source, task, index):
        await self.notify_team(f"New task: {task}")
```

### Pattern 5: Debounced Updates

Batch rapid changes to reduce event spam:

```python
import asyncio

class DebouncedObservable(AsyncObservableMixin):
    def __init__(self, debounce_ms=500):
        super().__init__()
        self.debounce_ms = debounce_ms
        self._debounce_task = None
        self.data = ObservableDict()
        
        # Intercept all dict changes
        self.data.on('item_added', lambda *args: self._debounced_trigger())
        self.data.on('item_updated', lambda *args: self._debounced_trigger())
        self.data.on('item_removed', lambda *args: self._debounced_trigger())
    
    def _debounced_trigger(self):
        # Cancel existing debounce
        if self._debounce_task:
            self._debounce_task.cancel()
        
        # Schedule new trigger
        async def delayed_trigger():
            await asyncio.sleep(self.debounce_ms / 1000)
            await self.atrigger('data_changed')
        
        loop = asyncio.get_running_loop()
        self._debounce_task = loop.create_task(delayed_trigger())
```

## 7. Best Practices

### Memory Management

The system uses weak references to prevent memory leaks, but you should still be mindful:

```python
class Handler:
    def __init__(self, data):
        self.data = data
        # This creates a strong reference cycle - AVOID
        # self.data.on('item_added', self.on_added)
        
        # Better: use a weak reference explicitly
        import weakref
        weak_self = weakref.ref(self)
        self.data.on('item_added', lambda *args: weak_self() and weak_self().on_added(*args))
    
    def on_added(self, source, key, value):
        print(f"Added {key}")
```

Or better yet, clean up explicitly:

```python
class Handler:
    def __init__(self, data):
        self.data = data
        self.data.on('item_added', self.on_added)
    
    def on_added(self, source, key, value):
        print(f"Added {key}")
    
    def cleanup(self):
        self.data.off('item_added', self.on_added)
```

### Event Naming Conventions

Be consistent with event names:

```python
# Good - descriptive, past tense
obj.trigger('item_added', item)
obj.trigger('connection_closed', reason)
obj.trigger('data_validated', result)

# Less clear
obj.trigger('add', item)
obj.trigger('close', reason)
obj.trigger('valid', result)
```

### Error Handling

Async callbacks catch their own exceptions and log them. For sync callbacks, handle errors explicitly:

```python
def safe_handler(source, *args):
    try:
        risky_operation(*args)
    except Exception as e:
        logger.error(f"Handler error: {e}", exc_info=True)
        # Don't let exceptions break other callbacks

data.on('item_added', safe_handler)
```

### Testing Observables

Make testing easy by exposing event-driven behavior:

```python
import pytest

@pytest.mark.asyncio
async def test_observable_dict():
    data = ObservableDict()
    events = []
    
    # Capture events for assertion
    def capture(source, *args):
        events.append(('sync', args))
    
    async def async_capture(source, *args):
        events.append(('async', args))
    
    data.on('item_added', capture)
    data.on('item_added', async_capture)
    
    # Trigger change
    data['key'] = 'value'
    
    # Wait for async callbacks
    await asyncio.sleep(0.1)
    
    # Assert
    assert len(events) == 2
    assert events[0] == ('sync', ('key', 'value'))
    assert events[1] == ('async', ('key', 'value'))
```

### Performance Considerations

For high-frequency updates, use batching:

```python
# Slow - triggers 1000 events
for i in range(1000):
    data[f'key_{i}'] = i

# Fast - triggers 1 event
with data.batch():
    for i in range(1000):
        data[f'key_{i}'] = i
```

For async operations, decide between `trigger()` and `atrigger()`:

```python
# Fire and forget - don't wait for async callbacks
data['key'] = 'value'  # Uses trigger() internally

# Wait for all async handlers to complete
await data.atrigger('custom_event', data)
```

## 8. Common Pitfalls

### Pitfall 1: Forgetting Event Loop for Async Callbacks

```python
# BAD - no event loop running
async def async_handler(source, *args):
    await do_something()

data = ObservableDict()
data.on('item_added', async_handler)
data['key'] = 'value'  # Warning logged, handler not called

# GOOD - in async context
async def main():
    data = ObservableDict()
    data.on('item_added', async_handler)
    data['key'] = 'value'  # Handler scheduled and runs

asyncio.run(main())
```

### Pitfall 2: Modifying Collection During Iteration

```python
# BAD - modifying during callback
def remove_on_match(source, item, index):
    if item == 'target':
        source.remove(item)  # Can cause iteration issues

tasks.on('item_added', remove_on_match)

# GOOD - defer modifications
def remove_on_match(source, item, index):
    if item == 'target':
        asyncio.create_task(delayed_remove(source, item))

async def delayed_remove(source, item):
    await asyncio.sleep(0)  # Let current operations complete
    source.remove(item)
```

### Pitfall 3: Infinite Callback Loops

```python
# BAD - infinite loop
def sync_mirror(source, key, value):
    mirror[key] = value  # Triggers callback that sets source...

data.on('item_added', sync_mirror)
mirror.on('item_added', lambda s, k, v: data.__setitem__(k, v))

# GOOD - break the cycle
syncing = False

def sync_mirror(source, key, value):
    global syncing
    if syncing:
        return
    syncing = True
    try:
        mirror[key] = value
    finally:
        syncing = False
```

## 9. Integration with Agent C

The observable system is used throughout Agent C for reactive data management:

### Chat Sessions

```python
# Session data that automatically syncs
session = ChatSession()
session.metadata = ObservableDict()

async def sync_metadata(source, key, old, new):
    await session_manager.update_metadata(session.id, key, new)

session.metadata.on('item_updated', sync_metadata)
```

### Tool State

```python
class MyToolSource(ToolSource):
    def __init__(self):
        super().__init__()
        self.cache = ObservableDict()
        self.cache.on('item_added', self._on_cache_change)
    
    async def _on_cache_change(self, source, key, value):
        # React to cache changes
        await self.persist_cache()
```

### Message History

```python
class MessageHistory:
    def __init__(self):
        self.messages = ObservableList()
        self.messages.on('item_added', self._on_message_added)
    
    async def _on_message_added(self, source, message, index):
        # Automatically save new messages
        await self.save_message(message)
        # Update UI
        await self.notify_ui('message_added', message)
```

## 10. Summary

The Observable system provides:

- ✅ **Reactive data structures** that notify observers of changes
- ✅ **Sync and async callback support** for flexible integration
- ✅ **Batching capabilities** for efficient bulk operations
- ✅ **Memory-safe** with automatic weak reference cleanup
- ✅ **Pydantic compatible** for easy model integration
- ✅ **Drop-in replacements** for standard dict and list

Use it whenever you need:
- State change notifications
- Reactive UI updates
- Data synchronization
- Change tracking and history
- Event-driven architectures

The system is production-ready and actively used throughout Agent C for managing session state, tool caches, and interactive data structures.
