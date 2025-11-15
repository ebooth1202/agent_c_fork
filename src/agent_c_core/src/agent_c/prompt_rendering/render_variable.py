from typing import Any, Callable, TypeVar, Union
from functools import wraps

T = TypeVar('T')


class RenderableValue:
    """
    A value wrapper that behaves like its wrapped value but has custom string rendering.
    Useful for template rendering where you want semantic labels instead of True/False.
    """
    __slots__ = ('value', 'name', 'yes', 'no', 'truthy')

    def __init__(self, value: Any, name: str, yes: str, no: str, truthy: bool):
        self.value = value
        self.name = name
        self.yes = yes
        self.no = no
        self.truthy = truthy

    def __bool__(self) -> bool:
        """Behaves like the wrapped value in boolean contexts."""
        return bool(self.value)

    def __str__(self) -> str:
        """Returns custom label based on value and configuration."""
        if self.truthy:
            ok = bool(self.value)
        else:
            # Non-truthy mode: just check existence (not None)
            ok = self.value is not None

        template = self.yes if ok else self.no
        return template.format(name=self.name)

    def __repr__(self) -> str:
        return f"RenderableValue({self.value!r}, label={str(self)!r})"

    # Make it mostly transparent in comparisons
    def __eq__(self, other: Any) -> bool:
        if isinstance(other, RenderableValue):
            return self.value == other.value
        return self.value == other

    def __ne__(self, other: Any) -> bool:
        return not self.__eq__(other)

    def __hash__(self) -> int:
        return hash(self.value)

    # For numeric values, delegate to the wrapped value
    def __int__(self) -> int:
        return int(self.value)

    def __float__(self) -> float:
        return float(self.value)


class RenderVariableDescriptor:
    """
    A descriptor that wraps a method/property and returns RenderableValue instances.
    Can be used standalone or to wrap existing properties.
    """
    __slots__ = ('func', 'yes', 'no', 'truthy', 'name', '_is_property')

    def __init__(
            self,
            func: Union[Callable, property],
            yes: str = "{name}",
            no: str = "no_{name}",
            truthy: bool = True,
    ):
        if isinstance(func, property):
            self._is_property = True
            self.func = func.fget
        else:
            self._is_property = False
            self.func = func

        self.yes = yes
        self.no = no
        self.truthy = truthy
        self.name = getattr(self.func, '__name__', 'unknown')

    def __set_name__(self, owner: type, name: str) -> None:
        """Called when the descriptor is assigned to a class attribute."""
        self.name = name

    def __get__(self, obj: Any, objtype: type = None) -> Union['RenderVariableDescriptor', RenderableValue]:
        if obj is None:
            # Accessed from class, return the descriptor itself
            return self

        # Get the actual value by calling the wrapped function
        value = self.func(obj)

        # Return a RenderableValue wrapper
        return RenderableValue(value, self.name, self.yes, self.no, self.truthy)


def render_variable(
        yes: str = "{name}",
        no: str = "no_{name}",
        truthy: bool = True,
):
    """
    Decorator that makes a property or method return a RenderableValue with custom string rendering.

    Args:
        yes: Format string for truthy values. {name} is replaced with the property name.
        no: Format string for falsy values. {name} is replaced with the property name.
        truthy: If True, check bool(value). If False, just check if value is not None.

    Usage:
        # Standalone (replaces @property):
        @render_variable(yes="is_{name}", no="not_{name}")
        def is_active(self) -> bool:
            return self.status == "active"

        # Wrapping existing @property:
        @render_variable(yes="{name}", no="is_not_main_session")
        @property
        def is_subsession(self) -> bool:
            return self.parent_session_id is not None

        # Then in templates:
        # str(obj.is_active) -> "is_active" or "not_active"
        # f"{obj.is_subsession}" -> "is_subsession" or "is_not_main_session"
        # But: if obj.is_subsession: ... still works normally!
    """

    def decorator(func: Union[Callable[..., T], property]) -> RenderVariableDescriptor:
        return RenderVariableDescriptor(func, yes=yes, no=no, truthy=truthy)

    return decorator


# Alternative: simpler function decorator that doesn't use descriptors
def render_variable_simple(
        yes: str = "{name}",
        no: str = "no_{name}",
        truthy: bool = True,
):
    """
    Simpler decorator that wraps the function directly.
    Use this if you don't need it to work as a descriptor.
    """

    def decorator(func: Callable[..., T]) -> Callable[..., RenderableValue]:
        name = func.__name__

        @wraps(func)
        def wrapper(*args, **kwargs) -> RenderableValue:
            value = func(*args, **kwargs)
            return RenderableValue(value, name, yes, no, truthy)

        return wrapper

    return decorator


# Example usage
if __name__ == "__main__":
    class Session:
        def __init__(self, parent_id=None, status="active"):
            self.parent_session_id = parent_id
            self.status = status

        # Example 1: Using render_variable as a property replacement
        @render_variable(yes="{name}", no="is_not_main_session")
        def is_subsession(self) -> bool:
            return self.parent_session_id is not None

        # Example 2: Wrapping an existing @property
        @render_variable(yes="is_{name}", no="not_{name}")
        @property
        def is_active(self) -> bool:
            return self.status == "active"

        # Example 3: Custom labels
        @render_variable(yes="has_parent", no="orphan")
        def has_parent_session(self) -> bool:
            return self.parent_session_id is not None


    # Test it
    main_session = Session()
    sub_session = Session(parent_id="main-123")
    inactive_session = Session(status="inactive")

    print("=== Boolean behavior ===")
    print(f"main_session.is_subsession: {bool(main_session.is_subsession)}")  # False
    print(f"sub_session.is_subsession: {bool(sub_session.is_subsession)}")  # True

    print("\n=== String rendering ===")
    print(f"str(main_session.is_subsession): {str(main_session.is_subsession)}")  # is_not_main_session
    print(f"str(sub_session.is_subsession): {str(sub_session.is_subsession)}")  # is_subsession
    print(f"str(main_session.is_active): {str(main_session.is_active)}")  # is_is_active
    print(f"str(inactive_session.is_active): {str(inactive_session.is_active)}")  # not_is_active
    print(f"str(sub_session.has_parent_session): {str(sub_session.has_parent_session)}")  # has_parent

    print("\n=== Use in conditionals (still works!) ===")
    if sub_session.is_subsession:
        print("✓ Sub-session detected correctly")

    if not main_session.is_subsession:
        print("✓ Main session detected correctly")

    print("\n=== Template-style formatting ===")
    print(f"Session status: {main_session.is_subsession}")  # Session status: is_not_main_session
    print(f"Session status: {sub_session.is_subsession}")  # Session status: is_subsession