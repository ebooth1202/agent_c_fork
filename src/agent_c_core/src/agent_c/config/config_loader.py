import os
from typing import Optional

from agent_c.util.logging_utils import LoggingManager
from agent_c.util import SingletonCacheMeta, shared_cache_registry, CacheNames
from . import locate_config_path


class ConfigLoader(metaclass=SingletonCacheMeta):
    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize the loader.

        Args:
            config_path: Optional default path to configuration file
        """
        self.logger = LoggingManager(__name__).get_logger()
        if config_path is not None:
            self.config_path = config_path
        else:
           self.config_path = locate_config_path()

    def _get_cached_config_path(self) -> str:
        """
        Get config path using cached path resolution.
        
        Returns:
            Resolved configuration path
            
        Raises:
            FileNotFoundError: If configuration folder cannot be found
        """
        # Use current working directory as cache key since path resolution is relative to cwd
        cache_key = f"config_path:{os.getcwd()}"
        path_cache = shared_cache_registry.get_cache(CacheNames.PATH_RESOLUTION, max_size=50, ttl_seconds=300)
        
        return path_cache.get_or_compute(cache_key, locate_config_path())

    @classmethod
    def clear_path_cache(cls) -> int:
        """
        Clear the path resolution cache.
        
        Returns:
            Number of cache entries cleared
        """
        return shared_cache_registry.clear_cache(CacheNames.PATH_RESOLUTION)
    
    @classmethod
    def get_cache_stats(cls) -> dict:
        """
        Get cache statistics for ConfigLoader.
        
        Returns:
            Dictionary with cache statistics including singleton and path resolution stats
        """
        path_cache = shared_cache_registry.get_cache(CacheNames.PATH_RESOLUTION)
        
        return {
            'singleton_stats': super().get_cache_stats() if hasattr(super(), 'get_cache_stats') else {},
            'path_resolution_stats': path_cache.get_stats()
        }
    
    @classmethod
    def invalidate_cache(cls, config_path: Optional[str] = None) -> dict:
        """
        Invalidate ConfigLoader caches.
        
        Args:
            config_path: If provided, invalidate singleton instance for this path
            
        Returns:
            Dictionary with invalidation results
        """
        results = {
            'singleton_invalidated': False,
            'path_cache_cleared': 0
        }
        
        # Invalidate specific singleton instance if path provided
        if config_path is not None:
            results['singleton_invalidated'] = cls.invalidate_instance(config_path=config_path)
        
        # Clear path resolution cache
        results['path_cache_cleared'] = cls.clear_path_cache()
        
        return results
